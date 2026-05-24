# Research: sources/graphics/wlroots/include/meson.build

Source group: `group-022281-41b08963a3ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wlroots/include/meson.build`

### Purpose
Controls installation and generation of wlroots public/internal headers under `include/`, with feature-gated header exclusion so only enabled backend/renderer APIs are shipped.

### Important Symbols / Configuration
- `subdir('wlr')`: enters nested include build logic first.
- `exclude_files`: starts with base exclusions:
  - `meson.build`, `config.h.in`, `version.h.in`
- Feature-gated exclusions via `features.get(...)`:
  - `drm-backend` off: exclude `backend/drm.h`, `types/wlr_drm_lease_v1.h`
  - `libinput-backend` off: exclude `backend/libinput.h`
  - `x11-backend` off: exclude `backend/x11.h`
  - `xwayland` off: exclude `xwayland.h`
  - `gles2-renderer` off: exclude `render/egl.h`, `render/gles2.h`
  - `vulkan-renderer` off: exclude `render/vulkan.h`
  - `session` off: exclude `backend/session.h`
- `install_subdir('wlr', install_dir: get_option('includedir') / versioned_name, exclude_files: exclude_files)`: installs headers into versioned include namespace while filtering files.
- `foreach name, have : internal_features ... internal_config.set10('HAVE_' + name.underscorify().to_upper(), have)`: emits `HAVE_*` macros.
- `configure_file(... output: 'config.h', configuration: internal_config)`: generates `config.h`; appended to `wlr_files`.

### Dependencies
- Meson variables expected from parent scope:
  - `features`, `internal_features`, `internal_config`, `versioned_name`, `wlr_files`
- Meson built-ins used:
  - `install_subdir`, `configure_file`, `set10`, string transforms (`underscorify`, `to_upper`).

### Integration Role
Acts as the include-export gate between build feature toggles and installed developer-facing headers. Keeps installed API surface aligned with enabled components and provides compile-time `HAVE_*` feature macros via generated `config.h`.

### Risks / Gotchas
- Feature toggle mismatch between build and downstream expectations can hide needed headers.
- `config.h` macro naming depends on `internal_features` keys; renaming keys changes macro ABI for internal consumers.
- Versioned include dir (`versioned_name`) affects include paths; packaging/tooling must match.

### Study Notes
- Trace where `features` and `internal_features` are defined to understand full feature matrix.
- Compare with `include/wlr/` tree to map which headers are always installed vs conditional.
- Verify downstream code includes generated `config.h` path consistently with versioned include layout.

