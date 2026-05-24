### `sources/gaming/wine/libs/icui18n/decNumber.cpp` (chunk `00001-of-00002`)

**Purpose**
- Core arbitrary-precision decimal arithmetic engine (ICU-adapted decNumber implementation).
- Implements conversion, classification, and a broad set of IEEE-754-style decimal ops: add/subtract, multiply/divide/remainder, compare variants, quantize/rescale, logical digitwise ops, transcendental/math ops (`exp`, `ln`, `log10`, `sqrt`, `power`), and nextUp/nextDown-style stepping.

**Important symbols/configuration**
- Build-time behavior switches:
  - `DECDPUN` (digits per internal Unit), `DECUSE64` (64-bit support), `DECSUBSET` (subset arithmetic rules), `DECCHECK` (operand validation), `DECALLOC` (allocation accounting), `DECTRACE`.
- ICU integration:
  - Public APIs renamed to `uprv_decNumber*`.
  - `malloc/free` remapped to ICU allocators (`uprv_malloc/uprv_free`) via macro.
- Status/trap model:
  - Errors accumulate in `uInt status`, then applied at end via `decStatus` / `uprv_decContextSetStatus`.
  - Local `DEC_sNaN` flag tracks signaling-NaN flow.
- Performance paths:
  - Fastpaths in common ops (e.g., add with aligned short rhs, exact cases in log10).
  - `FASTMUL` chunked 64-bit multiply path (`DECUSE64 && DECDPUN<5`) plus fallback classic long multiplication.
- Key internal helpers (declared/used heavily):
  - `decAddOp`, `decDivideOp`, `decMultiplyOp`, `decFinalize/decFinish`, `decSetCoeff`, `decTrim`, `decCompareOp`, `decNaNs`, `decCheckMath`.

**Dependencies**
- Headers: `decNumber.h`, `decNumberLocal.h`, `cmemory.h`, `uassert.h`, plus C stdlib/string/ctype.
- Strong coupling to `decContext` policy fields (`digits`, `emin`, `emax`, `round`, `extended`, `clamp`, `traps`, `status`).

**Integration role**
- Foundational numeric backend in ICU i18n stack (here vendored under Wine tree): provides deterministic decimal semantics needed by higher-level formatting/calculation paths.
- Exposes C API surface with ICU symbol/export conventions (`U_CAPI`, `U_EXPORT2`).

**Risks / maintenance hotspots**
- Very macro- and config-dependent behavior; correctness/perf shifts significantly with `DECDPUN/DECSUBSET/DECCHECK`.
- Manual memory management and many protected `do { ... } while(0)` blocks rely on disciplined cleanup.
- Trap semantics require “set status last” ordering; refactors can accidentally break this invariant.
- Complex edge-case handling (NaN payloads, infinities, subnormal/underflow, signed zero rules, remainder-near tie behavior).
- Large arithmetic kernels (`decDivideOp`, `decMultiplyOp`, `uprv_decNumberPower`, `uprv_decNumberSquareRoot`) are high-risk for subtle regressions.

**Study notes**
- Read in layers:
  1. API wrappers (`uprv_decNumberX`) to understand externally visible semantics.
  2. Core kernels (`decAddOp`, `decDivideOp`, `decMultiplyOp`) for algorithmic behavior.
  3. Finalization pipeline (`decSetCoeff` + `decFinish/decFinalize`) for rounding/status correctness.
- Keep a matrix of compile-time flags while studying; many branches are flag-specific.
- This chunk ends mid-comment at `decExpOp`; remaining implementation details are in chunk `00002-of-00002`.
