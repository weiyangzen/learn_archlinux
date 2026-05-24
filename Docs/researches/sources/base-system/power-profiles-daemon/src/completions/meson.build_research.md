# Research: sources/base-system/power-profiles-daemon/src/completions/meson.build

Source group: `group-004363-c5f23e29511d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/power-profiles-daemon/src/completions/meson.build`

### Purpose
Defines Meson build logic to generate and install shell completion scripts for `powerprofilesctl` (Bash and Zsh) at build/install time.

### Important Symbols / Configuration
- `generate_completion = [python3, powerprofilesctl, '--print-completion']`
  - Base command used to emit completion content for a requested shell.
- `completions_common`
  - Shared `custom_target` kwargs:
    - `env`: sets `PPD_COMPLETIONS_GENERATION=1` during generation.
    - `capture: true`: captures command stdout into the output file.
    - `install: true`: installs generated output.
- `bashcomp.found()`
  - Gate for Bash completion generation.
- `bashcomp.get_variable(...)`
  - Resolves Bash completion install directory from pkg-config.
  - Uses conditional `pkgconfig_define`:
    - `>= 2.10`: define `datadir`.
    - older: define `prefix`.
- `zshcomp`
  - Gate/path option for Zsh completion generation.
- `custom_target(...)`
  - `bash-completion` outputs `powerprofilesctl`.
  - `zsh-completion` outputs `_powerprofilesctl`.

### Dependencies
- Meson variables/options expected from higher-level build files:
  - `python3`, `powerprofilesctl`, `bashcomp`, `zshcomp`, `prefix`.
- Runtime/build dependency on `powerprofilesctl --print-completion <shell>` behavior.
- Bash completion pkg-config metadata for install path resolution.

### Integration Role
This file is a packaging/build integration point between the CLI (`powerprofilesctl`) and distro/user shell UX:
- Ensures completions are generated from current CLI definitions (not static files).
- Installs completion artifacts into shell-specific directories when support is available/enabled.

### Risks
- If `powerprofilesctl --print-completion` output format changes, generated completions may break silently.
- Bash install-dir logic depends on version comparison and pkg-config variable availability.
- `zshcomp` being false/unset skips zsh completion entirely.
- Generation relies on environment flag `PPD_COMPLETIONS_GENERATION`; behavior outside this mode may differ.

### Study Notes
- Good example of Meson `custom_target` + `capture` pattern for generated assets.
- Version-conditional path handling (`version_compare`) is used to preserve compatibility with older Bash completion packaging conventions.
- Completions are intentionally generated during build, reducing drift versus checked-in static completion files.

