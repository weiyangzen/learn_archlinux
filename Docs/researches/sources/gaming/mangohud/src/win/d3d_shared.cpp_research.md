# Research: sources/gaming/mangohud/src/win/d3d_shared.cpp

Source group: `group-017908-c165dc91eb95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/mangohud/src/win/d3d11_hook.cpp`
- **Purpose:** Installs D3D11 Present hook and routes per-frame work into shared overlay update path.
- **Key symbols/config:** `hkPresent11`, `oPresent`, `impl::d3d11::init()`, `kiero::bind(8, ...)`, `dx_version = D3D11`.
- **Dependencies:** `kiero` hook table/bind API, `d3d_shared` (`d3d_run`, `init_d3d_shared`), DXGI swapchain types.
- **Integration role:** Entry point for D3D11 frame interception; sets backend type then triggers shared HUD update.
- **Risks:** Return-address guard (`_ReturnAddress`/`__builtin_return_address`) is heuristic and compiler/optimization-sensitive; `assert` on bind can hard-abort process in failure paths.
- **Study notes:** Hook index `8` implies dependency on stable swapchain vtable layout from `kiero` init path.

### `sources/gaming/mangohud/src/win/d3d11_hook.h`
- **Purpose:** Public declarations for D3D11 hook init and Present detour.
- **Key symbols/config:** `impl::d3d11::init()`, `hkPresent11(...)`.
- **Dependencies:** `<d3d11.h>`.
- **Integration role:** Included by loader/startup to trigger D3D11 hook setup.
- **Risks:** Minimal; mostly interface surface.
- **Study notes:** Guard macro naming is implementation-specific (`__D3D11_IMPL_H__`).

### `sources/gaming/mangohud/src/win/d3d12_hook.cpp`
- **Purpose:** Installs D3D12 Present hook and runs shared overlay update on each present.
- **Key symbols/config:** `hkPresent12`, `oPresentD3D12`, `impl::d3d12::init()`, `kiero::bind(140, ...)`, `dx_version = D3D12`.
- **Dependencies:** `kiero`, `d3d_shared`, DXGI 1.4/1.5 interfaces.
- **Integration role:** D3D12-specific frame interception path parallel to D3D11 hook.
- **Risks:** Assumes method index `140` maps to swapchain Present in current `kiero` table; assert on bind failure aborts.
- **Study notes:** Hook function uses `__fastcall`; ABI mismatch would be catastrophic if wrong method is bound.

### `sources/gaming/mangohud/src/win/d3d12_hook.h`
- **Purpose:** D3D12 hook declarations and headers.
- **Key symbols/config:** `impl::d3d12::init()`, `hkPresent12(...)`.
- **Dependencies:** DXGI headers, compiler-specific D3D12 include path (`/usr/i686-w64-mingw32/include/d3d12.h` for non-MSVC).
- **Integration role:** Header contract for D3D12 detour module.
- **Risks:** Hardcoded non-MSVC include path is environment-fragile.
- **Study notes:** Cross-toolchain portability depends on that include path existing.

### `sources/gaming/mangohud/src/win/d3d_shared.cpp`
- **Purpose:** Shared state/init and per-frame work for D3D backends.
- **Key symbols/config:** Globals `cfg_inited`, `params`, `sw_stats`, `vendorID`, `dx_version`; functions `init_d3d_shared()`, `d3d_run()`.
- **Dependencies:** `overlay.h` APIs (`parse_overlay_config`, `check_keybinds`, `update_hud_info`) and `Logger`.
- **Integration role:** Central bridge between graphics hooks and MangoHud overlay logic.
- **Risks:** Global mutable state with no synchronization; repeated frame calls from hooks assume single-thread-safe overlay code.
- **Study notes:** Config is parsed once via env `MANGOHUD_CONFIG`; vendor ID queried during init.

### `sources/gaming/mangohud/src/win/d3d_shared.h`
- **Purpose:** Exposes shared D3D hook state and helper functions.
- **Key symbols/config:** `extern` globals and `init_d3d_shared`, `d3d_run`, `get_device_id_dxgi`.
- **Dependencies:** `overlay.h`, `kiero.h`.
- **Integration role:** Common contract consumed by D3D11/D3D12 hook modules.
- **Risks:** Broad global exposure increases coupling.
- **Study notes:** `dx_version` is global backend selector set by hook callbacks.

