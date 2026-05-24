# Research: sources/gaming/dxvk/src/d3d9/d3d9_constant_buffer.cpp

Source group: `group-017804-585e91722a15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9.def`
- **Purpose:** Windows module-definition file for `D3D9.DLL`; pins exported entry points and ordinals for ABI compatibility.
- **Important symbols/config:** Exports core D3D9 constructors (`Direct3DCreate9`, `Direct3DCreate9Ex`), PERF APIs, shader validator, D3D9On12 constructors, DXVK annotation hooks, and private/noname compatibility exports.
- **Integration role:** This is the loader-facing contract for applications/wrappers expecting native D3D9 export ordinals.
- **Risks:** Ordinal drift or missing legacy/private exports can break app compatibility even if function names exist.
- **Study notes:** Compare against native `d3d9.dll` export expectations and Proton/Wine interop requirements.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9.sym`
- **Purpose:** ELF symbol-visibility map for non-Windows builds.
- **Important symbols/config:** Marks D3D9 public API and DXVK bridge/annotation functions as `global`; everything else `local`.
- **Integration role:** Keeps shared-object ABI surface minimal while preserving required public entry points.
- **Risks:** Mismatch with `.def`/expected exports causes platform-specific behavior differences.
- **Study notes:** Track `.def` and `.sym` together when adding/removing public APIs.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_adapter.cpp`
- **Purpose:** Implements adapter-level capability queries, format checks, mode enumeration, and adapter identity reporting.
- **Important symbols/config:** `GetAdapterIdentifier`, `CheckDeviceFormat`, `CheckDeviceMultiSampleType`, `GetDeviceCaps`, `CacheModes`, `FilterModesByFormat`, `CacheIdentifierInfo`.
- **Dependencies:** `D3D9InterfaceEx` options, Vulkan caps (`DxvkDeviceCapabilities`), WSI monitor/mode helpers, format tables (`D3D9VkFormatTable`), vendor/driver logic.
- **Integration role:** Central gatekeeper translating D3D9 capability/format/model semantics into Vulkan-supported behavior and DXVK compatibility hacks.
- **Risks:** Many vendor/game-specific hacks and intentional “caps lying”; behavior can regress with driver changes or new quirks. Mode filtering fallback logic can mask misconfiguration.
- **Study notes:** Read alongside `d3d9_format*`, `d3d9_options`, and device creation paths to understand why formats/caps are accepted or rejected.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_adapter.h`
- **Purpose:** Adapter class interface and state definition.
- **Important symbols/config:** Exposes capability checks, mode enumeration, LUID, format mapping lookup, and D3D8/D3D9Ex mode queries.
- **Dependencies:** `DxvkAdapter`, `DxvkInstance`, WSI monitor types, `D3D9VkFormatTable`.
- **Integration role:** Contract used by `D3D9InterfaceEx`/`D3D9DeviceEx` for adapter introspection and validation.
- **Risks:** Custom refcount (`incRef/decRef`) and cached mode state require careful lifetime/thread assumptions.
- **Study notes:** Inline mode-compatibility helpers (`IsCountCompatibleMode`, `IsEquivalentMode`) drive legacy mode list behavior.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_annotation.cpp`
- **Purpose:** Implements D3D9 PERF/user-annotation plumbing to Vulkan debug labels.
- **Important symbols/config:** `D3D9GlobalAnnotationList` singleton and `D3D9UserDefinedAnnotation` forwarding to `DxvkContext::{begin,end,insert}DebugLabel`.
- **Dependencies:** Device command submission (`EmitCs`), string conversion, debug annotation interface.
- **Integration role:** Lets global D3D9 PERF events fan out to per-device annotators for GPU debugging/profiling.
- **Risks:** `m_shouldAnnotate` is set true on register and never reset false on empty list; status semantics may remain “enabled” after unregistering all annotators.
- **Study notes:** Event depth is tracked globally, not per-annotator, to reduce desync risk across multiple listeners.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_annotation.h`
- **Purpose:** Declaration of global annotation manager and per-device annotation COM object.
- **Important symbols/config:** `D3D9GlobalAnnotationList::Instance()`, registration APIs, PERF-style methods, `D3D9UserDefinedAnnotation`.
- **Dependencies:** `d3d9_device.h`, DXVK annotation interface, mutex/thread utilities.
- **Integration role:** Header-level contract for export-layer PERF functions and device-level annotation objects.
- **Risks:** Raw pointer storage in global vector means caller lifetime discipline is critical.
- **Study notes:** Thread safety is via mutex around list iteration/mutation.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_bridge.cpp`
- **Purpose:** Implements D3D8↔D3D9 DXVK internal bridge methods.
- **Important symbols/config:** `DxvkD3D8Bridge::UpdateTextureFromBuffer`, `IsSupportedSurfaceFormat`, and interface bridge methods (`EnableD3D8CompatibilityMode`, `GetConfig`).
- **Dependencies:** `D3D9DeviceEx`, `D3D9Surface`, format conversion helpers.
- **Integration role:** Provides D3D8 layer controlled access to D3D9 internals without exposing full internals publicly.
- **Risks:** Validation covers null/negative rect/point but relies on deeper paths for bounds/resource compatibility guarantees.
- **Study notes:** After copy, destination readback/mip-dirty flags are updated to keep resource state coherent.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_bridge.h`
- **Purpose:** Public bridge interface definitions and concrete class declarations.
- **Important symbols/config:** COM interfaces `IDxvkD3D8Bridge`, `IDxvkD3D8InterfaceBridge` with stable GUIDs.
- **Dependencies:** Windows COM types, DXVK config type, forward declarations of D3D9 classes.
- **Integration role:** ABI boundary for D3D8 component to query/update D3D9-backed resources and compatibility mode.
- **Risks:** Interface GUID/API changes are ABI breaks for dependent components.
- **Study notes:** Comments explicitly separate this internal bridge from more generic Vulkan interop (`d3d9_interop.h`).

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_buffer.cpp`
- **Purpose:** Concrete vertex/index buffer COM object behavior atop common buffer implementation.
- **Important symbols/config:** `QueryInterface`, `GetType`, `GetDesc` for `D3D9VertexBuffer` and `D3D9IndexBuffer`.
- **Dependencies:** `D3D9Buffer` template/base, logging helpers, COM utilities.
- **Integration role:** D3D9 API-facing buffer objects used by device state and draw paths.
- **Risks:** Mostly thin wrappers; correctness depends on `D3D9CommonBuffer` and parent resource lifetime.
- **Study notes:** Interface exposure is strict; unknown `QI` requests are logged and rejected.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_buffer.h`
- **Purpose:** Template wrapper combining `D3D9Resource` behavior with `D3D9CommonBuffer`.
- **Important symbols/config:** `D3D9Buffer<Type...>`, typed aliases for vertex/index buffers, helper `GetCommonBuffer`.
- **Dependencies:** `d3d9_resource.h`, `d3d9_common_buffer.h`.
- **Integration role:** Reusable scaffolding minimizing duplicated lock/unlock/preload logic across buffer resource types.
- **Risks:** Template inheritance depth can obscure ownership/lifetime flow during debugging.
- **Study notes:** Lock/unlock dispatches straight to common buffer; resource pool rules live lower.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_caps.h`
- **Purpose:** Central compile-time capability constants for D3D9 emulation limits.
- **Important symbols/config:** Max streams/samplers/RTs, shader constant counts, texture dimension/mip/subresource limits.
- **Dependencies:** D3D9 include constants (e.g., `D3D_MAX_SIMULTANEOUS_RENDERTARGETS`).
- **Integration role:** Shared limits used by caps reporting, constant buffer layouts, and resource validation.
- **Risks:** If these diverge from runtime behavior or Vulkan constraints, app-visible caps inconsistencies appear.
- **Study notes:** Used heavily in `GetDeviceCaps`, shader constant structs, and subresource bitset sizing.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_common_buffer.cpp`
- **Purpose:** Core buffer allocation/mapping/upload implementation for vertex/index buffers.
- **Important symbols/config:** Constructor map-mode selection, `ValidateBufferProperties`, `DetermineMapMode`, `CreateBuffer`, `CreateStagingBuffer`, `PreLoad`.
- **Dependencies:** `D3D9DeviceEx` lock/flush APIs, Vulkan buffer creation flags, D3D9 options.
- **Integration role:** Implements D3D9 pool/usage semantics via either direct host-visible buffers or staging+device-local paths.
- **Risks:** Performance/correctness sensitive map-mode heuristics (`allowDirectBufferMapping`, write-only/cache/device-local choices); misuse can hurt upload behavior or SWVP reads.
- **Study notes:** `D3DPOOL_DEFAULT` resources increment/decrement losable tracking; managed/systemmem track dirty ranges for deferred upload.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_common_buffer.h`
- **Purpose:** Shared buffer descriptor/types and stateful buffer object API.
- **Important symbols/config:** `D3D9_BUFFER_DESC`, map-mode/type enums, `D3D9Range`, lock tracking, upload/readback flags, sequence-number tracking.
- **Dependencies:** DXVK buffer/resource types, D3D9 device child context.
- **Integration role:** Common backing object for all D3D9 buffer COM resources and device lock/flush logic.
- **Risks:** Multiple state flags (`dirtyRange`, lock count, readback/upload bits, seq numbers) must stay coherent across threaded device operations.
- **Study notes:** `NeedsUpload()` behavior depends on pool/map mode and optional forced draw-time uploads.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_common_texture.cpp`
- **Purpose:** Core texture/surface implementation including validation, memory model, image creation, views, uploads, and shared-handle metadata.
- **Important symbols/config:** `NormalizeTextureProperties`, `DetermineMapMode`, `CreatePrimaryImage`, `CreateView`, `GetMipSize`, `ExportImageInfo`, preload/upload helpers.
- **Dependencies:** `D3D9DeviceEx`, format mapping utilities, Vulkan image/buffer creation, shared-resource helpers (`util_shared_res`, D3DKMT escape).
- **Integration role:** Main bridge from D3D9 texture semantics (pool/usage/mips/MSAA/lockability/shared handles) to Vulkan images and host-backed staging data.
- **Risks:** Very high complexity and many compatibility branches (NULL format, autogen fallback, unsupported formats, shared interop metadata); easy regression surface for edge-case games.
- **Study notes:** Key conceptual split is map mode (`NONE/BACKED/SYSTEMMEM/UNMAPPABLE`) plus per-subresource dirty/upload/readback tracking.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_common_texture.h`
- **Purpose:** Texture descriptor, state, and API declarations for the common texture subsystem.
- **Important symbols/config:** `D3D9_COMMON_TEXTURE_DESC`, subresource arrays/bitsets, lock/upload/readback/mipgen state, dirty-box aggregation.
- **Dependencies:** format/caps/memory/interop headers, DXVK image/buffer types.
- **Integration role:** Shared texture state container used by texture/surface/volume/cube resource classes and device upload/transition logic.
- **Risks:** Dense mutable state (bitmasks, sequence arrays, offsets, dirty boxes) increases synchronization and lifecycle risk.
- **Study notes:** `TextureUsesImage()` is a key policy function: SYSTEMMEM/SCRATCH/NULL-format textures skip Vulkan image allocation.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_constant_buffer.cpp`
- **Purpose:** Dynamic constant-buffer allocator and binder for shader constants.
- **Important symbols/config:** `Alloc`, `AllocSlice`, `createBuffer`, alignment via device limits.
- **Dependencies:** `D3D9DeviceEx::EmitCs`, DXVK buffer allocation/storage invalidation, shader resource mapping utilities.
- **Integration role:** Backs D3D9 constant upload path with ring/slice allocations and backend binding updates.
- **Risks:** API contract says `AllocSlice` and incremental `Alloc` must not be mixed; misuse can break allocation assumptions.
- **Study notes:** On wraparound, it allocates new storage and emits `invalidateBuffer` to avoid GPU/CPU hazards.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_constant_buffer.h`
- **Purpose:** Declaration of the constant buffer helper used by D3D9 device constant upload logic.
- **Important symbols/config:** constructors for shader-stage/buffer-type binding and generic usage/stage/binding configuration.
- **Dependencies:** DXVK buffer types, D3D9 shader mapping types.
- **Integration role:** Lightweight object embedded in device state (`m_consts`, fixed-function/spec buffers, etc.).
- **Risks:** Holds raw device pointer and mutable allocation cursor; relies on device lifetime/threading discipline.
- **Study notes:** `GetAlignment()` is exposed to callers that must pad copies correctly.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_constant_layout.h`
- **Purpose:** Small utility struct defining packed constant-buffer layout sizes/offsets.
- **Important symbols/config:** `floatCount/intCount/boolCount/bitmaskCount` and computed `floatSize/intSize/bitmaskSize/totalSize`.
- **Dependencies:** `d3d9_caps.h`.
- **Integration role:** Shared layout math between constant state tracking and upload code.
- **Risks:** `bitmaskSize` special-cases `bitmaskCount == 1` (returns 0); callers must understand SWVP vs non-SWVP semantics.
- **Study notes:** Offsets place ints first, then floats, then bool bitmasks.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_constant_set.h`
- **Purpose:** Defines constant-set data structures for VS/PS hardware/software paths.
- **Important symbols/config:** `D3D9ShaderConstantsVSSoftware`, `VSHardware`, `PS`, `D3D9ConstantSets` dirty/change counters.
- **Dependencies:** caps, constant buffer/layout, shader-constant metadata types.
- **Integration role:** Device state storage for pending constant updates and corresponding GPU buffers.
- **Risks:** Struct packing assumption is explicitly called out; ABI/layout changes can silently break memcpy-based paths.
- **Study notes:** Software VS path uses much larger register capacity constants than hardware layout.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_cursor.cpp`
- **Purpose:** Implements hardware/software cursor behavior, with Win32 and non-Win32 branches.
- **Important symbols/config:** `SetHardwareCursor`, `SetSoftwareCursor`, `UpdateCursor`, `ShowCursor`, reset helpers.
- **Dependencies:** Win32 cursor APIs (`CreateIconIndirect`, `SetCursorPos`, etc.), internal software cursor state.
- **Integration role:** Supports D3D9 device cursor APIs and transitions between OS cursor and software-rendered cursor.
- **Risks:** Platform divergence: non-Windows is stubbed with warnings; behavior may differ from native expectations.
- **Study notes:** Software cursor state is preserved even when hardware cursor active to smooth transitions.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_cursor.h`
- **Purpose:** Cursor state types/constants and `D3D9Cursor` class declaration.
- **Important symbols/config:** `D3D9_SOFTWARE_CURSOR`, hardware cursor geometry/format constants, bitmap/mask typedefs.
- **Dependencies:** D3D9 includes and Win32 cursor handle on `_WIN32`.
- **Integration role:** Shared cursor abstraction used by `D3D9DeviceEx`.
- **Risks:** Hardware cursor assumes 32x32 ARGB data contract; mismatches in caller-provided surface conversion can cause visual issues.
- **Study notes:** Destructor destroys Win32 cursor handle to avoid leaks.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_device.h`
- **Purpose:** Primary D3D9 device class declaration; central orchestrator for API entry points, state, uploads, draws, CS threading, and interop.
- **Important symbols/config:** Huge COM API surface (`IDirect3DDevice9Ex`), state trackers (`m_state`, dirty flags, slot bitmasks), resource lock/flush paths, shader/constant upload paths, hazard handling, SWVP/fixed-function support, D3D9On12 and D3D8 bridge members.
- **Dependencies:** Nearly all D3D9 subsystem headers plus DXVK device/CS/staging/shader infrastructure.
- **Integration role:** Core integration hub connecting adapter caps, resources (buffers/textures), pipelines/shaders, synchronization, presentation/swapchains, and compatibility shims.
- **Risks:** Extremely high coupling and large mutable state surface; synchronization/order bugs or state-bitmask drift can cause subtle rendering regressions.
- **Study notes:** Useful study approach is by subsystem: resource lifetime/locking, draw binding path, constants/shaders, hazard/barrier logic, then present/reset/device-lost flow.

## FILE: `sources/gaming/dxvk/src/d3d9/d3d9_device_child.h`
- **Purpose:** Generic base for D3D9 device-owned child COM objects with parent-device lifetime coupling.
- **Important symbols/config:** Overridden `AddRef/Release` that also refs/releases parent device on transition to/from zero child refs.
- **Dependencies:** `D3D9DeviceEx`, COM clamp base, D3D9 `GetDevice`.
- **Integration role:** Ensures child resources keep device alive and expose `GetDevice` semantics.
- **Risks:** Reference-count correctness is critical; underflow prevention exists, but misuse can still leak or prematurely free objects if external invariants break.
- **Study notes:** `GetDevice()` returns `IDirect3DDevice9Ex*` reinterpret cast of parent; consistent with device class inheritance.

