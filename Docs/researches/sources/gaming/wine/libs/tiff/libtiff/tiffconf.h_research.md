# Research: sources/gaming/wine/libs/tiff/libtiff/tiffconf.h

Source group: `group-020197-385063210ca6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tiff/libtiff/tiff.h`
- **Purpose:** Core TIFF format definition header: magic/version constants, file header structs (ClassicTIFF and BigTIFF), data type enum, and the canonical tag/value macro registry (baseline TIFF, EXIF/GPS aliases, DNG, GeoTIFF, private/pseudo tags).
- **Important symbols/configuration:**
  - `TIFF_VERSION_CLASSIC` (42), `TIFF_VERSION_BIG` (43), endian magic constants.
  - `TIFFHeaderCommon`, `TIFFHeaderClassic`, `TIFFHeaderBig` drive on-disk header interpretation.
  - `TIFFDataType` includes BigTIFF-specific `TIFF_LONG8`, `TIFF_SLONG8`, `TIFF_IFD8`.
  - Deprecated typedef bridge (`int8`, `uint16`, etc.) gated by `TIFF_DISABLE_DEPRECATED`.
  - Massive `#define TIFFTAG_*` namespace plus pseudo-tags (`> 65535`) used for runtime codec controls, not file serialization.
- **Dependencies:** Includes `tiffconf.h` for platform/config typedef and feature glue; relies on stdint types being available through that chain.
- **Integration role:** Base ABI/shared vocabulary for all libtiff public and internal APIs (`tiffio.h`, `tiffiop.h`, directory/tag logic, codec selection).
- **Risks:**
  - Tag aliasing/overlap is intentional in places (EXIF/TIFF-EP/IPTC) and easy to misuse.
  - Pseudo-tags can be mistaken for persistent metadata.
  - Deprecated integer typedefs can hide portability bugs if mixed with modern fixed-width types.
- **Study notes:** Treat this as the “protocol/constants” layer; read alongside tag handling APIs (`TIFFSetField`/`TIFFGetField`) to understand varargs type expectations.

## `sources/gaming/wine/libs/tiff/libtiff/tiffconf.h`
- **Purpose:** Generated build-configuration header for installed libtiff behavior/capabilities.
- **Important symbols/configuration:**
  - Platform size/sign bridge: `TIFF_SSIZE_T intptr_t`.
  - Endian/fill behavior: `HOST_BIGENDIAN 0`, `HOST_FILLORDER FILLORDER_LSB2MSB` (with explicit caveat comments).
  - Codec feature switches: enabled (`CCITT`, `JPEG`, `LZW`, `ZIP`, etc.) vs disabled (`JBIG`, `LERC`, `LIBDEFLATE`, `OJPEG` here).
  - Defaults affecting behavior: `STRIPCHOP_DEFAULT`, `DEFAULT_EXTRASAMPLE_AS_ALPHA`, `CHECK_JPEG_YCBCR_SUBSAMPLING`, `MDI_SUPPORT`.
- **Dependencies:** Standard headers (`stddef.h`, `stdint.h`, `inttypes.h`); consumes constants from other TIFF headers (`FILLORDER_*`, `TIFF_STRIPCHOP`).
- **Integration role:** Compile-time capability matrix used by internal code paths in `tiffiop.h` and codec init registration.
- **Risks:**
  - Generated file: manual edits are fragile and may be overwritten by configure/CMake.
  - Feature mismatch between this config and linked external libs (e.g., JPEG/ZIP) can cause build/runtime surprises.
- **Study notes:** For behavior debugging, verify this file first; it explains why particular codec paths exist or are compiled out.

## `sources/gaming/wine/libs/tiff/libtiff/tiffio.h`
- **Purpose:** Public libtiff API surface (opaque `TIFF` handle, type system, I/O, directory/tag APIs, codec registration, RGBA conversion, error/warning hooks, open options).
- **Important symbols/configuration:**
  - Public scalar types: `tmsize_t`, `toff_t`, `tdir_t`, deprecated aliases (`ttag_t`, `tsize_t`, etc.).
  - Callback ABI: `TIFFReadWriteProc`, `TIFFSeekProc`, `TIFFMapFileProc`, etc. for custom backends (`TIFFClientOpen*`).
  - Open hardening knobs via `TIFFOpenOptions` (max allocations, unknown tag warnings, re-entrant handlers).
  - Dual 32/64 size query API families (`TIFFStripSize`/`TIFFStripSize64`, etc.).
  - RGBA helper structs (`TIFFRGBAImage`, `TIFFYCbCrToRGB`, `TIFFCIELabToRGB`) and conversion entrypoints.
