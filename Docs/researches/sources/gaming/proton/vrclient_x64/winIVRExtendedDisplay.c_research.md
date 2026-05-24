# Research: sources/gaming/proton/vrclient_x64/winIVRExtendedDisplay.c

Source group: `group-018225-536c3ae209a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/winIVRControlPanel.c`

- **Purpose:** Auto-generated Wine/Proton bridge for `IVRControlPanel` version `006`; forwards 28 undocumented methods (`undoc1`…`undoc28`) from Windows-side `w_iface` to Unix-side `u_iface`.
- **Important symbols/config:** `DEFINE_THISCALL_WRAPPER(...)` for calling convention shims, per-method params structs, `VRCLIENT_CALL(...)` dispatch, RTTI via `DEFINE_RTTI_DATA0`, vtable assembly block, and dual constructors (`create_*` and `create_*_FnTable`).
- **Dependencies:** `vrclient_private.h`, `flatapi.h`, Wine heap/memory APIs (`HeapAlloc`, `HeapFree`, `VirtualFree`), thunk helpers (`alloc_thunks`, `init_thunk`), tracing macros.
- **Integration role:** Provides ABI-stable COM-like vtable object used by VR runtime interop; `FnTable` path supplies runtime-generated thunk table (likely for foreign-call marshalling/callback compatibility).
- **Risks:** Undocumented methods mean semantic opacity; correctness depends entirely on preserved signature/arg-count ordering. Vtable index drift or wrong thunk arg metadata can silently corrupt calls.
- **Study notes:** Treat as generated ABI glue, not logic layer. If behavior breaks, compare method order/arg counts and params struct layouts with generator inputs and `flatapi` definitions.

## `sources/gaming/proton/vrclient_x64/winIVRDriverManager.c`

- **Purpose:** Bridge for `IVRDriverManager_001` exposing driver enumeration/query APIs (`GetDriverCount`, `GetDriverName`, `GetDriverHandle`, `IsEnabled`).
- **Important symbols/config:** 4-entry vtable, straight `VRCLIENT_CALL` forwarding, standard create/destroy + `FnTable` thunk variant, RTTI init for x86_64/aarch64.
- **Dependencies:** Same vrclient/Wine/thunk infrastructure as other wrappers.
- **Integration role:** Lets Windows VR apps query active OpenVR drivers through Proton boundary without native driver ABI exposure.
- **Risks:** Buffer-size correctness (`GetDriverName`) and index validity are delegated to caller/runtime; wrapper adds no guardrails.
- **Study notes:** Good reference “minimal wrapper” file: one-to-one params, no local struct translation.

## `sources/gaming/proton/vrclient_x64/winIVRExtendedDisplay.c`

- **Purpose:** Bridge for `IVRExtendedDisplay_001` display geometry/output mapping (`GetWindowBounds`, `GetEyeOutputViewport`, `GetDXGIOutputInfo`).
- **Important symbols/config:** 3 methods, pure out-parameter forwarding, generated thunk table with arg counts 4/5/2.
- **Dependencies:** Standard vrclient dispatch + Wine alloc/free and thunk plumbing.
- **Integration role:** Supplies compositor/display placement info for mirror/output handling on Windows apps running via Proton.
- **Risks:** Out-pointer ownership/lifetime unchecked here; misuse by caller can crash despite valid runtime.
- **Study notes:** Useful when tracing desktop mirror/viewport issues; inspect returned coords/adapter indices at call boundary.

## `sources/gaming/proton/vrclient_x64/winIVRHeadsetView.c`

- **Purpose:** Bridge for `IVRHeadsetView_001` spectator/headset-view controls (size, mode, cropping, aspect, blend range).
- **Important symbols/config:** 9 methods; mixed return types (`uint32_t`, `int8_t`, `float`, `void`). In thunk init, `SetHeadsetViewBlendRange` marks floating-point handling (`TRUE` flag).
- **Dependencies:** Common vrclient wrapper stack with thunk generation and RTTI.
- **Integration role:** Enables apps/tools to tune HMD preview rendering behavior through Proton.
- **Risks:** Float ABI marshalling errors are a key risk area; incorrect thunk metadata for FP args/returns would produce subtle rendering/control bugs.
- **Study notes:** Compare float-argument methods across files to understand thunk flag semantics (`TRUE, FALSE` / `TRUE, TRUE` patterns).

## `sources/gaming/proton/vrclient_x64/winIVRIOBuffer.c`

