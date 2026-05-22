# hook.c Research

## Purpose
Implements hook file parsing, validation, trigger matching, ordering, and execution for pre/post transaction phases.

## Important Symbols And Config
- Hook models: `_alpm_hook_t`, `_alpm_trigger_t`, op/type enums.
- Parse callback: `_alpm_hook_parse_cb` (INI sections: `Trigger` and `Action`).
- Trigger match engines: package-based and path-based matching.
- Execution path: `_alpm_hook_run_hook`, `_alpm_hook_run`.
- Supports `AbortOnFail`, `NeedsTargets`, dependency checks (`Depends`).

## Dependencies
- `ini` parser, transaction add/remove lists, filelist/path matching, db package cache, chroot runner.
- Event and log callbacks for hook lifecycle messaging.

## Integration Role
- Transaction extensibility mechanism; discovers hooks from configured hookdirs and runs matching commands.
- Applies override/priority semantics by hook filename and hookdir order.

## Risks
- Multi-dimensional trigger logic (op/type/target/needs-targets) is complex and can produce hard-to-debug misfires.
- Pre-transaction parse/run failures can abort transactions depending on options.
- External command execution reliability and chroot environment correctness are critical.

## Study Notes
- Hook scanning skips non-`.hook` files and ignores overridden lower-priority duplicates.
- `NeedsTargets` mode sorts and deduplicates matches before streaming newline-delimited targets to hook stdin.
