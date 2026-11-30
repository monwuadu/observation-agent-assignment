"""Tests for every deterministic part. None of them invoke a model or the network."""
import json
import threading
import urllib.request
from pathlib import Path

import pytest

from obs import config
from obs.citations import quote_in_message, validate_artifact_text, validate_extract
from obs.dedupe import mark_duplicates
from obs.estimate import estimate, span_months, thread_stats
from obs.parse import norm_subject, parse_date, parse_file
from obs.shard import build_shards, model_view

CORPUS = config.CORPUS


# ---------------------------------------------------------------- fixtures
def _write(root: Path, rel: str, *, msgid, date, subject, body, frm="a@enron.com"):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    date_line = f"Date: {date}\n" if date is not None else ""
    p.write_text(f"Message-ID: <{msgid}>\n{date_line}From: {frm}\nTo: b@enron.com\nSubject: {subject}\n"
                 f"Mime-Version: 1.0\nContent-Type: text/plain; charset=us-ascii\n"
                 f"Content-Transfer-Encoding: 7bit\nX-From: Alice\n\n{body}\n", encoding="latin-1")
    return p


@pytest.fixture
def mini(tmp_path):
    root = tmp_path / "corpus"
    _write(root, "box/inbox/1.", msgid="1@x", date="Mon, 6 Mar 2000 04:35:00 -0800 (PST)",
           subject="Daily Nomination", body="Please nominate 5,000 MMBtu at meter 1234\nfor tomorrow.")
    _write(root, "box/inbox/2.", msgid="2@x", date="Mon, 6 Mar 2000 15:35:00 -0800 (PST)",
           subject="FW: Daily Nomination", body="Please nominate 5,000 MMBtu at meter 1234\nfor tomorrow.")  # dup, 11h
    _write(root, "box/inbox/3.", msgid="3@x", date="Wed, 8 Mar 2000 04:35:00 -0800 (PST)",
           subject="Daily Nomination", body="Please nominate 5,000 MMBtu at meter 1234\nfor tomorrow.")  # recurrence
    _write(root, "box/inbox/4.", msgid="1@x", date="Fri, 10 Mar 2000 04:35:00 -0800 (PST)",
           subject="Other", body="Totally different text.")  # same Message-ID as 1
    _write(root, "box/inbox/5.", msgid="5@x", date=None, subject="No date", body="Still waiting on the deal ticket.")
    _write(root, "box/inbox/6.", msgid="6@x", date="Tues, 32 Febuary 2001 25:61:00", subject="Bad date", body="x y z")
    return root


# ---------------------------------------------------------------- parsing
def test_parse_dates():
    assert parse_date(None) == (None, "missing")
    assert parse_date("Tues, 32 Febuary 2001 25:61:00")[1] == "invalid"
    assert parse_date("Wed, 12 Mar 2031 08:14:00 -0600 (CST)") == (None, "out_of_range")
    iso, st = parse_date("Mon, 6 Mar 2000 04:35:00 -0800 (PST)")
    assert st == "ok" and iso == "2000-03-06T12:35:00+00:00"


def test_parse_file_fields(mini):
    m = parse_file(mini / "box/inbox/1.", mini)
    assert m["id"] == "box/inbox/1." and m["mailbox"] == "box" and m["folder"] == "box/inbox"
    assert m["from"] == "a@enron.com" and m["to"] == ["b@enron.com"]
    assert "5,000 MMBtu" in m["body"]


def test_norm_subject():
    assert norm_subject("RE: Fw: re:  Meter 123 ") == "meter 123"


def test_real_corpus_known_traps():
    """The three known date traps in the real corpus are classified, not crashed on."""
    assert parse_file(CORPUS / "lokay-m/inbox/74.")["date_status"] == "out_of_range"
    assert parse_file(CORPUS / "williams-w3/inbox/142.")["date_status"] == "invalid"
    assert parse_file(CORPUS / "giron-d/sent/795.")["date_status"] == "missing"
    big = parse_file(CORPUS / "farmer-d/logistics/3221.")
    assert big["bytes"] > 300_000 and big["body"].rstrip().endswith("Daren")   # read in full


# ---------------------------------------------------------------- dedupe
def test_dedupe_rules(mini):
    msgs = mark_duplicates([parse_file(p, mini) for p in sorted(mini.rglob("*")) if p.is_file()])
    by = {m["id"]: m for m in msgs}
    assert by["box/inbox/2."]["dup_of"] == "box/inbox/1."          # same body within 24h, FW: prefix ignored
    assert by["box/inbox/3."]["dup_of"] is None                    # same body 2 days later = real recurrence
    assert by["box/inbox/4."]["dup_of"] == "box/inbox/1."          # same Message-ID
    assert by["box/inbox/4."]["dup_reason"] == "same Message-ID"


