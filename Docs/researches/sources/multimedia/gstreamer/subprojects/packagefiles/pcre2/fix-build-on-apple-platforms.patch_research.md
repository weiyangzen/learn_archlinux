# Research: sources/multimedia/gstreamer/subprojects/packagefiles/pcre2/fix-build-on-apple-platforms.patch

Source group: `group-025328-0a345d75b748`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/packagefiles/pcre2/fix-build-on-apple-platforms.patch`

### Purpose
Backports/fixes upstream `pcre2` + `sljit` Apple allocator logic so GStreamer’s vendored package builds on more Apple-target SDK combinations (including non-macOS Apple targets) and avoids a compile failure when JIT-related macros are unavailable.

### Important symbols / configuration touched
- `SLJIT_UPDATE_WX_FLAGS(from, to, enable_exec)`
  - Added as an empty macro in the non-`TARGET_OS_OSX` branch.
  - Prevents implicit-function-declaration error in C99+ builds.
- `SLJIT_MAP_JIT`
  - Still set to `0` in that branch; indicates no JIT mapping support there.
- Apple platform gate condition changed from:
  - `(defined(TARGET_OS_OSX) && TARGET_OS_OSX) || (TARGET_OS_MAC && !TARGET_OS_IPHONE)`
  - to a more defensive form:
  - `(defined(TARGET_OS_OSX) && TARGET_OS_OSX) || (!defined(TARGET_OS_OSX) && defined(TARGET_OS_MAC) && TARGET_OS_MAC)`
- File affected in both commits:
  - `deps/sljit/sljit_src/allocator_src/sljitExecAllocatorApple.c`

### Dependencies
- Apple SDK headers/macros from `TargetConditionals.h` (`TARGET_OS_OSX`, `TARGET_OS_MAC`, `TARGET_OS_IPHONE`).
- `sljit` allocator/JIT support paths used by `pcre2`.
- Toolchain behavior that treats implicit declarations as errors (`-Wimplicit-function-declaration`, C99+).

### Integration role in repo
- This patch lives under GStreamer packagefiles for `pcre2`, so it is part of downstream packaging/build-fix maintenance.
- It ensures reproducible builds across Apple CI/SDK matrix where upstream assumptions about macros/JIT availability may not hold.

### Risks
- No-op defining `SLJIT_UPDATE_WX_FLAGS` can mask missing WX-flag behavior; safe for “no JIT” paths, but worth confirming no runtime path wrongly expects real WX transitions.
- Preprocessor condition broadening could include/exclude targets differently than before; test coverage across macOS/iOS/tvOS/watchOS SDKs is important.
- As a downstream patch, may conflict with future upstream `sljit`/`pcre2` changes during version bumps.

### Study notes
- This patch is narrowly scoped and build-centric (compile-time portability, not algorithmic logic changes).
- It consists of two sequential fixes:
  1. Stub missing macro to fix compile error.
  2. Adjust Apple platform detection for SDKs where `TARGET_OS_OSX` is absent.
- Good candidate to track for upstream status/removal once bundled `pcre2/sljit` version includes equivalent fixes.

