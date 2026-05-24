# Research: sources/graphics/mesa/src/gallium/winsys/sw/null/null_sw_winsys.c

Source group: `group-021371-1c25e3a2e497`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/sw/null/meson.build`
- **Purpose:** Defines a Gallium software winsys static library target named `ws_null`.
- **Important configuration:**
  - Builds `null_sw_winsys.c` + `null_sw_winsys.h`.
  - `gnu_symbol_visibility : 'hidden'` limits exported symbols.
  - `build_by_default : false` indicates this backend is optional/not built unless selected.
- **Dependencies:** Uses include dirs `inc_gallium`, `inc_src`, `inc_gallium_aux`, `inc_include`; links against `idep_mesautil`.
- **Integration role:** Packaging/build-system entry that makes the null software winsys available to higher-level Gallium components when explicitly enabled.
- **Risks:** Because it is not built by default, regressions can go unnoticed unless explicitly covered in CI/configs.
- **Study notes:** Track where `libws_null` is conditionally referenced in parent `meson.build` files to understand activation path.

### `sources/graphics/mesa/src/gallium/winsys/sw/null/null_sw_winsys.c`
- **Purpose:** Implements a “null” software winsys backend with no display/present path; mostly a stub/fail-fast implementation.
- **Important symbols:**
  - Constructor: `null_sw_create()`.
  - Destructor: `null_sw_destroy()`.
  - Function-table hooks assigned on `struct sw_winsys`: format support, create/map/unmap/display/get_handle/from_handle/destroy operations.
  - Most operations either return failure (`NULL`/`false`) or `assert(0)`.
- **Behavior highlights:**
  - `null_sw_is_displaytarget_format_supported()` always returns `false`.
  - `displaytarget_create*()` print a stderr message then return `NULL`.
  - `map/unmap/destroy/get_handle/display` assert unconditionally.
- **Dependencies:** `frontend/sw_winsys.h` (winsys interface), Mesa util headers (`u_memory.h`, `u_formats.h`), libc `stdio.h`.
- **Integration role:** Provides a minimal backend satisfying the sw winsys interface shape, likely for null/headless/error-path scenarios rather than real rendering/presentation.
- **Risks:**
  - Any caller invoking unsupported hooks in non-assert-disabled contexts will crash (`assert(0)`).
  - In release builds with assertions disabled, behavior may degrade into silent invalid paths for some functions.
  - `null_sw_create()` uses `static struct sw_winsys *winsys;` but reallocates it each call, which is unusual and may confuse lifecycle/thread-safety expectations.
- **Study notes:** Compare with other `winsys/sw/*` implementations to map expected invariants (which hooks must be non-null and callable) and identify where null winsys is intended to be selected.

### `sources/graphics/mesa/src/gallium/winsys/sw/null/null_sw_winsys.h`
- **Purpose:** Public header for creating the null software winsys.
- **Important symbols:** `null_sw_create(void)` and forward declaration of `struct sw_winsys`.
- **Configuration/ABI details:** Include guard `NULL_SW_WINSYS_H_`; C++ compatibility via `extern "C"`.
- **Dependencies:** Minimal; intentionally avoids pulling full winsys definitions into the header.
- **Integration role:** Entry-point declaration used by code that instantiates this backend.
- **Risks:** Very small surface area; correctness depends entirely on caller understanding that returned winsys is intentionally non-functional for displaytarget operations.
- **Study notes:** Locate all callsites of `null_sw_create()` to understand whether it is used in tests, fallback paths, or platform-specific initialization.

