---
description: Reviewer-style audit. Pull random claims from the finished run and show the raw-file line each one came from.
allowed-tools: Bash(python3 -m obs:*), Bash(grep:*), Read
---

1. Run `python3 -m obs verify -n ${ARGUMENTS:-20}`.
2. For 5 of the sampled lines, open `corpus/<id>` with Read and show the line that contains the quote, so a human can see the match with their own eyes.
3. Report any `BAD` line plainly. Do not fix data by hand. A bad citation means the validator has a bug, and that is what needs fixing.
