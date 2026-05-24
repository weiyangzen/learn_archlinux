# Research: sources/base-system/glibc/sysdeps/mips/nofpu/feupdateenv.c

Source group: `group-002835-c9d075cb5490`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mips/nofpu/fesetenv.c`

**Purpose**
- MIPS no-FPU (soft-float) override wrapper for `fesetenv`.
- Forces legacy soft-float exception macro behavior so old `FE_NOMASK_ENV` usage still fails as intended (bug 17088 regression guard).

**Important symbols / configuration**
- `#undef FE_ALL_EXCEPT` then `#define FE_ALL_EXCEPT 0x7c`
- `#define FE_NOMASK_ENV ((const fenv_t *) -2)` (legacy sentinel)
- Includes generic implementation via `#include <math/fesetenv.c>` after macro overrides.

**Dependencies**
- `<fenv.h>` for `fenv_t` and base floating-point environment interface.
- `math/fesetenv.c` (shared core implementation) that is parameterized by these macros.

**Integration role**
- Architecture/sysdeps shim: adapts generic math code to MIPS soft-float historical ABI/API expectations.
- Keeps behavior compatible with prior header definitions rather than silently accepting unsupported exception masking semantics.

**Risks**
- Macro coupling risk: if `math/fesetenv.c` assumptions change, this override may become stale.
- Magic constants (`0x7c`, `-2` pointer sentinel) are fragile and architecture-history dependent.
- Easy to break during refactors because behavior depends on include order and preprocessor state.

**Study notes**
- Review bug 17088 context to understand the exact failure mode being preserved.
- Compare with MIPS FPU-enabled sysdeps variants to see why no-FPU path must force this compatibility behavior.

---

## `sources/base-system/glibc/sysdeps/mips/nofpu/feupdateenv.c`

**Purpose**
- Parallel MIPS no-FPU wrapper for `feupdateenv`.
- Same compatibility fix as above: preserve error behavior for legacy `FE_NOMASK_ENV` in soft-float builds.

**Important symbols / configuration**
- Re-defines:
  - `FE_ALL_EXCEPT` to `0x7c`
  - `FE_NOMASK_ENV` to `((const fenv_t *) -2)`
- Pulls in generic body with `#include <math/feupdateenv.c>`.

**Dependencies**
- `<fenv.h>`
- Shared implementation file `math/feupdateenv.c`, with behavior influenced by local macro definitions.

**Integration role**
- Ensures consistent env-update semantics on MIPS no-FPU with historical glibc behavior.
- Works as an architecture-local preprocessor adaptation layer, not a standalone implementation.

**Risks**
- Same preprocessor fragility and magic-value maintenance risk as `fesetenv.c`.
- Potential divergence if one wrapper is updated without the other (they are intentionally symmetric).

**Study notes**
- Treat `fesetenv.c` and `feupdateenv.c` as a pair; verify both remain aligned when touching exception/env macro logic.
- Useful follow-up: inspect tests tied to bug 17088 to confirm expected failure signaling paths.

