# Research: sources/multimedia/ffmpeg/compat/float/limits.h

Source group: `group-023272-5d62a884bb29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/compat/float/float.h`

**Purpose**
- Compatibility shim to override potentially incorrect floating-point limit macros from platform headers.
- Ensures FFmpeg code sees stable IEEE-754-like constants for `float`/`double` extrema.

**Important symbols/configuration**
- `#include_next <float.h>`: pulls the system’s real `float.h` first.
- Conditional guard: `#ifdef FLT_MAX` (only rewrites when expected macros exist).
- Undef/redefine sequence:
  - `FLT_MAX` → `3.40282346638528859812e+38F`
  - `FLT_MIN` → `1.17549435082228750797e-38F`
  - `DBL_MAX` → `((double)1.79769313486231570815e+308L)`
  - `DBL_MIN` → `((double)2.22507385850720138309e-308L)`

**Dependencies**
- Relies on compiler support for `#include_next`.
- Depends on system `<float.h>` being reachable and defining standard macro names.

**Integration role**
- Part of FFmpeg `compat` layer; likely injected via include path ordering so this header shadows/augments standard headers on problematic targets.
- Stabilizes numeric boundary assumptions used across codecs, DSP, and parsing logic.

**Risks**
- Assumes IEEE-754 ranges; could be inaccurate on non-IEEE or unusual ABI/FP formats.
- Macro replacement may diverge from true runtime behavior on exotic systems.
- `#include_next` is non-standard (GNU/Clang extension), portability concern for niche toolchains.

**Study notes**
- Check build system/include-order rules to see when `compat/float/float.h` is selected.
- Verify whether any target list documents known broken `float.h` implementations.
- Confirm whether `*_TRUE_MIN`, `LDBL_*`, or NaN/Inf handling is addressed elsewhere.

---

### FILE: `sources/multimedia/ffmpeg/compat/float/limits.h`

**Purpose**
- Companion compatibility header that ensures `<float.h>` fixes are pulled in when code includes `<limits.h>`.

**Important symbols/configuration**
- `#include_next <limits.h>`: preserves system integer limits header behavior.
- `#include <float.h>`: forces inclusion of (possibly overridden) float-limit definitions after limits.

**Dependencies**
- Depends on the companion `compat/float/float.h` being discoverable via include path before system headers.
- Also relies on `#include_next` support.

**Integration role**
- Bridges include patterns in third-party/system code paths where only `limits.h` is included, guaranteeing FP macro remediation still occurs.
- Reduces fragility from header-include order differences across translation units.

**Risks**
- If include path is misconfigured, `<float.h>` may resolve to system header directly, bypassing intended fix.
- Potential subtle interactions with libc header internals if they assume strict include sequencing.

**Study notes**
- Inspect FFmpeg configure/Makefile include flags (`-I` ordering) to confirm this wrapper precedence.
- Trace a representative TU that includes `<limits.h>` only and verify macro values at preprocess time.

