# Research: sources/base-system/systemd/src/include/glibc/stdlib.h

Source group: `group-008660-681a8625d9c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/include/glibc/stdio.h`

**Purpose**
- Provides a wrapper around glibc `stdio.h` that disables C23/C2X `strtol` feature toggles before including the real header.
- Ensures `sscanf`/`fscanf` resolve to older `__isoc99_*` ABI symbols (not `__isoc23_*`), preserving older glibc symbol requirements.

**Important symbols/configuration**
- Includes `<features.h>` first so glibc feature macros are initially defined.
- Explicitly overrides:
  - `__GLIBC_USE_C2X_STRTOL` → `0` (glibc 2.38–2.39 name)
  - `__GLIBC_USE_C23_STRTOL` → `0` (glibc 2.40+ name)
- Uses `#include_next <stdio.h>` to continue normal system-header resolution after macro override.

**Dependencies**
- Depends on glibc internal feature macro behavior in `<features.h>` and how `<stdio.h>` checks `__GLIBC_USE(...)`.
- Depends on compiler include-path ordering so this wrapper is found before system `stdio.h`.

**Integration role**
- Acts as ABI-compatibility glue in systemd’s include layer to avoid newer GLIBC_2.38+ symbol dependencies when not needed.
- `/* IWYU pragma: export */` indicates this wrapper should be treated as exporting the underlying public header.

**Risks**
- Relies on glibc internal macro names/semantics, which may change again.
- Assumes the only relevant behavioral delta (`0b` parsing in `%i`) is unused; future code may accidentally depend on it.
- Include-order mistakes could bypass the wrapper and reintroduce symbol-version drift.

**Study notes**
- Track glibc header changes around `__GLIBC_USE_*_STRTOL` and stdio redirections across versions.
- Verify build/link artifacts to confirm expected symbol versions (`__isoc99_*` vs `__isoc23_*`) in produced binaries.

---

### `sources/base-system/systemd/src/include/glibc/stdlib.h`

**Purpose**
- Wraps glibc `stdlib.h` to keep `strtol`-family functions bound to legacy GLIBC_2.2.5 symbols instead of `__isoc23_*` redirects.

**Important symbols/configuration**
- Same macro override pattern as `stdio.h` wrapper:
  - `__GLIBC_USE_C2X_STRTOL` → `0`
  - `__GLIBC_USE_C23_STRTOL` → `0`
- `#include_next <stdlib.h>` pulls in actual libc declarations after forcing the compatibility mode.

**Dependencies**
- Depends on glibc’s internal feature gating and symbol redirection implementation in `stdlib` headers.
- Requires wrapper precedence in include search paths.

**Integration role**
- Prevents accidental adoption of newer symbol versions from libc parsing APIs, improving runtime compatibility with older glibc targets.
- Complements the stdio wrapper: both suppress C23 `0b`-related redirection pathways.

**Risks**
- Fragile against future glibc macro-renaming or refactoring.
- Behavioral tradeoff is intentional (`0b` prefix in base 0/2 parsing disabled); callers must not rely on that feature.
- If mixed with code compiled without this wrapper, symbol-version consistency could diverge.

**Study notes**
- Audit consumers of `strtol`-family calls for any expectation of C23 binary-prefix parsing.
- Add/maintain CI checks that inspect linked symbol versions to catch regressions when toolchains/glibc are upgraded.

