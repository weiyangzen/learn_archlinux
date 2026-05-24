# Research: sources/gaming/proton/vrclient_x64/unix_vrrendermodels_manual.cpp

Source group: `group-018221-4fc50d8aac7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/vrclient_x64/unix_vrcompositor_manual.cpp`
- **Purpose:** Manual Unix-side marshaling for `IVRCompositor` calls across many OpenVR interface versions, especially texture submit paths and Vulkan handle translation.
- **Important symbols/config:**
  - `unwrap_texture_vkdata*`, `unwrap_submit_texture_data()`, `unwrap_texture()` convert Wine/client texture structs (`w_*`, `w32_*`) into host/runtime structs (`u_*`).
  - `disable_depth_data()` hard-disables depth metadata for `SteamGameId == "275850"` (No Man’s Sky compatibility hack).
  - `IVRCompositor_GetVulkanDeviceExtensionsRequired()` forces return of `VK_WINE_openvr_device_extensions` and stores real extension strings in env vars (`VK_WINE_OPENVR_DEVICE_EXTS*`).
  - `VRCLIENT_UNIX_IMPL(...)` registers per-version thunk implementations (`008` through `029`).
- **Dependencies:** `unix_private.h` type universe, Vulkan handle mapping helpers (`vulkan_*_from_handle`), `load_vulkan()`, global `p_vkGetPhysicalDeviceProperties`.
- **Integration role:** Core bridge for compositor submit API surface; handles 64-bit and wow64 (32-bit struct) variants; enables Vulkan interop coherence between Wine and native OpenVR runtime.
- **Risks:**
  - Heavy reinterpret-cast usage depends on exact ABI/layout compatibility.
  - Depth/motion validation is inconsistent across submit flag cases (some paths validate, others directly unwrap).
  - Game-specific `SteamGameId` workaround can mask real depth issues.
  - Env-var side channel for extension lists is global/process-wide and potentially brittle in multi-device scenarios.
- **Study notes:** Trace submit-flag combinations (`Submit_TextureWithPose/Depth/Motion/ArrayData`) and confirm which OpenVR versions call pointer-vs-expanded parameter forms.

### `sources/gaming/proton/vrclient_x64/unix_vroverlay_manual.cpp`
- **Purpose:** Manual marshaling for `IVROverlay::SetOverlayTexture` across overlay API versions.
- **Important symbols/config:**
  - `unwrap_texture_data()` converts Vulkan texture payload from guest handles to host Vulkan objects.
  - Version-specific overloads for older (`001`/`002`-style), mid (`006`), and newer pointer-based signatures.
  - Several paths print `FIXME("unimplemented!")` but still forward calls.
- **Dependencies:** Vulkan handle converters from `unix_private.h`; wow64 `w32_*` texture structs.
- **Integration role:** Ensures overlay textures can be submitted even when underlying resource is Vulkan-backed and originated in Wine/DXVK contexts.
- **Risks:**
  - “unimplemented” warning noise may hide real incompatibilities.
  - Assumes `w_texture->handle` points to a valid Vulkan texture metadata block for Vulkan type.
- **Study notes:** Compare behavior between `IVROverlay_006` expanded args and later pointer-based variants to ensure equivalent semantic handling.

### `sources/gaming/proton/vrclient_x64/unix_vrrendermodels_manual.cpp`
- **Purpose:** Manual conversion layer for render model and texture map load/free APIs.
- **Important symbols/config:**
  - `render_model::from_w()` / `render_model_texture_map::from_w()` container mapping.
  - Template wrappers for sync/async `LoadRenderModel*` and `LoadTexture*`, plus corresponding `Free*`.
  - Copies returned native (`u_*`) structs back into Windows-side (`w_*`) storage when load succeeds.
- **Dependencies:** `unix_private.h`, helper container structs defined in `unixlib.h`.
- **Integration role:** Manages ownership/address translation for model/texture payloads crossing ABI boundaries.
- **Risks:**
  - Free paths dereference converted containers; invalid/mismatched pointers would be dangerous.
  - Correctness depends on generated struct compatibility and conversion operators elsewhere.
- **Study notes:** Follow allocation/lifetime chain into conversion operators in `unixlib.cpp` for texture/map deep-copy behavior.

### `sources/gaming/proton/vrclient_x64/unix_vrsystem_manual.cpp`
- **Purpose:** Wraps `IVRSystem::GetOutputDevice` to map Vulkan device identifiers between host and client views.
- **Important symbols/config:**
  - `unwrap_instance()` maps client Vulkan instance handle to host instance.
  - `get_client_physical_device()` reverse-maps host physical device back to client handle.
  - `wrap_device()` only transforms when `textureType == TextureType_Vulkan`.
