# Research: sources/base-system/bash/tests/varenv21.sub

## Purpose
Verifies `local -` behavior (saving/restoring shell option state) within functions.

## Important symbols/config
- Initializes `IGNOREEOF=0`, inspects via `shopt -o ignoreeof`.
- `f` with `local -` modifies options (`set +o ignoreeof` or `set -m -H +B; set -u`).
- `local -p` inside function to ensure `local -` is represented.
- Compares `before="$-|$SHELLOPTS"` and `after="..."` with `case` match.

## Dependencies
- Bash option introspection (`$-`, `SHELLOPTS`), `shopt -o`, `local -` extension.

## Integration role
Regression coverage for option-state stack semantics around function-local option changes.

## Risks
- Depends on shell invocation flags and job-control capability (`set -m`).
- Output-sensitive assertion (`match 1` vs `bad 1`).

## Study notes
- `local -` is uncommon and Bash-specific; test ensures caller option state restoration is complete.
