# Research: sources/gaming/proton/lsteamclient/winISteamHTMLSurface.c

Source group: `group-017976-94d4f0468c26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/winISteamHTMLSurface.c`

- **Purpose**: Auto-generated Win32 `thiscall` shim for `ISteamHTMLSurface` across interface versions `001` to `005`, forwarding calls from Wine-side `w_iface` to underlying `u_iface` via `STEAMCLIENT_CALL`.
- **Important symbols/configuration**:
  - Core bridge macros: `DEFINE_THISCALL_WRAPPER`, `STEAMCLIENT_CALL`, `__ASM_VTABLE`, `DEFINE_RTTI_DATA0`.
  - Per-version constructors: `create_winISteamHTMLSurface_STEAMHTMLSURFACE_INTERFACE_VERSION_00X`.
  - Per-version RTTI init: `init_winISteamHTMLSurface_rtti` gated to `__x86_64__`/`__aarch64__`.
  - Vtable slot counts grow with API evolution: `33` (v001), `35` (v002), `36` (v003), `37` (v004), `38` (v005).
  - Notable API deltas:
    - v002 adds `SetCookie`, `SetPageScaleFactor`.
    - v003 adds `SetBackgroundMode`.
    - v004 adds `SetDPIScalingFactor`.
    - v005 adds `OpenDeveloperTools` and extends `KeyDown` with `bIsSystemKey` (wrapper size changes to 20 bytes).
- **Dependencies**:
  - `steamclient_private.h` types/macros (`w_iface`, `u_iface`, param structs, alloc helpers).
  - Wine debug/string helpers: `WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE`, `IsBadStringPtrA`.
  - Assembly/vtable infrastructure and RTTI helpers generated elsewhere.
- **Integration role**: ABI compatibility layer letting Windows Steam HTML surface calls from games map cleanly into Proton’s internal Steam client backend while preserving version-specific vtable layouts.
- **Risks**:
  - High ABI fragility: wrong slot order/count or signature mismatch can silently misdispatch.
  - `IsBadStringPtrA` checks are advisory here (result unused); invalid pointers may still fail deeper.
  - Destructors are stubbed “never called”; lifecycle ownership must be enforced externally.
  - Large generated duplication increases drift risk if generator/backend definitions diverge.
- **Study notes**:
  - Treat as generated glue; debug issues by comparing against generator inputs and Steam API version contracts, not by hand-editing.
  - When diagnosing version bugs, first confirm vtable size + method order for the specific `STEAMHTMLSURFACE_INTERFACE_VERSION_00X`.
  - Verify call-path of `u_iface` allocation and teardown in surrounding factory/registry code.

## `sources/gaming/proton/lsteamclient/winISteamHTTP.c`

- **Purpose**: Auto-generated `ISteamHTTP` bridge for interface versions `001`–`003`, converting Wine-side method calls into `STEAMCLIENT_CALL` invocations on `u_iface`.
- **Important symbols/configuration**:
  - Versioned constructors: `create_winISteamHTTP_STEAMHTTP_INTERFACE_VERSION00X`.
  - RTTI bootstrap: `init_winISteamHTTP_rtti` for `__x86_64__`/`__aarch64__`.
  - Vtable sizes: `15` (v001), `25` (v002), `25` (v003).
  - API deltas:
    - v001: basic request create/send/headers/body/progress/raw post body.
    - v002+: streaming + cookie/container + UA/cert/timeout controls (`SendHTTPRequestAndStreamResponse`, `GetHTTPStreamingResponseBodyData`, `CreateCookieContainer`, etc.).
    - v003 appears ABI-equivalent to v002 in this shim (same slot count/signature set).
- **Dependencies**:
  - `steamclient_private.h` for interfaces, generated param structs, allocation/vtable helpers, call macros.
  - Wine helpers: `TRACE`, `IsBadStringPtrA`, debug channel setup.
  - Generated RTTI/ASM vtable support macros.
- **Integration role**: Exposes Steam HTTP API to Windows binaries under Proton with strict per-version ABI, including newer request/stream/cookie semantics for newer games.
- **Risks**:
  - Handle/buffer misuse risk is pushed to caller/backend: no local validation of output pointers/buffer lengths beyond forwarded params.
  - String pointer checks are non-enforcing; malformed pointers can still break downstream.
  - Resource leaks possible if callers skip `ReleaseHTTPRequest` / `ReleaseCookieContainer`.
  - Since v002 and v003 are near-identical here, accidental backend divergence could be hard to spot from shim code alone.
- **Study notes**:
  - For behavior issues, inspect backend implementation of `ISteamHTTP_*` param handlers and async callback plumbing (`pCallHandle`) rather than this wrapper.
  - For compatibility triage, map game expectation to interface version first, then verify exact vtable method index/signature in this file.
  - Keep generator and Steam header snapshots aligned; manual edits should be avoided.

