# Research: sources/base-system/bash/examples/functions/autoload.v2
- Purpose: Extends `autoload` with managed autoload registry and option handling.
- Important symbols/config: `_AUTOLOADS` array + `_aindex`; options `-p` (print) and `-u` (unset/remove); helpers `_autoload_addlist`, `_autoload_dump`, `_autoload_remove`.
- Dependencies: Bash arrays, `getopts`, `eval`, dot-sourcing, `unset -f`.
- Integration role: Adds lifecycle control for autoloaded functions in long-lived shells.
- Risks: Relies on global mutable state; path/file expansion and `eval` remain fragile for special chars.
- Study notes: Introduces explicit bookkeeping missing in v1; still eager-resolves files during `autoload` call.
