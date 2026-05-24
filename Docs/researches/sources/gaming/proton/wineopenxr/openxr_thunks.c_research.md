# Research: sources/gaming/proton/wineopenxr/openxr_thunks.c

Source group: `group-018295-0b3ac0bc6735`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/wineopenxr/openxr_thunks.c`

### Purpose
Auto-generated OpenXR thunk layer for Wine’s `wineopenxr`, bridging guest-side OpenXR calls to host-side Unix/OpenXR entrypoints. It mostly wraps API calls, marshals a few structures/handles, and registers all callable thunks in a Unix call table.

### Important symbols and configuration
- `WINE_DEFAULT_DEBUG_CHANNEL(openxr)`: enables per-call `TRACE`/`FIXME` logging in the `openxr` channel.
- `#ifdef _WIN64`: most thunk implementations and the Unix call table are gated to Win64 builds.
- `convert_XrInstanceCreateInfo_win64_to_host(...)`: special-case conversion for `XrInstanceCreateInfo` + `pNext` chain.
- `g_xr_host_instance_dispatch_table.p_xr*`: main host dispatch vector used by almost all thunks.
- `wine_*_from_handle(...)` + `host_*` fields: converts wrapped Wine handles (notably instance/session/swapchain) to host handles before dispatch.
- `wine_xrCreateInstance`, `wine_xrCreateSession`, `wine_xrCreateSwapchain`, `wine_xrGetVulkan*`, etc.: helper wrappers for calls requiring extra Wine-side handling.
- `xr_extensions[]` + `wine_xr_extension_supported(...)`: generated extension allowlist with linear string matching.
- `wine_xr_is_type_wrapped(...)`: declares only `XR_OBJECT_TYPE_INSTANCE`, `XR_OBJECT_TYPE_SESSION`, `XR_OBJECT_TYPE_SWAPCHAIN` as wrapped object types.
- `__wine_unix_call_funcs[]`: ordered Unix thunk export table; `C_ASSERT(... == unix_count)` enforces ABI/count sync.

### Dependencies
- Headers: `config.h`, `stdlib.h`, `openxr_private.h`.
- Runtime dependencies:
  - Wine conversion helpers (`init_conversion_context`, `conversion_context_alloc`, `free_conversion_context`).
  - Wine handle wrappers/unwrappers (`wine_instance_from_handle`, `wine_session_from_handle`, `wine_swapchain_from_handle`).
  - Host dispatch table population done elsewhere (`init_openxr` is entry 0 in table).
  - OpenXR type/enum/function declarations from generated/private OpenXR headers.

### Integration role
- Acts as the generated glue between guest Windows OpenXR ABI and host runtime ABI.
- Ensures every exported thunk index aligns with `unix_count` and expected Unixlib dispatch order.
- Central place where extension coverage and thunk availability track the upstream `xr.xml` registry.

### Risks / sharp edges
- Generated file: manual edits are ephemeral and will be overwritten.
- `convert_XrInstanceCreateInfo_win64_to_host` only explicitly handles unknown vendor types by heuristic (`type >> 16 == 0x7ead`) and fixed 32-byte copy; unhandled `pNext` structs trigger `FIXME`, risking dropped extension data.
- Most thunks do no argument validation/null-guarding beyond direct forwarding; safety relies on callers/host runtime.
- Extension lookup is O(N) linear scan (likely fine, but not optimized).
- Build/config coupling: `__wine_unix_call_funcs` is `_WIN64`-gated while count assertions must remain consistent with compilation units and `unix_count`.

### Study notes
- Best read pattern is by categories: lifecycle (`Create*`/`Destroy*`), frame/swapchain (`BeginFrame`/`EndFrame`/`WaitFrame`), input/actions, spatial APIs, and vendor extensions.
- For behavior differences, focus on thunks that call `wine_xr*` helpers instead of direct dispatch; those are the likely policy/conversion hotspots.
- If debugging call mismatches/crashes, verify:
  1. handle unwrap path (`wine_*_from_handle`) is used where required,  
  2. thunk order matches `unix_count`,  
  3. `pNext` conversion coverage for new extension structs.