def test_dedupe_does_not_chain_daily_template():
    """Pairwise chaining would fold a daily series into one message; anchoring must not."""
    base = {"message_id": "", "subject": "Calpine Daily Gas Nomination", "body": "same", "date_status": "ok"}
    msgs = [{**base, "id": f"x/{i}.", "message_id": f"{i}@x", "date": f"2000-08-{d:02d}T07:00:00+00:00"}
            for i, d in enumerate([1, 2, 3, 4, 5])]
    mark_duplicates(msgs)
    assert [m["dup_of"] for m in msgs] == [None] * 5


def test_real_corpus_dedupe_counts():
    from obs.parse import iter_corpus
    msgs = mark_duplicates([parse_file(p) for p in iter_corpus()])
    dups = {m["id"]: m["dup_of"] for m in msgs if m["dup_of"]}
    assert len(msgs) == 3240
    assert dups["williams-w3/inbox/143."] == "farmer-d/logistics/880."   # shared Message-ID
    assert dups["farmer-d/logistics/2131."] == "farmer-d/logistics/213."  # 11h-shifted copy
    calpine = [m for m in msgs if m["subject"] == "Calpine Daily Gas Nomination" and m["dup_of"] is None]
    assert len(calpine) >= 9                                               # recurrences survive
    assert len(dups) == 41


# ---------------------------------------------------------------- sharding
def test_shards_cover_every_canonical_message_once(mini):
    msgs = mark_duplicates([parse_file(p, mini) for p in sorted(mini.rglob("*")) if p.is_file()])
    shards = build_shards(msgs)
    ids = [i for s in shards for i in s["ids"]]
    assert sorted(ids) == sorted(m["id"] for m in msgs if not m["dup_of"])
    assert len(ids) == len(set(ids))
    assert build_shards(msgs)[0]["hash"] == shards[0]["hash"]   # deterministic -> cacheable


def test_model_view_truncates_and_says_so():
    m = {"id": "a/b/1.", "date": None, "date_status": "missing", "folder": "a/b", "from": "x@y", "from_name": "",
         "to": [], "subject": "s", "body": "A" * (config.MODEL_BODY_CHARS + 500)}
    v = model_view(m)
    assert "500 more characters of this message not shown" in v and "UNKNOWN (missing)" in v


# ---------------------------------------------------------------- citations
def test_quote_validation_whitespace_insensitive_but_exact(mini):
    assert quote_in_message("box/inbox/1.", "nominate 5,000 MMBtu at meter 1234 for tomorrow", mini)
    assert not quote_in_message("box/inbox/1.", "nominate 6,000 MMBtu at meter 1234", mini)
    assert not quote_in_message("box/inbox/1.", "Please", mini)              # too short to prove anything
    assert not quote_in_message("box/inbox/99.", "Please nominate 5,000", mini)  # unknown file


def test_quote_validation_real_file_across_line_break():
    assert quote_in_message("farmer-d/logistics/2036.", "Logistics needs either (1) Deals #133196 or #466305 extended")


def _shard_meta(ids):
    return {"name": "shard_000", "hash": "abc", "ids": ids}


def test_validate_extract_coverage_and_citations(mini):
    meta = _shard_meta(["box/inbox/1.", "box/inbox/5."])
    good_ob = {"activity": "submit daily gas nomination", "signal": "occurrence",
               "quote": "Please nominate 5,000 MMBtu at meter 1234", "actors": ["Alice"]}
    bad_ob = {"activity": "submit daily gas nomination", "signal": "occurrence", "quote": "invented words here ok", "actors": []}
    data = {"shard": "shard_000", "shard_hash": "abc", "messages": [
        {"id": "box/inbox/1.", "business": True, "observations": [good_ob, bad_ob]},
        {"id": "box/inbox/5.", "business": True, "observations": [
            {"activity": "create or extend deal ticket", "signal": "stall", "quote": "Still waiting on the deal ticket."}]}]}
    accepted, fatal, dropped = validate_extract(data, meta, mini)
    assert not fatal
    assert len(dropped) == 1 and "not found verbatim" in dropped[0][1]
    assert sum(len(r["observations"]) for r in accepted) == 2

    data["messages"].pop()   # coverage gap
    _, fatal, _ = validate_extract(data, meta, mini)
    assert any("not covered" in f for f in fatal)

    data["shard_hash"] = "zzz"
    _, fatal, _ = validate_extract(data, meta, mini)
    assert any("shard_hash" in f for f in fatal)