- **Dependencies:** Vulkan instance/physical-device tracking (`vulkan_instance_from_handle` and stored device lists).
- **Integration role:** Keeps Vulkan output-device identity stable for Windows caller expectations.
- **Risks:**
  - Logs and returns `NULL` for unknown physical devices; caller-side handling must tolerate this.
- **Study notes:** Verify physical-device list population timing relative to first `GetOutputDevice()` calls.

### `sources/gaming/proton/vrclient_x64/unixlib.cpp`
- **Purpose:** Unix-side runtime glue: dynamic loading (`vrclient.so`, Vulkan), registry initialization workflow, Unix-call entrypoints, wow64 conversion helpers.
- **Important symbols/config:**
  - `load_vulkan()` loads `libvulkan.so(.1)` and core Vulkan proc pointers.
  - `vrclient_init_registry()` probes OpenVR + Vulkan extensions and writes `HKCU\Software\Wine\VR` values.
  - `map_device_extensions()` rewrites Linux fd-based external handle extensions to Win32 extension names.
  - `vrclient_init()/vrclient_unload()` manage `vrclient.so` and factory symbols.
  - `vrclient_get_unix_buffer()` uses `buffer_cache` keyed by `u_buffer`.
  - Numerous 32/64 conversion operators and low-memory allocators (`alloc_low_mem`) for ABI-safe pointer returns.
- **Dependencies:** Wine NT APIs (`NtSetValueKey`, `NtAllocateVirtualMemory`), pthread mutex, dlopen/dlsym, OpenVR unix interfaces, Vulkan.
- **Integration role:** Backend service layer invoked through `WINE_UNIX_CALL`; foundational for interface creation and capability discovery.
- **Risks:**
  - Global mutable state (`vrclient`, `vulkan`, caches) without full lifecycle isolation.
  - Manual memory handling in conversion paths can leak or duplicate large assets.
  - Registry probing and VR runtime init are failure-prone; many early exits.
- **Study notes:** Map this file with `vrclient_main.c` to understand registry “state machine” (`-1/0/1`) and async initialization contract.

### `sources/gaming/proton/vrclient_x64/unixlib.h`
- **Purpose:** Shared ABI contract for Unix-call parameter structs, wrapper helper macros, and mixed `w_*/u_*` container types.
- **Important symbols/config:**
  - `render_model` / `render_model_texture_map` unions bridge Windows/native struct representations with C++ helper accessors.
  - Param structs for `vrclient_init`, factories, registry init, and buffer translation include wow64 forms.
  - `VRCLIENT_CALL` macro wraps `WINE_UNIX_CALL` + assert-on-failure behavior.
- **Dependencies:** `wine/unixlib.h`, `vrclient_structs.h`, generated `unixlib_generated.h`.
- **Integration role:** Formal interface between PE-side `vrclient_main.c` and Unix-side `unixlib.cpp`.
- **Risks:**
  - ABI packing (`pshpack1`) and union layout are sensitive; changes must stay synchronized with generated code.
- **Study notes:** Treat this as authoritative call ABI; cross-check every `*_params` use site in both worlds.

### `sources/gaming/proton/vrclient_x64/vkd3d-proton-interop.h`
- **Purpose:** Local copy of COM interface definitions for D3D12↔Vulkan interop used by vkd3d-proton/DXVK bridge logic.
- **Important symbols/config:**
  - `ID3D12DXVKInteropDevice` and `ID3D12DXVKInteropDevice2` GUIDs and vtables.
  - Methods for Vulkan handles, queue info, resource info, and queue locking.
- **Dependencies:** `d3d12.h`, `vulkan/vulkan.h`.
- **Integration role:** Enables `vrclient_main.c` texture translation for D3D12 submissions by querying underlying Vulkan objects.
- **Risks:**
  - Header is “partially copied”; drift from upstream IDL can cause ABI mismatch.
- **Study notes:** Verify method order/signatures against current vkd3d-proton IDL when updating toolchains.

### `sources/gaming/proton/vrclient_x64/vrclient.spec`
- **Purpose:** Export definition file for PE DLL entrypoints.
- **Important symbols/config:**
  - Public exports: `HmdSystemFactory`, `VRClientCoreFactory`.
  - Private export: `vrclient_init_registry`.
- **Dependencies:** Wine build/export tooling.
- **Integration role:** Minimal externally visible API surface for this shim DLL.
- **Risks:** Export signature drift breaks Steam/OpenVR loader compatibility.
- **Study notes:** Keep aligned with `vrclient_main.c` function declarations.

