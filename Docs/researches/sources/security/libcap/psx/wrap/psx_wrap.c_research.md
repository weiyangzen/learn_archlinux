# Research: sources/security/libcap/psx/wrap/psx_wrap.c

Source group: `group-026775-ef7274b8a1a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/libcap/psx/wrap/psx_wrap.c`

### Purpose
Provides a fallback/bridge implementation for `__real_pthread_create` used by libpsx when linker wrapping (`--wrap=pthread_create`) is expected. It detects incorrect linkage and fails fast.

### Important Symbols / Configuration
- `__real_pthread_create(...)` (declared `weak` and defined here):
  - Intended to be supplied by linker wrapping.
  - Weak definition allows override by a stronger symbol from proper link setup.
- `__wrap_pthread_create(...)` (extern):
  - Wrapper symbol expected when `pthread_create` is wrapped at link time.
- Runtime check:
  - `if (&pthread_create == &__wrap_pthread_create)` indicates wrapping is misconfigured.
  - On failure prints `libpsx is not linked correctly` and exits with status `1`.

### Dependencies
- `<pthread.h>` for `pthread_t`, `pthread_attr_t`, `pthread_create`.
- `<stdio.h>` for `fprintf`.
- `<stdlib.h>` for `exit`.
- Relies on linker symbol interposition/wrap behavior.

### Integration Role
- Sits in libcap/libpsx wrap layer.
- Ensures thread creation path is valid under expected wrapping model.
- Acts as a guardrail so mislinked binaries fail immediately instead of running with subtly broken psx behavior.

### Risks
- Hard process termination on mislink (`exit(1)`), which is intentional but severe.
- Depends on toolchain/linker semantics; unusual linkers or LTO/interposition changes could affect symbol identity assumptions.
- If wrapping setup changes, this detection logic may need reevaluation.

### Study Notes
- Key concept: GNU ld `--wrap` pattern (`__real_*` / `__wrap_*`).
- `weak` here is a compatibility fallback mechanism, not the preferred final binding.
- The address-comparison check is a minimal sanity test for correct wrap resolution.

