# Research: sources/gaming/dxvk/src/meson.build

Source group: `group-017794-e890237cd491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/meson.build`

### Purpose
Top-level Meson orchestration for DXVK `src/` subcomponents. It always includes core modules, then conditionally enables DirectX API layers (`dxgi`, `d3d11`, `d3d10`, `d3d9`, `d3d8`) based on build options, with explicit dependency guards.

### Important symbols / configuration
- `subdir('...')`: pulls child Meson build scripts.
- `get_option('enable_dxgi' | 'enable_d3d11' | 'enable_d3d10' | 'enable_d3d9' | 'enable_d3d8')`: feature toggles.
- `error(...)`: hard-fail on invalid option combinations.
- `warning('Nothing selected to be built.?')`: emits warning if no top-level API target is selected.

Always-built subdirs:
- `wsi`, `util`, `spirv`, `vulkan`, `dxvk`

Conditionally built:
- `dxgi` if `enable_dxgi`
- `d3d11` if `enable_d3d11` and `enable_dxgi`
- `d3d10` if `enable_d3d10` and `enable_d3d11`
- `dxso` + `d3d9` if `enable_d3d9`
- `d3d8` if `enable_d3d8` and `enable_d3d9`

### Dependencies and constraints encoded
- `d3d11 -> dxgi` (required)
- `d3d10 -> d3d11` (required)
- `d3d8 -> d3d9` (required)
- `d3d9` additionally requires `dxso` submodule build.

These are enforced at configure time via `error()` rather than implicit link/build failures later.

### Integration role
Acts as the feature-gating hub between user-facing Meson options and actual source-tree inclusion. It defines legal API build matrices and prevents unsupported partial builds before compilation starts.

### Risks / quirks
- Warning string typo/punctuation oddity: `'Nothing selected to be built.?'` (cosmetic but noisy for QA scripts parsing warnings).
- “Nothing selected” check only considers `d3d8`, `d3d9`, `dxgi`; this is logically consistent with enforced chains, but future feature flags could make this check stale if new top-level outputs are added.
- Any change to dependency chains here must stay aligned with code-level assumptions in subdirs.

### Study notes
- Start dependency mapping from this file before diving into per-API subdirs.
- Verify option defaults in project-level `meson_options.txt` to understand common build paths.
- If troubleshooting missing binaries, first confirm option combination satisfies these guard clauses.

