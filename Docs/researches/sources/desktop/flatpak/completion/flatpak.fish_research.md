# Research: sources/desktop/flatpak/completion/flatpak.fish

Source group: `group-009665-06eb638246d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/completion/_flatpak` (zsh)

- **Purpose**: Zsh completion entrypoint for `flatpak`; delegates completion logic to `flatpak complete` and maps returned markers to zsh completion helpers.
- **Important symbols/config**:
  - `#compdef flatpak`: binds function to `flatpak`.
  - `emulate -L zsh`: localizes zsh options.
  - `index = ${(c)#words[0,CURRENT]} + $#PREFIX + 1`: computes cursor index expected by `flatpak complete`.
  - Marker handling:
    - `__FLATPAK_FILE` → `_files`
    - `__FLATPAK_BUNDLE_FILE` → `_path_files -g '*.flatpak'`
    - `__FLATPAK_BUNDLE_OR_REF_FILE` → `_path_files -g '*.flatpak(|ref)'`
    - `__FLATPAK_DIR` → `_path_files -/`
    - `-*=`, `-*`, default tokens mapped via `compadd`.
- **Dependencies**:
  - Runtime `flatpak` binary with `complete` subcommand behavior.
  - zsh completion builtins (`_description`, `_files`, `_path_files`, `compadd`).
- **Integration role**: Thin adapter layer between shell-specific completion UX and Flatpak’s centralized completion engine.
- **Risks/edge cases**:
  - Correctness depends on `index` math matching Flatpak’s parser expectations.
  - Filename glob for “bundle or ref” uses `*.flatpak(|ref)`; this matches `.flatpak` and `.flatpakref` in zsh pattern semantics, but is easy to misread/modify incorrectly.
  - Unquoted `$words` expansion could be fragile if upstream expectations change.
- **Study notes**:
  - Verify parity of marker semantics across bash/fish/zsh adapters.
  - Confirm whether `-*=)` behavior (no suffix space) is required for all `--opt=` patterns.

## `sources/desktop/flatpak/completion/flatpak` (bash)

- **Purpose**: Bash completion function `__flatpak` wired via `complete -F`.
- **Important symbols/config**:
  - Guard: `[ -z "$BASH_VERSION" ] && return`.
  - `_get_cword :` to derive current token (`cur`).
  - Calls `flatpak complete "${COMP_LINE}" "${COMP_POINT}" "${cur}"`.
  - Marker-to-`compgen` options mapping:
    - file: `-f`
    - bundle: `-f -X '!*.flatpak'`
    - bundle/ref: `-f -X '!*.flatpak@(|ref)'`
    - dir: `-d`
  - `complete -o nospace`: suppress trailing space insertion.
- **Dependencies**:
  - Bash completion environment (`_get_cword`, `compgen`, `complete`).
  - Flatpak completion protocol tokens.
- **Integration role**: Bash-specific adapter translating Flatpak protocol tokens into `COMPREPLY`.
- **Risks/edge cases**:
  - Uses backticks for command substitution (`cur=\`_get_cword :\``), legacy style.
  - Array appends via unquoted command substitution can behave unexpectedly with whitespace-heavy filenames.
  - Special-case `cur == "="` is subtle; required for `--option=` style completion.
- **Study notes**:
  - Compare behavior on paths containing spaces/newlines against fish/zsh implementations.
  - Validate extended glob in `-X '!*.flatpak@(|ref)'` works under expected bash options.

## `sources/desktop/flatpak/completion/flatpak.fish` (fish)

- **Purpose**: Fish completion script delegating candidate generation to `flatpak complete`.
- **Important symbols/config**:
  - `__fish_complete_flatpak` captures:
    - full commandline (`commandline -p`)
    - cursor position (`commandline -C`)
    - current token (`commandline -ct`)
  - Marker mapping:
    - `__FLATPAK_FILE` → `__fish_complete_path`
    - `__FLATPAK_BUNDLE_FILE` → `__fish_complete_suffix '.flatpak'`
    - `__FLATPAK_BUNDLE_OR_REF_FILE` → both `.flatpak` and `.flatpakref`
    - `__FLATPAK_DIR` → `__fish_complete_directories`
  - Option-value behavior: if current token matches `"--*="`, echoes `"$current_token$sugg"`.
  - `__fish_flatpak_complete_files` toggles `-f` suppression for `run`/`build` after positional-arg threshold.
- **Dependencies**:
  - Fish builtins/functions (`commandline`, `string`, `__fish_complete_*`, `complete`, `math`).
  - Flatpak completion token protocol.
- **Integration role**: Fish UX adapter, with extra heuristic to decide when file completion should be enabled.
- **Risks/edge cases**:
  - Positional argument counting heuristic in `__fish_flatpak_complete_files` is command-specific and may drift if CLI semantics evolve.
  - Completion output is line-based (`while read`), so unusual tokens containing newlines would be problematic.
- **Study notes**:
  - Confirm `run/build` positional threshold (`>2`) against current Flatpak CLI argument model.
  - Check whether duplicated suffix suggestions can appear and if fish deduplicates automatically.

## `sources/desktop/flatpak/completion/meson.build`

- **Purpose**: Installs shell completion files to distro-standard data directories during build/install.
- **Important symbols/config**:
  - `install_data('flatpak', install_dir: datadir/bash-completion/completions)`
  - `install_data('_flatpak', install_dir: datadir/zsh/site-functions)`
  - `install_data('flatpak.fish', install_dir: datadir/fish/vendor_completions.d)`
- **Dependencies**:
  - Meson build system.
  - `datadir` option value from build configuration.
- **Integration role**: Packaging/install glue ensuring each shell finds its completion script automatically.
- **Risks/edge cases**:
  - Path conventions can vary by distro; relying on `datadir` and standard subpaths assumes host shell package layout compatibility.
  - Missing install-time dependency packaging (bash-completion/fish/zsh completion search paths) can make scripts present but inactive.
- **Study notes**:
  - Check downstream packaging overrides for completion install dirs.
  - Verify installed filenames match shell auto-load conventions exactly (`flatpak`, `_flatpak`, `flatpak.fish`).

