# Research: sources/base-system/shadow/lib/shadow/passwd/sgetpwent.h

Source group: `group-004447-dc37cefc0055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/shadow/passwd/getpw.c`
- **Purpose**
  - Translation unit that provides the out-of-line definition anchor for `getpw_uid_or_nam()` declared `inline` in the header.
- **Important symbols / configuration**
  - `extern inline const struct passwd *getpw_uid_or_nam(const char *u);`
  - Includes `config.h` first (project-wide feature/config conventions).
- **Dependencies**
  - Internal header: `shadow/passwd/getpw.h`
  - System type: `<pwd.h>` (`struct passwd`, NSS lookup APIs indirectly).
- **Integration role**
  - Supports linkage behavior for the inline helper so callers across the project can use a single utility without duplicate non-inline logic.
- **Risks**
  - `extern inline` semantics vary by compiler/standard mode; correctness depends on project’s compile flags and `config.h` conventions.
- **Study notes**
  - Confirm project’s C standard + inline policy to ensure no multiple-definition or missing-symbol issues in mixed TU builds.

---

### `sources/base-system/shadow/lib/shadow/passwd/getpw.h`
- **Purpose**
  - Tiny helper API to resolve a user token as either numeric UID or username, then fetch passwd entry.
- **Important symbols / configuration**
  - `inline const struct passwd *getpw_uid_or_nam(const char *u);`
  - Implementation:
    - `get_uid(u, &uid) == 0 ? getpwuid(uid) : getpwnam(u);`
- **Dependencies**
  - Internal numeric parser: `"atoi/getnum.h"` (`get_uid`)
  - System APIs: `<pwd.h>` (`getpwuid`, `getpwnam`), `<sys/types.h>` (`uid_t`)
  - `config.h`
- **Integration role**
  - Normalizes caller behavior when CLI/config values may be UID string or login name.
- **Risks**
  - Returns pointer to static storage from libc lookup APIs; not thread-safe/reentrant (`getpwuid_r`/`getpwnam_r` would be safer for concurrent use).
  - Ambiguity: purely numeric usernames will be treated as UID if parse succeeds.
  - No `errno`/reason propagation; caller only gets nullable pointer.
- **Study notes**
  - Check call sites for concurrency assumptions and whether numeric-name ambiguity is acceptable in this codebase.

---

### `sources/base-system/shadow/lib/shadow/passwd/sgetpwent.c`
- **Purpose**
  - Parses a colon-separated passwd entry string into `struct passwd`.
- **Important symbols / configuration**
  - `struct passwd *sgetpwent(const char *s)`
  - Static storage:
    - `static char *dup`
    - `static struct passwd pwent`
  - Field parsing via `strsep2arr_a(..., ":", fields)` expecting 7 passwd fields.
  - UID/GID validation via `get_uid` / `get_gid`.
- **Dependencies**
  - Internal helpers:
    - `"atoi/getnum.h"` (`get_uid`, `get_gid`)
    - `"string/strcmp/streq.h"` (blank checks)
    - `"string/strtok/stpsep.h"` (newline trim)
    - `"string/strtok/strsep2arr.h"` (tokenization)
  - Project headers: `defines.h`, `prototypes.h`, `config.h`
  - System: `<pwd.h>`, `<stdlib.h>`, `<string.h>`, `<sys/types.h>`
- **Integration role**
  - String-to-`passwd` converter likely used by shadow tooling when reading/editing passwd-like lines outside direct NSS calls.
- **Risks**
  - Not thread-safe/reentrant due to static buffer/state and returned pointers into `dup`.
  - Returned struct contents are invalidated by next call.
  - `strsep2arr_a` failure path after allocation returns `NULL`; memory is retained until next call (bounded leak-like retention pattern).
  - Input trust boundary: malformed colon layout rejected, but no richer diagnostics.
- **Study notes**
  - Verify expected behavior of `strsep2arr_a` (exact field-count enforcement) and whether callers rely on persistent data past subsequent invocations.

---

### `sources/base-system/shadow/lib/shadow/passwd/sgetpwent.h`
- **Purpose**
  - Public declaration for passwd-line parser.
- **Important symbols / configuration**
  - `struct passwd *sgetpwent(const char *s);`
  - Include guard: `SHADOW_INCLUDE_LIB_SHADOW_PASSWD_SGETPWENT_H_`
- **Dependencies**
  - `config.h`, `<pwd.h>`
- **Integration role**
  - Exposes parsing utility across library/program modules that need in-memory passwd struct construction from text.
- **Risks**
  - Header signature does not convey non-reentrant/static-storage behavior; misuse risk unless callers know implementation contract.
- **Study notes**
  - Consider documenting lifetime/thread-safety contract near declaration to prevent incorrect caller assumptions.