- **Purpose:** Bridges `IVRIOBuffer` versions `001` and `002` for runtime IO buffers (`Open/Close/Read/Write/PropertyContainer`), with `002` adding `HasReaders`.
- **Important symbols/config:** Two complete interface blocks in one file; versioned vtables and constructors; shared wrapper pattern per version.
- **Dependencies:** Standard vrclient/flatapi + Wine memory + thunk utilities.
- **Integration role:** Cross-boundary transport for buffered runtime data channels used by VR components.
- **Risks:** Binary IO pointers and byte counts are passed through raw; no local validation. Version mismatch (001 vs 002 expectations) can manifest as missing method behavior.
- **Study notes:** Track which interface version callers bind to; `HasReaders` presence is a quick discriminant for runtime capability/version path.

## `sources/gaming/proton/vrclient_x64/winIVRInput.c`

- **Purpose:** Large multi-version bridge for `IVRInput` (`003`, `004`, `005`, `006`, `007`, `010`, `011`) covering action manifests, digital/analog/pose/skeletal input, haptics, bindings UI/info, legacy-input state, plus later features (dominant hand, component state, binding variants, eye tracking in `011`).
- **Important symbols/config:**  
  - Repeated versioned wrappers and vtables with strictly ordered method slots.  
  - Local temporary `w_*` structs + `memcpy` for size-clamped marshaling in many data-return methods.  
  - Explicit size checks returning `VRInputError_WrongType` (`2`) for specific skeletal structs.  
  - Thunk init flags indicate FP/ABI-sensitive calls (notably pose/haptics/eye-tracking methods).
- **Dependencies:** `flatapi` type universe (`VRActiveActionSet_t_*`, `w_Input*`, `InputBindingInfo_t_*`, `VRBoneTransform_t`, etc.), Wine memory APIs, thunk allocator/init, tracing/warn macros.
- **Integration role:** Core compatibility surface for OpenVR input across multiple SteamVR API generations, allowing older/newer Windows titles to function against Proton runtime.
- **Risks:**  
  - Highest ABI fragility in this group due to many versions and evolving signatures.  
  - Wrong struct sizes, wrong version binding, or mismatched thunk FP metadata can cause silent bad state or explicit wrong-type errors.  
  - Copy-in/copy-out patterns depend on accurate local wrapper struct definitions.
- **Study notes:**  
  - Analyze per-version deltas first (added/renamed methods, extra params like `ulRestrictToDevice`).  
  - Validate method order in vtables against expected OpenVR interface definitions.  
  - For bugs, isolate by interface version before debugging runtime behavior.

## `sources/gaming/proton/vrclient_x64/winIVRMailbox.c`

- **Purpose:** Bridge for `IVRMailbox_001` with 4 undocumented methods (`undoc1`…`undoc4`) likely covering mailbox open/close/send/receive-style operations.
- **Important symbols/config:** Undocumented method naming, raw string/handle/buffer params, standard vtable + `FnTable` constructors.
- **Dependencies:** Same generated-wrapper dependencies (`vrclient_private.h`, `flatapi.h`, thunk/memory helpers).
- **Integration role:** Provides mailbox IPC-like access path between app-facing VR code and runtime.
- **Risks:** Semantic ambiguity from undocumented methods; easy to misuse without external interface docs. Buffer sizing for `undoc4` is caller/runtime-managed.
- **Study notes:** Correlate call sites and param shapes across runtime logs to infer each method’s contract.

## `sources/gaming/proton/vrclient_x64/winIVRNotifications.c`

- **Purpose:** Bridges `IVRNotifications` versions `001` and `002`; API shifted from `GetErrorString/Create/Dismiss` (`001`) to streamlined `Create/Remove` (`002`) with typed enums/bitmap struct updates.
- **Important symbols/config:** Two versioned vtables; changed create signature (`str*` fields in `001` vs numeric `type/style` in `002`).
- **Dependencies:** Shared vrclient wrapper framework and notification struct types from `flatapi`.
- **Integration role:** Lets apps post/remove VR overlay notifications through runtime-neutral ABI glue.
- **Risks:** Version-specific signature differences are easy integration traps; wrong interface selection can scramble arguments.
- **Study notes:** When notification behavior fails, verify negotiated interface version before inspecting payload content.

## `sources/gaming/proton/vrclient_x64/winIVROverlayView.c`

- **Purpose:** Bridge for `IVROverlayView_003` to acquire/release overlay view resources, post overlay events, and check viewing permission.
- **Important symbols/config:** 4 methods; mixed return (`uint32_t`, `int8_t`, `void`), one event-struct pointer path (`w_VREvent_t_223`).
- **Dependencies:** Standard vrclient dispatch and thunk/vtable generation infrastructure.
- **Integration role:** Connects overlay rendering/event flow from Windows app layer into Proton’s VR runtime boundary.
- **Risks:** Resource lifecycle mismatches (`Acquire`/`Release`) and struct version mismatches for overlay/event types can cause leaks or runtime failures.
- **Study notes:** Pair this with overlay-handle ownership tracing; permission gating (`IsViewingPermitted`) can explain seemingly “missing” overlay output.

