# Research: sources/desktop/gnome-shell/subprojects/extensions-tool/completion/bash/gnome-extensions

Source group: `group-010335-93899dd2e0a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/subprojects/extensions-tool/completion/bash/gnome-extensions`

### Purpose
Bash completion script for the `gnome-extensions` CLI. It provides subcommand, option, and argument completion (including dynamic extension IDs, templates, directories, and zip files).

### Important symbols and configuration
- `__gnome_extensions()`: main completion handler.
- `commands="version enable disable reset info install show list create pack prefs uninstall upload"`: canonical subcommand set used for completion.
- `COMMAND=${COMP_WORDS[1]}`: selected subcommand.
- `case "${COMP_CWORD}"`:
  - `1`: complete top-level command (`help` + all subcommands).
  - `2`: special handling for `help` and extension-targeting commands.
- Dynamic extension target completion:
  - `gnome-extensions list --enabled|--disabled|--prefs|--user`
  - Uses `;;&` fallthrough to map command to the right `list_opt`.
- Subcommand-specific argument completion:
  - `create --template` → `gnome-extensions create --list-templates`
  - `pack --podir|--out-dir|-o` → directory completion
  - `pack --schema` → `*.gschema.xml`
  - `pack --extra-source` → file completion
  - `install|upload` non-option arg → `*.zip`
- Generic option completion:
  - `_parse_help $1 "help $COMMAND"` parses supported flags from command help output.
  - `compopt -o nospace` when candidate ends with `=`.

### Dependencies
- Bash only (`[ -z "$BASH_VERSION" ] && return`).
- Bash-completion helpers: `_init_completion`, `_filedir`, `_parse_help`, `compopt`.
- Runtime availability of `gnome-extensions` command for dynamic completions.

### Integration role
Registered via:
- `complete -F __gnome_extensions gnome-extensions`

This plugs into shell UX for GNOME extensions tooling and keeps completion mostly aligned with CLI help output.

### Risks / fragility
- Relies on parsing `help` text (`_parse_help`), so output format changes can break option completion.
- Dynamic completion executes CLI calls during Tab completion; can add latency or fail noisily if environment/session is not ready.
- Uses backtick command substitution and word-splitting for extension lists; unusual characters/whitespace in output could degrade completion quality.
- Uses `$2` in `compgen` calls while also using `_init_completion` (`cur`/`prev`), which may be less clear for maintenance across bash-completion versions.

### Study notes
- The `;;&` pattern is key: it conditionally falls through to later pattern checks, letting each command set `list_opt` then share one common completion block.
- This script mixes static completion (known commands) with dynamic discovery (installed extensions/templates), a common pattern for CLI tools with runtime state.

