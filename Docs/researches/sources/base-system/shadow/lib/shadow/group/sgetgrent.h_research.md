# Research: sources/base-system/shadow/lib/shadow/group/sgetgrent.h

Source group: `group-004444-405994925fb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/lib/shadow/group/sgetgrent.c`

### Purpose
Parses one textual `/etc/group`-style line into a `struct group` (`sgetgrent()`), including splitting the member list into `gr_mem`.

### Important symbols and behavior
- `static char **list(char *s)`
  - Converts comma-separated member names into `char **` via `astrsep2ls`.
  - Uses `static char **members`; frees previous allocation on each call.
  - If final token is empty (`""`), rewrites it to `NULL` to terminate `gr_mem`.
- `struct group *sgetgrent(const char *s)`
  - Uses `static char *dup` as mutable copy of input and `static struct group grent` as return storage.
  - Strips trailing newline via `stpsep(dup, "\n")`.
  - Splits into 4 `:` fields via `strsep2arr_a(dup, ":", fields)`.
  - Validates non-empty GID field (`fields[2]`), parses with `get_gid`.
  - Fills `grent.gr_name`, `grent.gr_passwd`, `grent.gr_gid`, `grent.gr_mem`.

### Dependencies / configuration
- System headers: `<grp.h>`, `<stdlib.h>`, `<string.h>`, `<sys/types.h>`.
- Internal helpers:
  - `astrsep2ls` (tokenize to dynamic list),
  - `strsep2arr_a` (split into fixed field array),
  - `stpsep` (truncate at delimiters),
  - `streq` (string equality),
  - `get_gid` (numeric conversion/validation).
- Includes `config.h` and shared project headers (`defines.h`, `prototypes.h`, etc.).

### Integration role
Acts as a low-level parser used where shadow/group code needs to deserialize group entries from in-memory strings instead of direct file APIs like `getgrent(3)`.

### Risks / caveats
- Not reentrant/thread-safe: returns pointers into static storage (`dup`, `grent`, `members`) overwritten on next call.
- Caller must not `free()` returned pointers.
- Early-return paths after `free(dup)`/`strdup` failure are safe, but object lifetime is single-call.
- Assumes correct field count/format from `strsep2arr_a`; malformed lines return `NULL`.

### Study notes
- Compare semantics to libc `sgetgrent` variants if portability matters.
- Verify `strsep2arr_a` contract (required number of fields, handling extra colons).
- Check how empty member lists should be represented across callers (`NULL` vs `["", NULL]`).

---

## `sources/base-system/shadow/lib/shadow/group/sgetgrent.h`

### Purpose
Public declaration for `sgetgrent(const char *s)` within shadow’s group parsing library.

### Important symbols / configuration
- Include guard: `SHADOW_INCLUDE_LIB_SHADOW_GROUP_SGETGRENT_H_`.
- Includes:
  - `config.h` (project build config),
  - `<grp.h>` (defines `struct group`).
- Exposes:
  - `struct group *sgetgrent(const char *s);`

### Dependencies / integration role
Serves as the interface boundary for consumers in the codebase that need string-to-group parsing implemented in `sgetgrent.c`.

### Risks / caveats
- API signature does not advertise static-storage lifetime/thread-safety limitations; users must know behavior from implementation/docs.

### Study notes
- Worth checking whether adjacent headers/documentation define ownership/lifetime guarantees explicitly.


