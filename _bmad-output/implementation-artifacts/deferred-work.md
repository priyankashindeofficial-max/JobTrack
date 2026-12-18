- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-s0-project-setup.md`
  summary: Align "today" for the FR01 no-future-date validator with the user's local date (TIME_ZONE is UTC; date.today() uses the OS zone, W. Europe here).
  evidence: Blind Hunter review. Verified that date.today() follows the OS clock, not Django TIME_ZONE. A mismatch appears only if FR01 mixes date.today() and timezone.localdate(), or near midnight UTC. Decide TIME_ZONE (e.g. Europe/Berlin) when building FR01. Unverified medium.
  status: resolved 2026-12-18 in fix/review-findings (TIME_ZONE Europe/Vienna, timezone.localdate()).
