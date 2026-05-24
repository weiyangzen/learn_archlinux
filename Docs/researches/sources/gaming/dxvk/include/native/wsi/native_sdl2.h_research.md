# Research: sources/gaming/dxvk/include/native/wsi/native_sdl2.h

Source group: `group-017792-4f44cf39fe33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/include/native/wsi/native_glfw.h`

**Purpose**
- Defines Win32-specific bridge helpers between DXVK WSI internals and GLFW-native window/monitor representations.
- Treats `GLFWwindow*` as a transport type for an `HWND` in this integration path.

**Important symbols / configuration**
- `dxvk::wsi::fromHwnd(HWND) -> GLFWwindow*`
- `dxvk::wsi::toHwnd(GLFWwindow*) -> HWND`
- `dxvk::wsi::fromHmonitor(HMONITOR) -> int32_t`
- `dxvk::wsi::toHmonitor(int32_t) -> HMONITOR`
- Monitor mapping uses `±1` offset so `NULL` monitor maps to `-1` and vice versa.

**Dependencies**
- `<windows.h>` for `HWND`, `HMONITOR`.
- `<GLFW/glfw3.h>` for `GLFWwindow`.
- Relies on pointer/integer reinterpret casts (`intptr_t`, `int32_t`).

**Integration role**
- Provides a uniform conversion surface selected by `native_wsi.h` when `DXVK_WSI_GLFW` is enabled.
- Lets higher WSI code work with backend-neutral “window/display ids” while still calling Win32 APIs.

**Risks**
- `reinterpret_cast` between unrelated handle types is ABI-fragile and assumes agreed opaque-handle semantics.
- `HMONITOR -> int32_t` can truncate on 64-bit if handle value exceeds 32-bit range.
- Offset convention is implicit; misuse elsewhere can break sentinel handling.

**Study notes**
- Verify where the `int32_t` display ID is consumed and whether 32-bit narrowing is safe across supported targets.
- Check that no real monitor ID can collide with sentinel `-1` in downstream logic.

---

## `sources/gaming/dxvk/include/native/wsi/native_sdl2.h`

**Purpose**
- Same Win32 bridge pattern as GLFW, but for SDL2 window type.

**Important symbols / configuration**
- `fromHwnd(HWND) -> SDL_Window*`
- `toHwnd(SDL_Window*) -> HWND`
- `fromHmonitor(HMONITOR) -> int32_t` (`-1` sentinel for null)
- `toHmonitor(int32_t) -> HMONITOR` (inverse mapping)

**Dependencies**
- `<windows.h>`
- `<SDL.h>` (SDL2)
- Integer/pointer reinterpret casts via `intptr_t`.

**Integration role**
- Backend adapter chosen when `DXVK_WSI_SDL2` is defined.
- Keeps WSI-side APIs uniform across native backends.

**Risks**
- Same aliasing/ABI assumptions as GLFW variant.
- Same potential 64-bit handle truncation to `int32_t`.
- Requires strict consistency of sentinel contract across call sites.

**Study notes**
- Compare call sites with SDL3 path; SDL2 uses signed `int32_t` display IDs while SDL3 uses `SDL_DisplayID`, which may avoid some conversion hazards.

---

## `sources/gaming/dxvk/include/native/wsi/native_sdl3.h`

**Purpose**
- Win32 bridge for SDL3, updated to SDL3’s display identifier type model.

**Important symbols / configuration**
- `fromHwnd(HWND) -> SDL_Window*`
- `toHwnd(SDL_Window*) -> HWND`
- `fromHmonitor(HMONITOR) -> SDL_DisplayID`
- `toHmonitor(SDL_DisplayID) -> HMONITOR`
- Unlike SDL2/GLFW versions, no `-1/+1` sentinel offset logic is applied in code; direct bit reinterpretation is used.

**Dependencies**
- `<windows.h>`
- `<SDL3/SDL.h>` for `SDL_Window`, `SDL_DisplayID`.
- Uses `uintptr_t` for round-tripping monitor handles.

**Integration role**
- Selected when `DXVK_WSI_SDL3` is enabled.
- Aligns DXVK bridge behavior with SDL3-native display ID typing.

**Risks**
- Comments still mention offset semantics, but implementation is direct cast; comment/code drift may confuse maintainers.
- Assumes `SDL_DisplayID` can losslessly carry pointer-sized values through `uintptr_t`.
- Same general risk of opaque-handle reinterpretation across ABI boundaries.

**Study notes**
- Confirm SDL3’s documented guarantees for `SDL_DisplayID` width/semantics on Windows.
- Audit downstream logic for assumptions about `-1` sentinel inherited from SDL2-era code.

---

## `sources/gaming/dxvk/include/native/wsi/native_wsi.h`

**Purpose**
- Compile-time selector for the active native WSI adapter header.

**Important symbols / configuration**
- Dispatch macros:
  - `DXVK_WSI_WIN32` -> hard error (`"You shouldnt be using this code path."`)
  - `DXVK_WSI_SDL3` -> include `wsi/native_sdl3.h`
  - `DXVK_WSI_SDL2` -> include `wsi/native_sdl2.h`
  - `DXVK_WSI_GLFW` -> include `wsi/native_glfw.h`
  - otherwise -> `#error Unknown wsi!`

**Dependencies**
- Preprocessor configuration from build system/toolchain.
- Relative includes under `wsi/`.

**Integration role**
- Centralizes backend choice and enforces exactly one expected non-Win32 code path at compile time.
- Prevents accidental inclusion in unsupported configuration states.

**Risks**
- Macro precedence matters: if multiple backend macros are set, first matching branch wins silently.
- Error message typo (`You shouldnt`) is minor but indicates low polish in diagnostic text.
- No explicit guard against mutually-defined backend flags.

**Study notes**
- Check build scripts/CMake for guarantees that only one of `DXVK_WSI_SDL3/SDL2/GLFW` is defined.
- If maintainability is a priority, consider explicit mutual-exclusion preprocessor checks.

