# Research: sources/desktop/gtk/tools/completions/gtk4-rendernode-tool

Source group: `group-010810-3ad0d1620b50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/tools/completions/gtk4-builder-tool`

- **Purpose**: Bash completion function for `gtk4-builder-tool`, guiding subcommand and option completion.
- **Important symbols/config**:
  - Function: `_gtk4_builder_tool`
  - Top-level subcommands offered at word 1: `validate simplify enumerate preview render screenshot`
  - Option-value guards (`case "${prev}"`): `--id`, `--css`, `--` return early (no suggestion list).
  - Subcommand option maps:
    - `validate`: `--help --deprecations`
    - `simplify`: `--help --replace --3to4`
    - `enumerate`: `--help --callbacks`
    - `preview`: `--help --id --css`
    - `render|screenshot`: `--help --id --css --node --force`
  - Registration: `complete -o default -F _gtk4_builder_tool gtk4-builder-tool`
- **Dependencies**: Bash completion environment (`COMP_WORDS`, `COMP_CWORD`, `COMPREPLY`, `compgen`), installed `gtk4-builder-tool`.
- **Integration role**: Shell UX layer for GTK tooling; improves discoverability and reduces CLI input errors.
- **Risks**:
  - Static option lists may drift from real CLI on GTK updates.
  - Early-return for `--id/--css` gives no context-aware completion (IDs/CSS paths not suggested).
- **Study notes**:
  - Pattern is reusable: word-1 subcommand switch + per-subcommand option whitelist.
  - `-o default` keeps fallback filename completion behavior.

---

### `sources/desktop/gtk/tools/completions/gtk4-image-tool`

- **Purpose**: Bash completion for `gtk4-image-tool`, including dynamic completion for format-related flags.
- **Important symbols/config**:
  - Function: `_gtk4_image_tool`
  - Subcommands: `compare convert info relabel show play`
  - Value-taking options with early return: `--output`, `--`, `--cicp`
  - Dynamic completions:
    - `--format`: runs `gtk4-image-tool convert --format=help foo bar | tail --lines=+3`
    - `--color-state`: similar runtime query via `--color-state=help`
  - Subcommand option maps include:
    - `compare`: `--output --quiet`
    - `convert`: `--format --color-state --cicp`
    - `show/play`: `--undecorated` (+ `--size` for `play`)
  - Registration: `complete -o default -F _gtk4_image_tool gtk4-image-tool`
- **Dependencies**:
  - Bash completion primitives.
  - Runtime invocation of `gtk4-image-tool` and `tail` for dynamic candidate generation.
- **Integration role**: Stronger than static completion by reflecting tool-reported valid formats/color states.
- **Risks**:
  - Completion speed/reliability depends on executable startup and output format stability.
  - Parsing by `tail --lines=+3` is brittle if help output layout changes.
- **Study notes**:
  - Good example of “self-describing CLI” completion.
  - Could be hardened with caching or stricter parsing if latency becomes noticeable.

---

### `sources/desktop/gtk/tools/completions/gtk4-path-tool`

- **Purpose**: Bash completion for `gtk4-path-tool` path-processing/visualization commands.
- **Important symbols/config**:
  - Function: `_gtk4_path_tool`
  - Subcommands: `decompose reverse restrict show render info`
  - Value-taking guards: `--start`, `--end`, color flags (`--fg-color --bg-color --point-color`), and `--`
  - Subcommand option maps:
    - `decompose`: geometry allowances (`--allow-quad --allow-cubic --allow-conic`)
    - `restrict`: `--start --end`
    - `show|render`: extensive rendering/stroking/fill flags (`--fill-rule`, `--line-width`, `--dashes`, `--zoom`, etc.)
  - Registration: `complete -F _gtk4_path_tool gtk4-path-tool` (no `-o default`)
- **Dependencies**: Bash completion built-ins only; no dynamic subprocess calls.
- **Integration role**: Encodes a large option surface for visual/path rendering workflows.
- **Risks**:
  - No default completion fallback may reduce filename completion convenience for positional args.
  - Large static option string is maintenance-heavy and vulnerable to upstream drift.
- **Study notes**:
  - Clear grouping by command complexity (`show/render` has richest option set).
  - Candidate for factoring shared render options if maintained in multiple scripts.

---

### `sources/desktop/gtk/tools/completions/gtk4-rendernode-tool`

- **Purpose**: Bash completion for `gtk4-rendernode-tool`, including renderer and path-like option completions.
- **Important symbols/config**:
  - Function: `_gtk4_rendernode_tool`
  - Subcommands listed at word 1: `benchmark compare extract info show render`
  - Option-value behavior:
    - `--renderer`: completes `cairo ngl vulkan`
    - `--output`: filename completion (`compgen -o filenames`)
    - `--dir`: directory completion (`compgen -o dirnames`)
    - `--runs` and `--` return without suggestions
  - Subcommand option maps:
    - `benchmark`: `--renderer --runs --no-download`
    - `compare`: `--renderer --output --quiet`
    - `extract`: `--dir --verbose`
    - `render`: `--renderer --dont-move`
    - Also includes `convert` case with recolor/size options.
  - Registration: `complete -o default -F _gtk4_rendernode_tool gtk4-rendernode-tool`
- **Dependencies**: Bash completion primitives; no dynamic external parsing.
- **Integration role**: Adds context-aware completions for renderer selection and filesystem targets.
- **Risks**:
  - **Potential inconsistency**: `convert` has an option case but is missing from top-level `commands`; likely unreachable via first-argument completion.
  - Static renderer list may desync if GTK adds/removes backends.
- **Study notes**:
  - Best example here of typed path completion (`filenames` vs `dirnames`).
  - Audit recommended for command-list/case-list parity across completion scripts.

