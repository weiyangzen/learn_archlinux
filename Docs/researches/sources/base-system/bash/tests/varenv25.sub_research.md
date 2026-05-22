# Research: sources/base-system/bash/tests/varenv25.sub

## Purpose
Tests post-5.2 behavior where `readonly` inside nested calls should target previous local scope arrays/integers similarly to scalars.

## Important symbols/config
- Global declarations: `string`, `int` (`-i`), `array` (`-a`).
- `init_vars`: sets `readonly string/int/array`, prints with `local -p`.
- `foo`: declares local versions then calls `init_vars`.
- `init_vars2` + `foo2`: readonly arithmetic assignment to previous-scope local integer.
- `foo3`: calls `init_vars` with no local placeholders.

## Dependencies
- Bash attribute system (`readonly`, `-i`, `-a`), local-scope resolution.

## Integration role
Regression suite for readonly attribute targeting across call stack frames and type classes.

## Risks
- Multi-command line in `init_vars` is dense; failures can be hard to isolate.
- Behavior is version-sensitive by design.

## Study notes
- Compare `local -p` outputs inside helper and caller to verify which scope was modified.