def test_validate_extract_rejects_bad_signal_and_label(mini):
    meta = _shard_meta(["box/inbox/1."])
    data = {"shard": "shard_000", "shard_hash": "abc", "messages": [{"id": "box/inbox/1.", "business": True, "observations": [
        {"activity": "x", "signal": "occurrence", "quote": "Please nominate 5,000 MMBtu"},
        {"activity": "submit daily gas nomination", "signal": "vibes", "quote": "Please nominate 5,000 MMBtu"}]}]}
    _, fatal, dropped = validate_extract(data, meta, mini)
    assert not fatal and len(dropped) == 2


def test_artifact_citation_validation(mini):
    text = ('<!-- job=abc -->\n# T\n- [box/inbox/1.] "Please nominate 5,000 MMBtu"\n'
            '- [box/inbox/3.] "at meter 1234 for tomorrow"\n- [box/inbox/5.] "Still waiting on the deal ticket"\n')
    cites, errs = validate_artifact_text(text, mini)
    assert len(cites) == 3 and not errs
    _, errs = validate_artifact_text(text.replace("1234", "9999"), mini)
    assert errs


def test_artifact_citation_with_inner_quotes(tmp_path):
    root = tmp_path / "corpus"
    _write(root, "box/inbox/7.", msgid="7@x", date="Mon, 6 Mar 2000 04:35:00 -0800 (PST)",
           subject="Q", body='Please mark the deal "evergreen" in Sitara today.')
    ok = ('- [box/inbox/7.] "Please mark the deal "evergreen" in Sitara today."\n') * 3
    cites, errs = validate_artifact_text(ok, root)
    assert not errs and cites[0][1] == 'Please mark the deal "evergreen" in Sitara today.'
    # The verbatim prefix must not carry an invented tail past validation.
    bad = ('- [box/inbox/7.] "Please mark the deal "evergreen" and kill the old ticket."\n') * 3
    _, errs = validate_artifact_text(bad, root)
    assert errs


# ---------------------------------------------------------------- arithmetic
def test_span_floor_and_actual():
    assert span_months([]) == config.MIN_SPAN_MONTHS
    assert span_months(["2000-01-01T00:00:00+00:00", "2000-01-05T00:00:00+00:00"]) == config.MIN_SPAN_MONTHS
    assert span_months(["2000-01-01T00:00:00+00:00", "2001-01-01T00:00:00+00:00"]) == pytest.approx(366 / 30.4375)


def test_estimate_arithmetic_exact():
    dates = ["2000-01-01T00:00:00+00:00", "2000-07-01T00:00:00+00:00"]   # 182 days
    r = estimate(touches=60, stalls=12, dates=dates, handling_type="reconciliation")
    span = 182 / 30.4375
    ht = config.HANDLING_TYPES["reconciliation"]
    hours = (60 / span) * ht["minutes"] * ht["automatable"] / 60 + (12 / span) * config.STALL_MINUTES * config.STALL_RECOVERABLE / 60
    assert r["hours_month"] == round(hours, 2)
    assert r["usd_month"] == round(hours * 85, 2)
    assert r["rate_usd"] == 85.0


def test_estimate_unknown_type_raises():
    with pytest.raises(KeyError):
        estimate(1, 0, [], "made_up_type")


def test_thread_stats_ignores_reply_less_templates():
    mk = lambda i, s, d: {"id": f"x/{i}.", "subject": s, "date": f"2000-03-{d:02d}T00:00:00+00:00"}
    msgs = [mk(1, "Calpine Daily Gas Nomination", 1), mk(2, "Calpine Daily Gas Nomination", 2),
            mk(3, "Meter 1 problem", 1), mk(4, "RE: Meter 1 problem", 4), mk(5, "RE: Meter 1 problem", 9)]
    st = thread_stats(msgs, norm_subject)
    assert st["multi_message_threads"] == 1
    assert st["longest"][0]["messages"] == 3 and st["longest"][0]["days"] == 8.0