### `sources/gaming/mangohud/src/win/dxgi.cpp`
- **Purpose:** Queries loaded `dxgi.dll` for adapter vendor ID.
- **Key symbols/config:** `get_device_id_dxgi()`, runtime `GetProcAddress("CreateDXGIFactory")`, vendor checks for NVIDIA/AMD/Intel (`0x10de/0x1002/0x8086`).
- **Dependencies:** Windows loader APIs, DXGI COM interfaces.
- **Integration role:** Supplies `vendorID` used by shared overlay update logic.
- **Risks:** COM objects are not released in all paths (leak); only first recognized vendor IDs returned; no fallback for newer/other vendors.
- **Study notes:** Requires `dxgi.dll` already loaded in process.

### `sources/gaming/mangohud/src/win/dxgi.h`
- **Purpose:** Declaration for DXGI vendor probe.
- **Key symbols/config:** `uint32_t get_device_id_dxgi();`
- **Dependencies:** Implicit integer type availability from including context.
- **Integration role:** Lightweight interface used by shared init.
- **Risks:** Header lacks explicit `<cstdint>` include; relies on transitive includes.
- **Study notes:** Narrow API surface.

### `sources/gaming/mangohud/src/win/kiero.cpp`
- **Purpose:** Core rendering API hook bootstrap/library (vtable discovery + bind/unbind via MinHook).
- **Key symbols/config:** `kiero::init`, `shutdown`, `bind`, `unbind`, `g_renderType`, `g_methodsTable`.
- **Dependencies:** Windows APIs, DirectX/OpenGL/Vulkan loaders, optional MinHook (`KIERO_USE_MINHOOK`).
- **Integration role:** Foundation layer all hook modules depend on for method-table-based detours.
- **Risks:** 
  - Re-init is rejected (`AlreadyInitializedError`), so only first successful render type populates method table.
  - Resource-release coverage is uneven in early returns.
  - Table indices/signatures are brittle across API/runtime variations.
- **Study notes:** D3D11 builds 205-entry table; D3D12 builds 150-entry composite table; bind is index-based and assumes correct prior `init(renderType)`.

### `sources/gaming/mangohud/src/win/kiero.h`
- **Purpose:** Public config and API for kiero hook system.
- **Key symbols/config:** feature toggles (`KIERO_INCLUDE_*`), `KIERO_USE_MINHOOK=1`, `RenderType`, `Status`, `uint150_t` architecture typedef.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Compile-time switchboard controlling which APIs are supported and exposed.
- **Risks:** Misconfigured `KIERO_INCLUDE_*` can compile paths not actually supported at runtime.
- **Study notes:** In this tree, D3D11/D3D12/Vulkan enabled; D3D9/10/OpenGL disabled.

### `sources/gaming/mangohud/src/win/main.cpp`
- **Purpose:** DLL entry/startup thread; detects loaded graphics modules and initializes hooks.
- **Key symbols/config:** `ConsoleSetup`, `renderTypes`, `MainThread`, `DllMain`, `render_types` vector.
- **Dependencies:** Windows DLL/thread/console APIs, kiero, D3D11/D3D12 hook modules.
- **Integration role:** Operational orchestrator for attaching MangoHud in target process.
- **Risks:** 
  - Calls `kiero::init` for each detected module but ignores status.
  - Always calls both `impl::d3d11::init()` and `impl::d3d12::init()` if any render module found, regardless of successful `kiero` render type selection.
  - `DllMain` spawns thread directly; common injection pattern but still sensitive in hostile process states.
- **Study notes:** Most critical integration correctness issue is init/bind ordering and render-type mismatch handling.

### `sources/gaming/mangohud/src/win/win_shared.h`
- **Purpose:** Shared declarations for Windows entry functions.
- **Key symbols/config:** prototypes for `ConsoleSetup`, `renderTypes`, `MainThread`, `DllMain`.
- **Dependencies:** `windows.h`.
- **Integration role:** Simple interface header for main Windows module functions.
- **Risks:** Low; declaration-only.
- **Study notes:** Mirrors implementation in `main.cpp` without extra abstraction.

