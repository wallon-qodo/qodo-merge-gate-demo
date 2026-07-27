# Enforced-Rules Demo — two gates, three things to highlight

This repo blocks merges two independent ways. In a demo, point to each portion in order.

## Portion 1 — DETERMINISTIC gate (semgrep, CI status check)
- **What:** `.semgrep.yml` = AST/regex matchers for the same rules (CWE-798, CWE-89, CWE-327, CWE-502, CWE-78). Runs in CI via `.github/workflows/security-gate.yml`.
- **Point to:** the **"Deterministic Security Gate (semgrep)"** check on the PR (❌ red X on a violation).
- **Say:** *"This is a mechanical matcher — re-run it 100 times, identical result. It blocks the exact pattern, no model involved."*

## Portion 2 — CONTEXTUAL gate (Qodo, review vote)
- **What:** Qodo reviews the diff, cites each violation to its enforced platform rule, and `merge_automation` casts a REQUEST_CHANGES review.
- **Point to:** the **qodo-code-review** findings ("📘 Rule violation", CWE/OWASP/NIST tags) and the bot's **Changes requested** review.
- **Say:** *"This is context-aware — it catches variants a regex misses and explains each finding with its framework citation."*

## Portion 3 — ENFORCEMENT (branch protection)
- **What:** `main` requires the semgrep status check AND a passing review + approval.
- **Point to:** the greyed-out **Merge** button and the "Required" checks list.
- **Say:** *"Branch protection makes both gates blocking. Deterministic for must-never-merge patterns; Qodo for judgment. Defense in depth."*

## Demo flow
1. Open the **insecure PR** → Portion 1 (semgrep ❌) → Portion 2 (Qodo changes requested) → Portion 3 (merge blocked).
2. Open the **secure PR** → semgrep ✅ + Qodo approved → merge allowed.

## One-liner
> Deterministic rules block the patterns that are always wrong; Qodo blocks the things that need judgment — and branch protection enforces both.
