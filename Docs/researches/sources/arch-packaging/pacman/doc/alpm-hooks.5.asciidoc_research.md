# Research: `sources/arch-packaging/pacman/doc/alpm-hooks.5.asciidoc`

## Purpose
Specifies libalpm hook file format for pre/post transaction automation.

## Important Symbols / Config
- Required sections: `[Trigger]` (repeatable), `[Action]` (single)
- Trigger keys: `Operation=Install|Upgrade|Remove`, `Type=Path|Package`, `Target=...`
- Action keys: `When=PreTransaction|PostTransaction`, `Exec=...`, optional `Depends`, `AbortOnFail`, `NeedsTargets`
- Hook discovery: system hook dir plus `HookDir` from `pacman.conf`; `.hook` suffix required
- Ordering: alphabetical by filename (suffix ignored)

## Dependencies
- Coupled to libalpm transaction engine and `pacman.conf(5)` `HookDir`.

## Integration Role
Provides a standardized extension point for system-maintenance behaviors tied to package transactions.

## Risks
- Path trigger caveats (e.g., `.pacnew` handling, removal triggers) can surprise operators.
- `AbortOnFail` in pre-transaction hooks can hard-stop package operations.

## Study Notes
- Override model supports disabling hooks with higher-priority same-name file or `/dev/null` symlink.
