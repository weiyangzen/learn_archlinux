# Research: sources/virtualization-containers/qemu/pyvenv/meson.build

Source group: `group-036563-1c5af4796ac1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pyvenv/meson.build`

### Purpose
Defines Meson build logic for **optional Python virtualenv dependency groups** in QEMU, specifically creating the `functests` group artifact. It does not manage baseline groups installed during configure (noted as handled elsewhere).

### Important symbols / configuration
- `ensuregroup_cmd = config_host['MKVENV_ENSUREGROUP'].split()`
  - Pulls command-line template from host config; behavior (including possible `--online`) is externally configured.
- `pyvenv_common_deps`
  - Inputs that trigger regeneration:
    - `pythondeps.toml`
    - `python/scripts/mkvenv.py`
- `pyvenv_wheel_dir`
  - Local wheel directory: `python/wheels` under project root.
- `pyvenv_functests_group = custom_target(...)`
  - Produces `functests.group` by invoking `ensuregroup_cmd` with forced `--online` and `--dir <wheel_dir>`, then selects group `functests`.

### Dependencies
- Meson APIs: `files()`, `custom_target()`, `meson.project_source_root()`.
- Host config key: `MKVENV_ENSUREGROUP`.
- Python dependency metadata/script: `pythondeps.toml`, `mkvenv.py`.
- Network access to PyPI is explicitly required for this group (`--online`).

### Integration role
Acts as a bridge between QEMU’s Meson build and Python environment provisioning for functional tests. The generated `functests.group` likely feeds later test/setup stages that need optional Python packages.

### Risks / caveats
- **Network dependency**: forcing `--online` can break reproducibility/offline CI.
- **Config coupling**: malformed `MKVENV_ENSUREGROUP` value can fail command construction.
- **Path assumptions**: requires expected source tree layout (`python/wheels`, dependency files).

### Study notes
- Trace where `functests.group` is consumed in test targets to understand full execution path.
- Inspect `configure` logic for `MKVENV_ENSUREGROUP` generation and when `--online` is normally added/omitted.
- Review `pythondeps.toml` schema and `mkvenv.py` argument handling to validate expected outputs.

