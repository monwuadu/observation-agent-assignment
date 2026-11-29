"""Every constant the pipeline depends on lives here, so the assumptions are reviewable in one place.

Nothing in this file is computed by a model. The dashboard renders HANDLING_TYPES and the
thresholds verbatim on its "Assumptions" panel so a reader can see exactly what the dollars rest on.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"
WORK = ROOT / "work"          # cached intermediate state (model outputs live here so re-runs skip them)
OUT = ROOT / "out"            # deliverables: report, data for dashboard, artifacts, run logs

MESSAGES = WORK / "messages.jsonl"
STATE = WORK / "state.json"
SHARDS = WORK / "shards"
EXTRACT = WORK / "extract"
LABELS = WORK / "labels.json"
TAXONOMY = WORK / "taxonomy.json"
ARTIFACT_JOBS = WORK / "artifact_jobs"
ARTIFACTS = OUT / "artifacts"
DATA = OUT / "data.json"
REPORT = OUT / "report.md"
RUN_LOG = OUT / "run_log.jsonl"

BLENDED_RATE_USD = 85.0

# --- parsing / sharding -------------------------------------------------------------
# Dates outside this window are treated as unusable (the corpus contains a 2031 date and
# an impossible "32 Febuary 2001 25:61:00").
DATE_MIN_YEAR = 1997
DATE_MAX_YEAR = 2002
# Duplicates: same Message-ID, or same normalized subject+body strictly within this window.
# The widest true duplicate in this corpus is 18.2h apart (a broadcast landing in two mailboxes);
# a daily template is ~24h apart, so 20h separates them. 24h was tried first and folded alternate days.
# Identical bodies further apart are real recurrences (e.g. Calpine's daily nomination template).
DUP_WINDOW_HOURS = 20
# What a model sees of one message. The parser always reads the whole file; only the
# model-facing view is capped. Truncation is marked inline so the model knows.
MODEL_BODY_CHARS = 2200
# Shard budget in characters of model-facing text (~4 chars/token -> ~33k tokens of input).
SHARD_CHARS = 130_000

# --- extraction schema ---------------------------------------------------------------
SIGNALS = ("occurrence", "handoff", "manual_step", "stall", "rework")
STALL_SIGNALS = ("stall", "rework")
QUOTE_MIN_CHARS = 12
QUOTE_MAX_CHARS = 300

# --- estimation ----------------------------------------------------------------------
# Minutes of human handling per message touching the process, and the share of that
# handling a reasonable automation would remove. These are the system's central
# assumptions; they are stated, not derived. See NOTES.md.
HANDLING_TYPES = {
    "reconciliation":       {"minutes": 25, "automatable": 0.60, "desc": "Matching volumes, meters, allocations, imbalances or invoices across systems"},
    "nomination_scheduling": {"minutes": 15, "automatable": 0.70, "desc": "Daily/monthly nominations, capacity postings, scheduling changes"},
    "deal_maintenance":     {"minutes": 15, "automatable": 0.60, "desc": "Creating, correcting or killing deal tickets in trading/risk systems"},
    "recurring_reporting":  {"minutes": 20, "automatable": 0.80, "desc": "Producing and distributing a report on a fixed cadence"},
    "request_approval":     {"minutes": 10, "automatable": 0.50, "desc": "Requests routed to someone for action or sign-off (access, credit, expenses)"},
    "coordination":         {"minutes": 10, "automatable": 0.30, "desc": "Handoffs, on-call notes, meeting and transition coordination"},
    "exception_resolution": {"minutes": 30, "automatable": 0.40, "desc": "Investigating errors, disputes and system failures"},
}
# Each stall/rework observation costs this many extra minutes, of which STALL_RECOVERABLE is
# assumed recoverable (chasing, re-sending, re-keying).
STALL_MINUTES = 20
STALL_RECOVERABLE = 0.5
# A process ships only if this many distinct canonical messages carry a validated quote.
MIN_EVIDENCE_MESSAGES = 3
# Monthly rate = touches / span of the process in months, floored at this many months so a
# burst of mail in one week is not annualised into a fantasy.
MIN_SPAN_MONTHS = 3.0

# --- acting --------------------------------------------------------------------------
# Draft an artifact when an opportunity clears BOTH bars; cap the count so drafts get attention.
# First set at $400/mo and 8 messages, which on the real run selected one opportunity: the
# corpus is four people's kept mail, so absolute dollars are small everywhere. The binding
# constraint that matters is evidence depth: a draft built on 40+ cited messages reflects how
# the work is really done; one built on 8 is guesswork. The dollar bar just keeps the long tail out.
ARTIFACT_MIN_USD_MONTH = 100.0
ARTIFACT_MIN_EVIDENCE = 40
ARTIFACT_MAX = 5
