# Research: sources/base-system/shadow/lib/atoi/getnum.h

Source group: `group-004435-c090aaf0f56d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/atoi/a2i.c`
- **Purpose:** Minimal translation unit that includes [`a2i.h`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/atoi/a2i.h). It currently contains no standalone logic.
- **Important symbols/config:** Only `#include "config.h"` and `#include "atoi/a2i.h"`.
- **Dependencies:** Build/config plumbing via `config.h`; conversion API/macros from `a2i.h`.
- **Integration role:** Acts as a compilation anchor in the `atoi` library subtree (useful for consistent build targets even when logic is header-driven).
- **Risks:** Easy to misread as dead code; if build rules rely on this TU, removing it could break expected object/library composition.
- **Study notes:** Real behavior lives in `a2i.h` and lower-level `strtoi` helpers.

### `sources/base-system/shadow/lib/atoi/a2i.h`
- **Purpose:** Type-generic string-to-integer conversion front-end (`a2i`: “alpha to integer”) with range checking and errno propagation.
- **Important symbols/config:**
  - `a2i(T, n, s, endp, base, min, max)`: core macro using `_Generic` to dispatch:
    - signed types → `strtoi_`
    - unsigned types → `strtou_noneg`
  - Return convention: `0` on success, `-1` on error (`-!!status`), and sets `errno = status`.
  - Convenience wrappers: `a2sh/a2si/.../a2ull`.
  - `str2i(T, ...)` and `str2*` wrappers: fixed defaults (`endp=NULL`, `base=0`, full type range via `type_min/type_max`).
- **Dependencies:**
  - [`strtoi.h`] behavior contract for signed parsing.
  - [`strtou_noneg.h`] for unsigned/non-negative enforcement.
  - `typetraits.h` (`QChar_of`, `type_min`, `type_max`).
  - `errno.h`, `stddef.h`, project `config.h`.
- **Integration role:** Shared conversion primitive used by higher-level helpers (`getnum.h`) and likely CLI/config parsing across shadow tools.
- **Risks:**
  - Macro-based API can complicate debugging and type diagnostics.
  - Cast `(char **) endp_` may hide qualifier/type mismatches at callsites.
  - Error signaling mixes return code and global `errno`; callers must check return value consistently.
- **Study notes:** Verify exact `status` semantics from `strtoi_`/`strtou_noneg` and how strict parsing is (e.g., trailing chars, overflow behavior).

### `sources/base-system/shadow/lib/atoi/getnum.c`
- **Purpose:** Companion TU for inline numeric getter APIs declared in `getnum.h`.
- **Important symbols/config:**
  - `extern inline` declarations for `get_fd`, `get_gid`, `get_pid`, `get_uid`.
- **Dependencies:** `config.h`, `<sys/types.h>`, and [`getnum.h`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/atoi/getnum.h).
- **Integration role:** Supports linkage model for header-inline functions (providing/forcing externally linkable forms depending on compiler inline semantics and project flags).
- **Risks:** Inline semantics are compiler/standard-mode sensitive (GNU89 vs C99/C11 style behavior); misconfiguration can cause duplicate/missing symbol issues.
- **Study notes:** Check project compile flags for inline behavior and confirm this TU’s exact role in produced symbols.

### `sources/base-system/shadow/lib/atoi/getnum.h`
- **Purpose:** Small, typed helpers to parse common ID-like numbers (`fd`, `gid`, `pid`, `uid`) from strings with policy-specific bounds.
- **Important symbols/config:**
  - API declarations + inline definitions:
    - `get_fd`: decimal, range `[0, INT_MAX]`
    - `get_gid`: decimal, `[type_min(gid_t), type_max(gid_t)]`
    - `get_pid`: decimal, `[1, type_max(pid_t)]` (disallows `0`)
    - `get_uid`: decimal, `[type_min(uid_t), type_max(uid_t)]`
  - Attributes: `ATTR_STRING(1)` and `ATTR_ACCESS(write_only, 2)` for static analysis/compiler diagnostics.
- **Dependencies:** `a2i.h`, `attr.h`, `typetraits.h`, system limits/types headers.
- **Integration role:** Domain-specific wrappers on top of generic `a2i`; centralizes numeric validation rules for identity/process descriptors.
- **Risks:**
  - Assumes decimal input only (`base=10`), unlike `str2i` auto-base behavior.
  - Return/error behavior inherited from `a2i`; callers must handle `-1` + `errno`.
  - Bound choices encode policy (e.g., `pid != 0`); misuse in contexts where `0` is meaningful could be problematic.
- **Study notes:** Good entry point for tracing where UID/GID/PID/FD parsing rules are enforced uniformly in the codebase.

