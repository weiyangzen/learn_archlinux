# Research: sources/input/libxkbcommon/changes/tools/+no-state-report.feature.md

Source group: `group-022724-014a5b06a47e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/changes/tools/+consumed-mode.feature.md`
- **Purpose**: Changelog note introducing `--consumed-mode` for `interactive-wayland` and `interactive-x11`.
- **Important symbols/config**: New CLI flag `--consumed-mode`; likely affects how consumed modifiers/keys are reported in interactive sessions.
- **Dependencies**: Tied to `xkbcli` interactive backends for Wayland/X11.
- **Integration role**: Expands debugging/inspection behavior in interactive tooling without changing core library API directly (as documented here).
- **Risks**: Behavior ambiguity if users do not understand “consumed” semantics; possible mismatch across backends.
- **Study notes**: Follow-up should inspect tool help/man pages and implementation to confirm exact output/semantic differences.

### `sources/input/libxkbcommon/changes/tools/+controls-arg.feature.md`
- **Purpose**: Adds `--controls` argument for `xkbcli interactive-{evdev,wayland,x11}`.
- **Important symbols/config**: `--controls`; currently supports options for **sticky-keys** and **overlays**.
- **Dependencies**: Interactive frontend commands plus keyboard control state machinery.
- **Integration role**: Provides runtime control toggles for interactive testing/debugging of accessibility/layout-control behavior.
- **Risks**: Partial support (“currently only...”) can confuse users expecting broader control coverage.
- **Study notes**: Verify accepted value syntax for `--controls` and whether unsupported controls fail fast or are ignored.

### `sources/input/libxkbcommon/changes/tools/+explicit-values.feature.md`
- **Purpose**: Adds `--explicit-values` to `xkbcli compile-keymap` and `dump-keymap*`.
- **Important symbols/config**: `--explicit-values` forces serialization of all values explicitly.
- **Dependencies**: Keymap parser/serializer paths used by compile/dump commands.
- **Integration role**: Debug-focused output mode to make implicit defaults visible.
- **Risks**: Larger/noisier output may affect downstream diffs/scripts that assume compact serialization.
- **Study notes**: Compare output with/without flag to identify default elision rules in normal mode.

### `sources/input/libxkbcommon/changes/tools/+no-state-report.feature.md`
- **Purpose**: Adds `--no-state-report` to all `xkbcli interactive-*` commands.
- **Important symbols/config**: `--no-state-report` disables logging of state changes.
- **Dependencies**: Interactive event loop and state-report logging path.
- **Integration role**: Reduces output verbosity for focused testing or script consumption.
- **Risks**: Suppressing state logs can hide useful diagnostics during troubleshooting.
- **Study notes**: Confirm whether this disables only human-readable logs or also machine-consumable outputs/events.

### `sources/input/libxkbcommon/changes/tools/+state-event-api.feature.md`
- **Purpose**: Documents support for new `xkb_machine` API in interactive tools and fallback to legacy API.
- **Important symbols/config**: New API name `xkb_machine`; compatibility flag `--legacy-state-api`.
- **Dependencies**: Internal state/event handling API layer; backend commands `interactive-{evdev,wayland,x11}`.
- **Integration role**: Transitional compatibility point during API migration.
- **Risks**: Dual-path behavior can diverge; user-facing differences between new and legacy modes may create inconsistent debugging results.
- **Study notes**: Validate default path (new API) and enumerate observable behavior differences when toggling `--legacy-state-api`.

### `sources/input/libxkbcommon/changes/tools/+xkbcli-info.feature.md`
- **Purpose**: Introduces new `xkbcli info` diagnostic command.
- **Important symbols/config**: Subcommand `xkbcli info`; outputs libxkbcommon configuration information.
- **Dependencies**: Configuration discovery/introspection code and CLI command registry.
- **Integration role**: Centralized environment/debug introspection tool, likely useful before reproducing parser/layout issues.
- **Risks**: Potential leakage of environment/system details if output is shared broadly.
- **Study notes**: Capture exact fields emitted and stability guarantees for automation use.

### `sources/input/libxkbcommon/changes/tools/+zsh-completion.feature.md`
- **Purpose**: Announces zsh completion support.
- **Important symbols/config**: zsh completion scripts; references PR `#901`; contributor attribution.
- **Dependencies**: Shell integration packaging/install paths for completion files.
- **Integration role**: Improves CLI usability/discoverability of options/subcommands.
- **Risks**: Completion script drift when CLI options evolve; package install-path inconsistencies.
- **Study notes**: Check where completion scripts are installed and whether generation is manual or automated.

### `sources/input/libxkbcommon/changes/tools/.gitignore`
- **Purpose**: Empty in provided content.
- **Important symbols/config**: None visible.
- **Dependencies**: None visible.
- **Integration role**: Placeholder or intentionally empty ignore file in changelog/tools directory.
- **Risks**: If intended to ignore generated artifacts, emptiness may cause accidental tracking elsewhere.
- **Study notes**: Confirm repository-level `.gitignore` coverage for this path.

### `sources/input/libxkbcommon/changes/tools/753.feature.md`
- **Purpose**: Adds shortcut-tuning options for `xkbcli interactive-*`.
- **Important symbols/config**: `--shortcuts-mask`, `--shortcuts-mapping`.
- **Dependencies**: Interactive command input-processing and shortcut handling logic.
- **Integration role**: Enables configurable shortcut behavior during interactive sessions.
- **Risks**: Complex mapping/mask combinations can produce non-obvious behavior.
- **Study notes**: Identify precedence rules between mask vs mapping and defaults across backends.

### `sources/input/libxkbcommon/changes/tools/914.feature.md`
- **Purpose**: Adds modifier-combo remapping option to interactive tools.
- **Important symbols/config**: `--modifiers-mapping`.
- **Dependencies**: Modifier interpretation and combo dispatch logic in interactive tools.
- **Integration role**: Facilitates testing alternative modifier semantics without source changes.
- **Risks**: Remapping can conflict with existing shortcut mappings (`753` additions) and may complicate reproducibility.
- **Study notes**: Test interplay with `--shortcuts-*` options and document conflict resolution order.

### `sources/input/libxkbcommon/changes/tools/982.breaking.md`
- **Purpose**: Records behavior change: parser now lenient by default for several `xkbcli` commands.
- **Important symbols/config**: Affected commands: `compile-keymap`, `dump-keymap`, `interactive*`; restoring old behavior via `--strict`.
- **Dependencies**: Parser mode selection in CLI frontends.
- **Integration role**: Default UX shift toward permissive parsing; strictness becomes opt-in.
- **Risks**: Silent acceptance of malformed input can hide issues in CI/debug pipelines that previously failed fast.
- **Study notes**: High-priority migration note for scripts/tests; decide where `--strict` should be enforced explicitly.

### `sources/input/libxkbcommon/changes/tools/982.feature.md`
- **Purpose**: Feature counterpart to the breaking note: introduces explicit `--strict` flag.
- **Important symbols/config**: `--strict` for `compile-keymap`, `dump-keymap`, `interactive*`; described as mainly debug-oriented.
- **Dependencies**: Same parser strictness controls as `982.breaking.md`.
- **Integration role**: Provides compatibility switch and diagnostic rigor option after default leniency change.
- **Risks**: Documentation split across breaking+feature entries may cause partial understanding if only one note is read.
- **Study notes**: Treat together with `982.breaking.md`; verify exact strict-mode failure conditions and error reporting.

