# Research: sources/desktop/mutter/src/third_party/renderdoc/renderdoc_app.h

Source group: `group-011711-2f5ce854acb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/src/third_party/renderdoc/renderdoc_app.h`

**Purpose**
- Vendor header exposing RenderDoc’s in-application C API via function-pointer typedefs and a versioned API struct.
- Lets host code configure capture behavior, trigger/label captures, and coordinate with RenderDoc UI without linking directly to RenderDoc at build time.

**Important symbols / configuration**
- Calling convention macro: `RENDERDOC_CC` (platform-selected `__cdecl` on Windows, empty on Linux/FreeBSD/macOS).
- Magic constants for shader debug association:
  - `RENDERDOC_ShaderDebugMagicValue_struct`
  - `RENDERDOC_ShaderDebugMagicValue_bytearray`
  - `RENDERDOC_ShaderDebugMagicValue_truncated`
- Capture option enum: `RENDERDOC_CaptureOption` (`eRENDERDOC_Option_*`) with behavior toggles like API validation, callstacks, child-process hooking, soft memory limit.
- Input/overlay enums:
  - `RENDERDOC_InputButton` (`eRENDERDOC_Key_*`)
  - `RENDERDOC_OverlayBits` (`eRENDERDOC_Overlay_*`)
- Core API struct: `RENDERDOC_API_1_6_0`, containing all function pointers through v1.6.0 and backward-compat unions for renamed APIs.
- Version negotiation:
  - `RENDERDOC_Version` constants (`1_0_0` … `1_6_0`)
  - entrypoint typedef `pRENDERDOC_GetAPI` for runtime retrieval.
- Vulkan helper macro: `RENDERDOC_DEVICEPOINTER_FROM_VKINSTANCE(inst)` to derive dispatch pointer.

**Dependencies**
- Minimal compile dependency: optional `<stdint.h>` unless `RENDERDOC_NO_STDINT` is defined.
- Platform preprocessor detection for ABI (`WIN32`, `__linux__`, `__APPLE__`, etc.).
- Runtime dependency on RenderDoc being injected/loaded and `RENDERDOC_GetAPI` being discoverable via `GetProcAddress`/`dlsym`.

**Integration role (in mutter tree)**
- Acts as a stable third-party interface boundary for optional graphics capture instrumentation.
- Typical flow: locate `RENDERDOC_GetAPI` at runtime → request API version → use function pointers only when available.
- Supports non-invasive integration: if absent, caller can no-op gracefully.

**Risks / pitfalls**
- ABI/calling-convention mismatch risk if platform macros or compile flags are wrong.
- Several functions/options are timing-sensitive (must run early, before API init or hooks become active).
- Undefined behavior warnings in API docs:
  - overlapping frame captures,
  - late `RemoveHooks`,
  - ambiguous `(device, window)` wildcard matches when multiple candidates exist.
- Deprecated aliases remain ABI-compatible but can hide technical debt (`Shutdown`, `LogFilePathTemplate`, `IsRemoteAccessConnected` names).
- Pointer-typed handles (`void *`) reduce type safety and can mask misuse across APIs.

**Study notes**
- This header is intentionally self-describing: comments encode version changelog, deprecations, and semantic behavior.
- `RENDERDOC_API_1_6_0` is the canonical layout; older API typedefs are aliases to maintain source compatibility.
- Capture-control surface is broad: config (`SetCaptureOption*`), triggering (`TriggerCapture`, `Start/EndFrameCapture`), metadata (`SetCaptureFileComments`, `SetCaptureTitle`), and UI control (`LaunchReplayUI`, `ShowReplayUI`).

