# Research: sources/gaming/wine/dlls/dxgi/utils.c

Source group: `group-018816-d7ffd07cee31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dxgi/utils.c`

**Purpose**
- Central DXGI utility bridge layer between Wine’s `dxgi` frontend and `wined3d` backend.
- Provides enum/descriptor translation, debug string formatting, swapchain descriptor adaptation, and DXGI private-data helpers.

**Important symbols / configuration**
- `WINE_DXGI_TO_STR`: macro used to generate enum-to-string switch cases.
- Debug helpers:
  - `debug_feature_level()`
  - `debug_dxgi_format()`
  - `debug_dxgi_mode()`, `debug_dxgi_mode1()`
  - `dump_feature_levels()`
- Format conversion pair (core compatibility surface):
  - `dxgi_format_from_wined3dformat()`
  - `wined3dformat_from_dxgi_format()`
- Descriptor conversion helpers:
  - `dxgi_sample_desc_from_wined3d()`
  - `wined3d_sample_desc_from_dxgi()`
  - `wined3d_display_mode_from_dxgi()`, `wined3d_display_mode_from_dxgi1()`
  - `dxgi_usage_from_wined3d_bind_flags()`
  - `wined3d_bind_flags_from_dxgi_usage()`
- Swapchain flags/constants:
  - `DXGI_WINED3D_SWAPCHAIN_FLAGS` baseline internal flags mask.
  - `dxgi_swapchain_flags_from_wined3d()`
  - `wined3d_swapchain_flags_from_dxgi()`
  - `wined3d_swapchain_desc_from_dxgi()` validates DXGI swap effect/flags and builds `wined3d_swapchain_desc`.
- Private data API wrappers:
  - `dxgi_get_private_data()`
  - `dxgi_set_private_data()`
  - `dxgi_set_private_data_interface()`
  - Uses `wined3d_mutex_lock()` and `wined3d_private_store_*`.

**Dependencies**
- Internal header: `dxgi_private.h`.
- COM/DXGI types: `DXGI_FORMAT`, `DXGI_MODE_DESC(1)`, `DXGI_SWAP_CHAIN_DESC1`, `IDXGIOutput`, `IUnknown`.
- Wine infrastructure: debug channels (`TRACE/WARN/FIXME`), `wine_dbg_sprintf`.
- `wined3d` enums/structs/store APIs (`enum wined3d_format_id`, bind/swapchain flags, private store/mutex).

**Integration role**
- Acts as the canonical adaptation point where DXGI-facing objects are translated to backend `wined3d` objects and flags.
- Logging helpers are reused across DXGI object implementations to keep diagnostics readable.
- Private-data wrappers enforce DXGI semantics (size query, `MORE_DATA`, `NOT_FOUND`, COM refcount behavior for stored interfaces).

**Risks / gaps**
- Large bidirectional format switches are manual and high-maintenance; any missing new format silently degrades to `UNKNOWN` + `FIXME`.
- Several DXGI fields are explicitly ignored or partially handled (`Scaling`, `AlphaMode`, stereo, fullscreen scanline/scaling); behavior may diverge from native DXGI.
- `dxgi_rational_to_uint()` truncates fractional refresh rates (integer division), which can lose precision (e.g., 60000/1001).
- `wined3d_scanline_ordering_from_dxgi()` only maps `UNSPECIFIED` and `PROGRESSIVE`; interlaced variants fall into `FIXME`.
- In `dxgi_swapchain_flags_from_wined3d()`, unhandled-flag diagnostic prints `flags` rather than remaining `wined3d_flags` (likely logging bug, reduces debuggability).

**Study notes**
- Verify round-trip symmetry of format mappings and bind/swapchain flag mappings when adding new DXGI or wined3d enums.
- Audit all `FIXME("Ignoring ...")` paths for compatibility-sensitive apps (fullscreen transitions, composition, HDR/alpha workflows).
- Track callsites of `wined3d_swapchain_desc_from_dxgi()` to confirm assumptions around `IDXGIOutput` nullability and swap effect constraints.
- Private data helpers are a good reference for expected DXGI COM semantics under Wine (size negotiation + interface AddRef behavior).

