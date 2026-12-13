Read docs/MASTER_SPEC.md, ROADMAP, DEVELOPMENT_LOG and the current diff before work.
Preserve existing work. Keep replay independent of proposal generation. Never trust
a schedule's own constraints or report fabricated numbers. Use CPU-only local
tests, inspect real outputs, and record unsuccessful runs as well as successes.
Review each milestone following section 65, run pytest and Ruff before shipping,
then continue from the log's next action. No history rewrites or unapproved pushes.
