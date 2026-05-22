# Research: sources/base-system/bluez/doc/coding-style.rst

## Purpose
Defines BlueZ-specific coding style on top of Linux kernel style, including mandatory (`M*`) and optional (`O*`) conventions.

## Important symbols/config
- Kernel-style baseline + `checkpatch.pl --no-tree` usage.
- Explicit exception: `Signed-off-by` is not used for `bluez.git` userspace tree.
- Mandatory rules include:
  - blank-line spacing around control blocks,
  - multiline comment format,
  - operator spacing,
  - line wrapping strategy,
  - cast spacing,
  - no needless initialization,
  - include/header element ordering,
  - internal header no include guards,
  - enum naming and exhaustive enum switch handling,
  - `sizeof(...)` parentheses,
  - `void` in empty parameter lists.

## Dependencies
- Linux kernel coding style policy.
- Compiler warnings for enum switch completeness.

## Integration role
Primary style quality bar for BlueZ contributors and review tooling alignment.

## Risks
- Some rules are unusual vs common C conventions (e.g., internal header guard prohibition), causing newcomer friction.
- Static examples can become stale if tooling expectations change.

## Study notes
- Strongly practical with before/after snippets.
- Optional guidance (`O1`) encourages simpler control flow and early exits.
