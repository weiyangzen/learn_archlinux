# Research: sources/gaming/wine/libs/fluidsynth/fluid_rvoice_dsp_tables.inc.h

Source group: `group-020045-1b453217e81a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/fluidsynth/fluid_rvoice_dsp_tables.inc.h`
- **Purpose:** Auto-generated DSP lookup tables used by FluidSynth voice/resampler code in Wine’s fluidsynth shim. It precomputes interpolation coefficients to avoid runtime kernel math.
- **Important symbols/config:**
  - `interp_coeff_linear[256][2]`: 256 fractional phases, 2-tap linear interpolation weights (pair sums to ~1.0).
  - `interp_coeff[256][4]`: 256-phase, 4-coefficient interpolation table (higher-quality than linear; fixed kernel per phase).
  - `sinc_table7[256][7]`: 256-phase, 7-tap sinc-like kernel table for higher-quality resampling.
  - Uses `fluid_real_t` (precision/type decided elsewhere in FluidSynth build).
- **Dependencies:** No functions; compile-time data only. Depends on `fluid_real_t` typedef and consumers in rvoice DSP/resampling paths.
- **Integration role:** Shared coefficient source for real-time sample playback/interpolation, trading binary size for deterministic, fast inner-loop reads.
- **Risks:**
  - Marked generated; manual edits will be lost and can desync from generator assumptions.
  - Large static tables increase object size and cache pressure.
  - Any mismatch between generator settings and runtime assumptions (phase count/tap count/type precision) can cause artifacts.
- **Study notes:** Coefficients are phase-indexed and largely symmetric; center rows show expected midpoint behavior. This is a classic “precompute kernels, index by fractional phase” design.

### `sources/gaming/wine/libs/fluidsynth/glib.c`
- **Purpose:** Minimal GLib runtime function implementations backed by Win32 APIs, enough for FluidSynth’s needs under Wine.
- **Important symbols/config:**
  - Formatting: `g_vsnprintf`, `g_snprintf` wrap `_vsnprintf`.
  - Timing/sleep: `g_get_monotonic_time` via `QueryPerformanceCounter/Frequency`; `g_usleep` via `Sleep`.
  - Threads: `g_thread_try_new`, `g_thread_join`, `g_thread_unref`, `g_thread_wrapper`.
  - Errors/files: `g_clear_error`, `g_file_test`.
- **Dependencies:** Win32 threading/sync/time/filesystem APIs (`CreateThread`, `WaitForSingleObject`, `Interlocked*`, `QueryPerformanceCounter`, `Sleep`, `GetFileAttributesA`), plus declarations from local `glib.h`.
- **Integration role:** Compatibility shim so Fluidsynth code expecting GLib symbols can compile/run without full GLib.
- **Risks:**
  - `g_vsnprintf`: `size == 0` is unsafe (`size - 1` underflow + `buffer[0]` write path).
  - `g_thread_try_new` ignores `name` and `err`; limited diagnostics.
  - `g_usleep` rounds to milliseconds; microsecond precision is not honored.
  - `g_clear_error` only nulls pointer; no ownership/free semantics.
  - `g_file_test` supports only a subset of GLib test flags.
- **Study notes:** This is intentionally narrow-scope behavior parity, not full GLib compatibility.

### `sources/gaming/wine/libs/fluidsynth/glib.h`
- **Purpose:** Local GLib-like header exposing types/macros/functions required by this Fluidsynth build, mapped to CRT/Win32 primitives.
- **Important symbols/config:**
  - Version/config macros: `GLIB_MAJOR_VERSION 2`, `GLIB_MINOR_VERSION 54`, `GLIB_CHECK_VERSION`.
  - Endianness helpers/macros (`G_BYTE_ORDER`, `GINT32_FROM_LE`, etc.).
  - Core types: `gpointer`, `GThreadFunc`, `GError`, `GThread`.
  - Allocation/util: `g_new`, `g_free`, `g_return_val_if_fail`.
  - Sync/atomic wrappers: `GMutex`/`GRecMutex`/`GCond` and `g_atomic_int_*`.
  - File test flags: `G_FILE_TEST_EXISTS`, `G_FILE_TEST_IS_REGULAR`.
- **Dependencies:** C runtime headers + Wine/Windows headers (`windef.h`, `winbase.h`, `winsock.h`) and compiler/Wine attributes (`__WINE_CRT_PRINTF_ATTR`).
- **Integration role:** Contract layer that lets upstream GLib-using Fluidsynth code compile against lightweight Wine-native substitutes.
- **Risks:**
  - API surface is partial; unsupported GLib behaviors may silently differ.
  - Some macros are simplified (`G_LIKELY/G_UNLIKELY` no branch hints).
  - Atomic helpers rely on specific Win32 memory primitives/casting assumptions.
- **Study notes:** Treat this as an ABI/portability shim, not a drop-in GLib replacement; check every used GLib call for semantic gaps.

