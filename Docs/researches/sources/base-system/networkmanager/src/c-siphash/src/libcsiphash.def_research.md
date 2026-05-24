# Research: sources/base-system/networkmanager/src/c-siphash/src/libcsiphash.def

Source group: `group-003927-e4ab65640fa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/c-siphash/src/c-siphash.c`
**Purpose**
Implements the SipHash core and public API functions for streaming and one-shot hashing, with SipHash-2-4 as default and SipHash-1-3 variants exposed.

**Important symbols / configuration**
- Internal helpers: `c_siphash_read_le64()`, `c_siphash_rotate_left()`, `c_siphash_sipround()`.
- State init: `c_siphash_init()` seeds `v0..v3` using SipHash constants XOR key halves.
- Streaming engine: `c_siphash_append_N(state, bytes, n_bytes, N)` handles byte carry/padding + 8-byte block rounds.
- Finalization: `c_siphash_finalize_NM(state, N, M)` builds final block `b`, applies final rounds, returns `v0 ^ v1 ^ v2 ^ v3`.
- Public APIs:
  - 2-4: `c_siphash_append()`, `c_siphash_finalize()`, `c_siphash_hash()`
  - 1-3: `c_siphash_append_13()`, `c_siphash_finalize_13()`, `c_siphash_hash_13()`
- Uses `_c_public_` / `_c_always_inline_` from `c-stdaux`.

**Dependencies**
- Standard: `<stddef.h>`, `<stdint.h>`
- Project: `<c-stdaux.h>`, `"c-siphash.h"`

**Integration role**
Core implementation unit linked into `libcsiphash`; all exported ABI functions originate here.

**Risks**
- `c_siphash_append()` with `bytes == NULL` and `n_bytes == 0` is tested, but implementation does `end = bytes + n_bytes`; strict C UB concerns exist for arithmetic on `NULL`.
- `state->n_bytes` can overflow for extremely large cumulative input sizes.
- Finalize mutates state; reusing without `c_siphash_init()` is invalid.

**Study notes**
- Good reference for streaming hash chunk-boundary correctness (`padding` + `n_bytes & 7` logic).
- Shows clean parameterization for different SipHash round counts (`N/M`) without duplicating logic.

---

## FILE: `sources/base-system/networkmanager/src/c-siphash/src/c-siphash.h`
**Purpose**
Public API contract for streaming and one-shot SipHash usage.

**Important symbols / configuration**
- Opaque-forward + full struct definition: `struct CSipHash { v0..v3, padding, n_bytes }`.
- Zero initializer: `#define C_SIPHASH_NULL {0}`.
- Public functions for SipHash-2-4 and SipHash-1-3.
- Inline aliases for explicit “24” naming:
  - `c_siphash_append_24()`, `c_siphash_finalize_24()`, `c_siphash_hash_24()`.

**Dependencies**
- Standard: `<stddef.h>`, `<stdint.h>`
- C++ compatibility via `extern "C"` guards.

**Integration role**
Shared interface consumed by library users and tests; aligns naming across historical default and explicit 2-4 variant.

**Risks**
- Struct is public, so ABI/layout stability matters.
- Caller must enforce lifecycle rule: finalize invalidates active hash state for continued appends.

**Study notes**
- Header intentionally balances explicit variant APIs (`_13`, `_24`) with backward-compatible defaults.

---

## FILE: `sources/base-system/networkmanager/src/c-siphash/src/libcsiphash.def`
**Purpose**
Windows module-definition file controlling exported symbols.

**Important symbols / configuration**
Exports:
- `c_siphash_init`
- `c_siphash_append`
- `c_siphash_finalize`
- `c_siphash_hash`
- `c_siphash_append_13`
- `c_siphash_finalize_13`
- `c_siphash_hash_13`

**Dependencies**
- Consumed by linker via Meson `vs_module_defs`.

**Integration role**
Ensures Windows DLL exports match intended public API set.

**Risks**
- Drift vs header/implementation can cause platform-specific ABI mismatch.

**Study notes**
- Mirrors Linux symbol policy in `.sym`, but in Windows-native format.

---

## FILE: `sources/base-system/networkmanager/src/c-siphash/src/libcsiphash.sym`
**Purpose**
ELF symbol version script for controlled symbol visibility and ABI versioning.

