# example-repo

A deliberately tiny Python service used to prove that a **specific Qodo rule
blocks a PR** via `merge_automation`.

- `app.py` — clean baseline: the API token is read from the environment.
- The test PR (see `../defect/`) introduces a **hardcoded credential**, which
  trips the enforced rule `SEC-NO-HARDCODED-SECRETS` and drives a
  `REQUEST_CHANGES` merge block.

This repo is the thing you connect to Qodo (GitHub App) and open the test PR
against. It is separate from the tooling in the parent directory.