- **Dependencies:** Includes `tiff.h` and `tiffvers.h`; uses stdarg/stdio and optional Win32 handle types.
- **Integration role:** Main boundary between applications (here, Wine-side consumers) and libtiff internals.
- **Risks:**
  - Varargs tag API is type-sensitive; wrong promoted types can corrupt reads/writes.
  - Mixed deprecated and modern types can cause truncation/sign issues across 32/64-bit targets.
  - Caller-owned buffer sizing for some conversion helpers is nontrivial and error-prone.
- **Study notes:** Map every `TIFFSetField/TIFFGetField` usage to exact tag datatype/count from `tiff.h` before changing callsites.

## `sources/gaming/wine/libs/tiff/libtiff/tiffiop.h`
- **Purpose:** Internal/private libtiff runtime header: full `struct tiff` state, internal method table hooks, utility macros, overflow helpers, codec init declarations.
- **Important symbols/configuration:**
  - `struct tiff` contains file state, directory state, buffer/mmap state, codec vtable pointers, tag registry, per-instance error handlers, memory limits.
  - Extensive `tif_flags` bitmask controls behavior (`TIFF_BIGTIFF`, `TIFF_DEFERSTRILELOAD`, `TIFF_LAZYSTRILELOAD`, etc.).
  - Arithmetic/safety helpers (`TIFFhowmany_*`, `TIFFSafeMultiply`, checked alloc/multiply functions).
  - Platform I/O abstraction macros (`_TIFF_lseek_f`, `_TIFF_fstat_f`) for Win32 vs POSIX.
  - Internal codec init exports gated by build macros (`TIFFInitJPEG`, `TIFFInitZIP`, `TIFFInitLERC`, ...).
- **Dependencies:** `tif_config.h`, system headers, `tif_hash_set.h`, `tiffio.h`, `tif_dir.h`; compile-time feature macros from config.
- **Integration role:** Central internal contract tying together directory parsing/writing, compression modules, memory policy, and file backend dispatch.
- **Risks:**
  - This is ABI-sensitive internal state; field/order changes are high-risk across compilation units.
  - Flag interaction complexity can create subtle read/write mode bugs.
  - Large-file, mmap, and deferred strile-loading logic increase correctness/security surface.
- **Study notes:** For bug tracing, inspect transitions of `tif_flags`, `tif_curdir`, `tif_diroff`, and allocation counters together.

## `sources/gaming/wine/libs/tiff/libtiff/tiffvers.h`
- **Purpose:** Compile-time libtiff version metadata and comparison macros.
- **Important symbols/configuration:**
  - `TIFFLIB_VERSION_STR` reports human-readable version/copyright.
  - Numeric version tuple: `TIFFLIB_MAJOR_VERSION 4`, `...MINOR 7`, `...MICRO 1`.
  - Build date-ish integer `TIFFLIB_VERSION 20250911`.
  - `TIFFLIB_AT_LEAST(major,minor,micro)` helper for conditional compilation.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Used by consumers/internal code for compile-time compatibility branching; runtime version still comes from `TIFFGetVersion()`.
- **Risks:** Compile-time checks can diverge from runtime linked library if headers and binary are mismatched.
- **Study notes:** Prefer runtime checks when plugin/shared-library version skew is possible.

## `sources/gaming/wine/libs/tiff/libtiff/uvcode.h`
- **Purpose:** Static lookup table for LogLuv UV encoding/decoding (`uv_row` grid metadata).
- **Important symbols/configuration:**
  - Constants: `UV_SQSIZ`, `UV_NDIVS`, `UV_VSTART`, `UV_NVS`.
  - `uv_row[UV_NVS]` entries store `ustart`, `nus`, `ncum` used for quantized UV index mapping.
- **Dependencies:** None explicit in this header; consumed by LogLuv conversion implementation files.
- **Integration role:** Data-only companion to LogLuv math exposed via public conversion functions in `tiffio.h` when `LOGLUV_PUBLIC` is enabled.
- **Risks:**
  - Table integrity is critical; accidental edits silently alter color conversion behavior.
  - Float precision/rounding assumptions may vary across compilers/architectures.
- **Study notes:** Treat as generated reference data, not hand-edited logic; validate with color-conversion regression tests if modified.