**Important symbols / configuration**
- `LIBCSIPHASH_1`: base API (`init/append/finalize/hash`), `local: *;` hides others.
- `LIBCSIPHASH_2`: adds `_13` APIs, inherits from `LIBCSIPHASH_1`.

**Dependencies**
- Passed to linker via `-Wl,--version-script=...` when supported by `dep_cstdaux`.

**Integration role**
Defines stable ABI generations and prevents accidental symbol leakage.

**Risks**
- Incorrect or stale symbol versioning can break downstream runtime linking expectations.

**Study notes**
- Clean example of additive ABI evolution: new symbols in child version node.

---

## FILE: `sources/base-system/networkmanager/src/c-siphash/src/meson.build`
**Purpose**
Build/test/install definition for `libcsiphash`.

**Important symbols / configuration**
- Builds both static/shared via `both_libraries('csiphash-'+major, ['c-siphash.c'], ...)`.
- Compile args: `-fvisibility=hidden`, `-fno-common`.
- Link-time symbol controls:
  - ELF version script (`libcsiphash.sym`) if `dep_cstdaux` reports support.
  - Windows defs file (`libcsiphash.def`) always provided as `vs_module_defs`.
- `soversion: 0`.
- Declares dependency object `libcsiphash_dep`.
- Installs header and generates pkg-config metadata when not subproject.
- Tests:
  - `test-api` linked to shared lib (symbol visibility/API presence check).
  - `test-basic` linked via declared dependency (behavioral correctness).

**Dependencies**
- `dep_cstdaux`
- Meson’s pkg-config generator module (`mod_pkgconfig` in parent context)

**Integration role**
Central wiring for ABI discipline, packaging metadata, and CI-style validation.

**Risks**
- Conditional version-script usage may produce slightly different symbol behavior across toolchains.
- `major` and project metadata must be set correctly by parent build context.

**Study notes**
- Good pattern for cross-platform export control (ELF `.sym` + Windows `.def`) in one Meson target.

---

## FILE: `sources/base-system/networkmanager/src/c-siphash/src/test-api.c`
**Purpose**
Verifies public shared-library API availability and basic deterministic behavior.

**Important symbols / configuration**
- Uses `CSipHash state = C_SIPHASH_NULL`.
- Calls `c_siphash_init`, `c_siphash_append(..., NULL, 0)`, `c_siphash_finalize`.
- Checks known hash for empty input and compares with `c_siphash_hash()` one-shot result.

**Dependencies**
- Standard asserts/stdlib headers.
- Public header `"c-siphash.h"`.

**Integration role**
Smoke test focused on exported symbols and minimal runtime correctness via shared library linkage.

**Risks**
- Relies on `NULL,0` append semantics; may hide strict-UB concerns noted above if compiler/tooling differs.

**Study notes**
- Test objective is ABI/API reachability, not deep algorithm validation.

---

## FILE: `sources/base-system/networkmanager/src/c-siphash/src/test-basic.c`
**Purpose**
Algorithm correctness and streaming invariance tests against SipHash reference vectors.

**Important symbols / configuration**
- `do_reference_test()`:
  - Verifies internal post-init state words against known values.
  - Verifies post-append and post-finalize internal states.
  - Verifies final hash equals reference `0xa129ca6149be45e5`.
  - Exhaustive 3-chunk decomposition check (`i/j` loops) ensures chunking independence.
  - Confirms one-shot `c_siphash_hash()` parity.
- `test_reference()` checks same payload under multiple input alignments.
- `test_short_hashes()` checks short/incremental append behavior and state equality with controlled buffers.

**Dependencies**
- `<c-stdaux.h>` for `c_assert`.
- Standard headers + `"c-siphash.h"`.

**Integration role**
Primary functional regression guard for correctness, alignment safety, and streaming semantics.

**Risks**
- Mostly 2-4-path focused; dedicated `_13` behavioral vectors are not covered here.
- Heavy state-struct equality checks assume deterministic field behavior and no hidden padding effects beyond current layout/compiler norms.

**Study notes**
- Strong test design: validates both external outputs and internal transition states from reference material.

