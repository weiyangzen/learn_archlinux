# Research: sources/desktop/plasma-workspace/completions/plasmashell.zsh

Source group: `group-012488-f0f2e7e41264`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/completions/plasmashell.zsh`

**Purpose**
- Zsh completion definition for `plasmashell` (`#compdef plasmashell`).
- Provides option/flag completions and dynamic completion for package-like arguments (notably `--shell-plugin`).

**Important symbols / configuration**
- `function _plasma_list_packages()`
  - Shared helper (comment says to keep in sync with `plasmoidviewer` from `plasma-sdk`).
  - Args:
    - `descr` (completion group label)
    - `purpose` (e.g. `"shell plugin"` or `"containment"`)
    - `type` (defaults to `Plasma/Applet`)
  - Runs `kpackagetool6 --type "$type" --list --global` via `_call_program` to collect package IDs.
  - Parses first output line to discover `global_dir` probe path.
  - Special path for `purpose=="containment"`:
    - Greps `metadata.json` files under global packages for `"Plasma/Containment"`.
    - Uses zsh glob qualifiers `(N.,@r)` to avoid errors on missing dirs and include readable links/files.
  - Emits candidates through `_wanted ... compadd -a packages`.
- `_arguments -s` block defines completion UX for CLI options:
  - help/version/feedback
  - debugger and respawn/replace/standalone toggles
  - `--shell-plugin` wired to `_plasma_list_packages ... Plasma/Shell`
  - `--test` argument constrained to `*.js` files.

**Dependencies**
- Zsh completion system internals: `_arguments`, `_wanted`, `compadd`, `_call_program`, `_files`.
- External commands/files:
  - `kpackagetool6`
  - `grep`
  - Plasma package `metadata.json` layout.
- Behavioral dependency on `kpackagetool6 --list --global` output format (header parsing).

**Integration role**
- Part of Plasma Workspace shell completions.
- Bridges runtime-discovered KDE package metadata into interactive shell completion.
- Reuses logic expected to stay aligned with another KDE completion/provider script (`plasmoidviewer`).

**Risks / fragility**
- Parsing `kpackagetool6` human-readable header (`##* in` / `%/`) is format-sensitive.
- Containment detection relies on literal string match in JSON, not structured parsing (`jq` intentionally avoided).
- Assumes package directory naming maps to package ID for containment extraction.
- Potential edge cases with spaces/special chars in paths despite careful array splitting.

**Study notes**
- Good example of advanced zsh parameter expansion and glob qualifiers for robust completion scripts.
- Useful pattern: dynamic completion from tool output + fallback filesystem scan by metadata markers.
- If extending completions, keep shared helper behavior synchronized with `plasmoidviewer` to prevent drift.