### `sources/gaming/proton/vrclient_x64/vrclient_generated.c`
- **Purpose:** Auto-generated interface version registry for constructor/destructor lookup and RTTI init fan-out.
- **Important symbols/config:**
  - Large `constructors[]` and `destructors[]` tables mapping interface version strings to generated create/destroy thunks.
  - `find_iface_constructor()`, `find_iface_destructor()`, `init_rtti()`.
- **Dependencies:** Generated per-interface wrapper functions from other build outputs.
- **Integration role:** Central dispatcher used by `create_win_interface()` and cleanup tracking.
- **Risks:**
  - Generated table omissions or mismatches surface as runtime “Don’t recognize interface name” failures.
- **Study notes:** Do not hand-edit; regeneration pipeline is the source of truth.

### `sources/gaming/proton/vrclient_x64/vrclient_generated.h`
- **Purpose:** Auto-generated declarations for all create/destroy wrapper functions by interface/version.
- **Important symbols/config:** Exhaustive extern prototypes for `create_win*` and `destroy_win*`.
- **Dependencies:** Generated implementation units and inclusion from `vrclient_private.h`.
- **Integration role:** Compile-time binding for dynamic interface factory routing.
- **Risks:** Declaration/definition skew if generation artifacts get out of sync.
- **Study notes:** Treat as generated ABI index; compare with `vrclient_generated.c` during regeneration issues.

### `sources/gaming/proton/vrclient_x64/vrclient_main.c`
- **Purpose:** PE-side main implementation: DLL lifecycle, registry bootstrap, interface factories, cleanup, texture interop helpers.
- **Important symbols/config:**
  - `DllMain()` initializes unix-call bridge and RTTI; unload path cleans client core + Unix backend.
  - `load_vrclient()` resolves runtime path (`PROTON_VR_RUNTIME` env/registry), loads Unix side.
  - `vrclient_init_registry()` asynchronously populates VR registry data (`state` transitions).
  - `HmdSystemFactory` / `VRClientCoreFactory` call Unix factories then wrap with `create_win_interface()`.
  - `ivrclientcore_get_generic_interface()` tracks created objects + destructors in `client_core_data`.
  - Texture translation helpers: `vrclient_translate_texture_dxvk()` and `_d3d12()`.
- **Dependencies:** Win32 registry/thread APIs, Unix-call ABI (`VRCLIENT_CALL`), generated interface mapping, DXVK and vkd3d interop headers.
- **Integration role:** Primary Windows-facing shim behavior and lifecycle orchestrator for the whole module.
- **Risks:**
  - Global state (`vrclient_loaded`, `g_instance_extensions`, `compositor_data`) plus async registry thread can race.
  - Manual format/resource constraints in D3D12 translation only handle limited DXGI formats/dimensions.
  - Registry wait loops may block/noise on runtime failures.
- **Study notes:** Follow control flow from `vrclient_init_registry()` to consumer-side `get_vulkan_extensions_from_registry()` for startup dependency sequencing.

### `sources/gaming/proton/vrclient_x64/vrclient_private.h`
- **Purpose:** Internal shared declarations for core runtime state and helper entrypoints.
- **Important symbols/config:**
  - `struct compositor_data` tracks interop devices, Vulkan objects/procs, command buffers/fences, and action-state fixup data.
  - `struct client_core_data` stores created interface list under critical section.
  - Forward declarations for texture translation helpers and generated factory APIs.
- **Dependencies:** Vulkan headers, `unixlib.h`, debug/cxx glue, generated header.
- **Integration role:** Central private contract between generated wrappers and hand-written logic.
- **Risks:**
  - High coupling via global `compositor_data`; correctness depends on disciplined cleanup/reset.
- **Study notes:** This is the best entry point to understand mutable shared state ownership.

### `sources/gaming/proton/vrclient_x64/vrclient_structs.h`
- **Purpose:** Cross-ABI foundational type definitions, pointer-width adapters, enums/constants, and inclusion point for generated OpenVR struct declarations.
- **Important symbols/config:**
  - `ptr32<T>`, `U32_PTR/W32_PTR` macros for wow64-safe pointer marshaling.
  - `u_iface`, `u_buffer` transport structs with C++ conversion operators.
  - Key enums/constants: `EVRSubmitFlags`, `ETextureType`, VR init/application error codes.
  - Includes `vrclient_structs_generated.h` for bulk interface/struct content.
- **Dependencies:** Win32 base headers and generated struct file.
- **Integration role:** ABI bedrock for all manual and generated thunk code.
- **Risks:**
  - Any macro or packing change here can silently break many call signatures.
- **Study notes:** Keep this synchronized with generated structs and architecture-specific assumptions (`x86_64/aarch64` vs `i386`).

