# Research: sources/graphics/mesa/src/etnaviv/meson.build

Source group: `group-020898-8c732928d47b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/etnaviv/meson.build`

### Purpose
Top-level Meson entrypoint for the `etnaviv` driver subtree in Mesa. It establishes include scope and wires in component subdirectories so they are built as part of the overall graphics stack.

### Important symbols / configuration
- `inc_etnaviv = include_directories(['.'])`
  - Defines an include directory object rooted at the current `etnaviv` directory, likely consumed by child `meson.build` files to resolve local headers.
- `subdir('common')`, `subdir('hwdb')`, `subdir('drm')`, `subdir('isa')`
  - Unconditionally includes core etnaviv build modules.
- `if with_tools.contains('drm-shim') ... subdir('drm-shim')`
  - Optional tool-gated inclusion; `drm-shim` is only configured when the global `with_tools` option includes that entry.

### Dependencies
- Relies on Meson primitives: `include_directories`, `subdir`, conditional `if`.
- Relies on externally defined `with_tools` (not defined in this file), so behavior depends on higher-level Mesa build configuration.
- Downstream dependencies are delegated to each included subdirectory’s own `meson.build`.

### Integration role
Acts as a composition layer between the Mesa root/build system and etnaviv internal modules. It is the switchboard deciding which etnaviv parts are always built versus tool-conditional.

### Risks / maintenance concerns
- Hidden coupling to `with_tools`: if that option shape changes upstream, optional `drm-shim` inclusion may silently break.
- Any missing/renamed subdirectory causes configure-time failure.
- `inc_etnaviv` must stay consistent with header layout; directory refactors can create include path drift.

### Study notes
- Next files to inspect for actual behavior and artifacts:  
  - `etnaviv/common/meson.build`  
  - `etnaviv/hwdb/meson.build`  
  - `etnaviv/drm/meson.build`  
  - `etnaviv/isa/meson.build`  
  - `etnaviv/drm-shim/meson.build` (optional path)  
- To understand build toggles, trace where `with_tools` is declared and populated in Mesa’s top-level Meson options/config.

