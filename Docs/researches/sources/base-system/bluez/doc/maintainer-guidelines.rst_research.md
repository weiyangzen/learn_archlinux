# Research: sources/base-system/bluez/doc/maintainer-guidelines.rst

## Purpose
Defines maintainer operational rules for BlueZ repositories: history hygiene, commit message quality, coding style enforcement, file-introduction checks, and mailing-list synchronization.

## Important symbols/config
- Rule 1: strict linear history (`NO merges`, `NO branches`, `NO tags`) on primary trees.
- Suggested git safety: `[merge] ff = only`.
- Rule 2: commit message quality and identity correctness; no `Signed-off-by` in `bluez.git`, required for kernel trees.
- Rule 3: style enforcement with `apply.whitespace=error` and checkpatch hook guidance.
- Rule 4/5: new-file validation and patch-application acknowledgment on mailing list.

## Dependencies
- Git workflow discipline.
- Maintainer coordination norms across BlueZ and kernel Bluetooth trees.

## Integration role
Process governance backbone for review consistency and repository integrity.

## Risks
- Strict no-merge/no-branch policy requires disciplined contributor coordination.
- Mixed policy between `bluez.git` and kernel trees can cause signature-process confusion.

## Study notes
- Highly actionable configuration snippets for preventing common maintainer mistakes.
- Emphasizes irreversible history quality issues as enforcement rationale.
