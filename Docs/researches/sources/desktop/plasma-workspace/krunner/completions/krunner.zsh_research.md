# Research: sources/desktop/plasma-workspace/krunner/completions/krunner.zsh

Source group: `group-012631-fa01e6881525`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/krunner/completions/krunner.zsh`

**Purpose**
Provides Zsh completion for the `krunner` CLI, including option flags and dynamic completion for `--runner` plugin names.

**Important symbols / configuration**
- `_krunner_runners()`: helper that builds completion candidates for `--runner`.
- `_call_program krunner-runners krunner --list | tail -n +3`: executes `krunner --list`, skipping the first two header lines.
- `lines=( ${(f)"..."} )`: splits command output into lines.
- `split=( ${(s/: /)line} )`: splits each line on `": "` into name/description fields.
- `runners+=( "${split[2]}:${split[1]}" )`: reorders fields to `value:description` format expected by `_describe`.
- `_describe -t runner 'runner' runners`: registers runner candidates for completion UI.
- `_arguments -C ...`: defines supported flags and argument behavior:
  - `-h/--help`
  - `-c/--clipboard`
  - `-d/--daemon`
  - `--replace`
  - `--runner=...` (dynamic via `_krunner_runners`)
  - `--list`
  - `*:query:` (free-form positional query)
- `ret` pattern (`local ret=1`, `_arguments ... && ret=0`, `return $ret`) follows standard zsh completion return convention.

**Dependencies**
- Zsh completion system features: `#compdef`, `_arguments`, `_describe`, `_call_program`, parameter expansion flags.
- External commands: `krunner`, `tail`.
- Assumes stable `krunner --list` text format with two-line header and `key: value` style rows.

**Integration role**
- Installed as a completion script for `krunner` in Plasma workspace packaging.
- Bridges KRunner plugin discovery (`--list`) into shell UX by making `--runner` completable without hardcoding plugin names.

**Risks / fragility**
- Parsing is format-sensitive:
  - `tail -n +3` breaks if header length changes.
  - `split` on exact `": "` fails if delimiter or spacing changes.
- No defensive checks for malformed lines; missing `split[1]/split[2]` could create bad entries.
- Runtime completion depends on `krunner` availability and responsiveness.

**Study notes**
- Good example of dynamic completion driven by command introspection.
- If extending, consider more robust parsing (e.g., guard on field count) to tolerate upstream output changes.
- Option specs in `_arguments` should stay aligned with actual `krunner` CLI flags to avoid drift.