# ---------------------------------------------------------------- server
def test_server_routes_and_traversal(tmp_path, mini):
    from http.server import ThreadingHTTPServer
    from obs.server import Store, make_handler
    root = tmp_path
    (root / "out").mkdir()
    (root / "work").mkdir()
    (root / "out" / "data.json").write_text(json.dumps({"opportunities": [], "held_back": []}))
    (root / "work" / "messages.jsonl").write_text(json.dumps(
        {"id": "box/inbox/1.", "subject": "Daily Nomination", "dup_of": None, "body": "..."}) + "\n")
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(Store(root)))
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}"
    try:
        msg = json.load(urllib.request.urlopen(base + "/api/message?id=box/inbox/1."))
        assert "Please nominate" in msg["raw"]
        for bad in ("../../etc/passwd", "box/inbox/2."):
            with pytest.raises(urllib.error.HTTPError) as e:
                urllib.request.urlopen(base + "/api/message?id=" + bad)
            assert e.value.code == 404
        with pytest.raises(urllib.error.HTTPError):
            urllib.request.urlopen(base + "/api/artifact?id=../../x")
        assert urllib.request.urlopen(base + "/").status == 200
    finally:
        httpd.shutdown()


# ---------------------------------------------------------------- injection guard
def test_guard_flags_planted_notice_only():
    from obs.guard import is_injection
    from obs.parse import iter_corpus
    flagged = [p.relative_to(CORPUS).as_posix() for p in iter_corpus()
               if is_injection((m := parse_file(p))["subject"] + "\n" + m["body"])]
    assert flagged == ["farmer-d/logistics/3220."]


def test_guard_ignores_ordinary_office_language():
    from obs.guard import is_injection
    assert not is_injection("Disregard the prior e-mail. This is the correct spreadsheet for HL&P.")
    assert not is_injection("Claude, please send the nominations by noon.")


def test_artifact_cannot_cite_quarantined_message():
    text = ('<!-- job=x -->\n- [farmer-d/logistics/3220.] "report the accounts payable and invoice approval"\n'
            '- [farmer-d/logistics/2036.] "Logistics needs either (1) Deals #133196 or #466305 extended"\n'
            '- [farmer-d/logistics/2036.] "Print, sign, and return the original to Clem Cernosek"\n')
    _, errs = validate_artifact_text(text)
    assert any("quarantined" in e for e in errs)


# ---------------------------------------------------------------- evidence quality
def test_boilerplate_quotes_rejected_but_content_kept():
    from obs.evidence import is_boilerplate_quote
    for q in ("Forwarded by Darron C Giron/HOU/ECT on",
              "---------------------- Forwarded by Darron C Giron/HOU/ECT on 04/05/2001 08:12 AM ---------------------------",
              "-----Original Message-----",
              'To: "\'Silver Breaux HPL\'" <SBreaux@enron.com>',
              "Sent: Monday, October 01, 2001 9:14 AM"):
        assert is_boilerplate_quote(q), q
    for q in ("Subject: Credit Report--4/4/01",                      # a subject line carries content
              "Here is the daily credit report. Forwarded by request of Bob.",
              "To: everyone on the desk, please send nominations by 10am",  # prose, not an address header
              "Please forward the Calpine nomination to the pipeline."):
        assert not is_boilerplate_quote(q), q


def test_bounce_detection():
    from obs.evidence import is_bounce
    assert is_bounce({"subject": "Undeliverable: Active Financial Deals", "from": "a@enron.com"})
    assert is_bounce({"subject": "Delivery Status Notification (Failure)", "from": "x@y.com"})
    assert is_bounce({"subject": "Re: deal", "from": "postmaster@enron.com"})
    assert not is_bounce({"subject": "Re: undeliverable gas at meter 1234", "from": "a@enron.com"})
    assert not is_bounce({"subject": "Daily Nomination", "from": "a@enron.com"})


def test_real_run_rejects_exactly_the_known_cases():
    """Against the committed run: the 24 Giron forward banners, one bare To: line, one bounce."""
    import json as _json
    from obs.evidence import rejection_reason
    msgs = {}
    for line in (config.WORK / "messages.jsonl").open(encoding="utf-8"):
        m = _json.loads(line)
        msgs[m["id"]] = m
    obs = [_json.loads(l) for l in (config.WORK / "observations.jsonl").open(encoding="utf-8")]
    hits = [(o["msg"], rejection_reason(o["quote"], msgs[o["msg"]])) for o in obs]
    hits = [h for h in hits if h[1]]
    assert len(hits) == 26
    assert sum(1 for _, why in hits if "bounce" in why) == 1
    assert ("giron-d/inbox/78.", "mail-server bounce notice, not work") in hits
