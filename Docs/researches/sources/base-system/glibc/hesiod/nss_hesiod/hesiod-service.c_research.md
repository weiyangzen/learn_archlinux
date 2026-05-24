# Research: sources/base-system/glibc/hesiod/nss_hesiod/hesiod-service.c

Source group: `group-002292-81a0e3bbfc44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `hesiod-grp.c`
- **Purpose**: Implements glibc NSS `group` backend for Hesiod, covering `getgrnam_r`, `getgrgid_r`, and dynamic supplementary group expansion via `initgroups`.
- **Important symbols/config**: `NSS_DECLARE_MODULE_FUNCTIONS(hesiod)`, `_nss_hesiod_getgrnam_r`, `_nss_hesiod_getgrgid_r`, `_nss_hesiod_initgroups_dyn`, helper `lookup`, `internal_gid_from_group`, `internal_gid_in_list`; reuses `_nss_files_parse_grent` from `files-parse.c`.
- **Dependencies**: Hesiod client API (`hesiod_init`, `hesiod_resolve`, `hesiod_free_list`, `hesiod_end`), NSS status codes, libc parsing/conversion (`strtol`, `snprintf`, `realloc`), `MIN` from `<sys/param.h>`.
- **Integration role**: Bridges Hesiod TXT-like records into `struct group` and group ID lists expected by NSS/glibc account resolution pipeline.
- **Risks/edge cases**: Only first `group` record is parsed in `lookup`; `snprintf("%d", gid_t)` may be type-mismatch-prone on platforms where `gid_t` is not `int`; `_nss_hesiod_initgroups_dyn` returns `NSS_STATUS_SUCCESS` even after allocation failure path (`goto done`), potentially masking partial results.
- **Study notes**: `grplist` tokens can be numeric gids or group names; non-numeric names are resolved again as Hesiod `group` entries and parsed manually for field 3 (gid).

### `hesiod-proto.c`
- **Purpose**: NSS Hesiod backend for protocol database (`getprotobyname_r`, `getprotobynumber_r`).
- **Important symbols/config**: Local parser built with `LINE_PARSER` because no prebuilt parser is used here; parses `p_name`, `p_proto`, aliases (`TRAILING_LIST_MEMBER p_aliases`).
- **Dependencies**: Hesiod resolve lifecycle APIs, NSS status/ABI, parser scaffolding from `<nss/nss_files/files-parse.c>`.
- **Integration role**: Converts Hesiod `protocol`/`protonum` records into `struct protoent`, iterating multiple returned records until a valid parse is found.
- **Risks/edge cases**: Buffer sizing relies on internal parser buffer layout (`data->linebuffer` math); malformed entries are skipped unless parser hard-fails; errno restoration behavior may hide underlying parse causes from callers.
- **Study notes**: Unlike passwd/group files, this code explicitly iterates all Hesiod answers (`char **item`) and stops on first parseable match.

### `hesiod-pwd.c`
- **Purpose**: Implements NSS Hesiod passwd lookup (`getpwnam_r`, `getpwuid_r`) using standard passwd line parsing.
- **Important symbols/config**: `_nss_hesiod_getpwnam_r`, `_nss_hesiod_getpwuid_r`, `lookup`; parser reused via `_nss_files_parse_pwent` (`ENTNAME pwent`, `STRUCTURE passwd`).
- **Dependencies**: Hesiod resolver API, NSS result model, libc string/stdio/error handling.
- **Integration role**: Supplies `struct passwd` records from Hesiod namespaces (`passwd`, `uid`) to glibc NSS account lookup chain.
- **Risks/edge cases**: Uses only `*list` (first Hesiod response), so additional candidate records are ignored; `snprintf("%d", uid_t)` has same portability caveat as gid formatting.
- **Study notes**: Control flow mirrors `hesiod-grp.c` lookup pattern closely, suggesting a reusable template pattern across Hesiod NSS maps.

### `hesiod-service.c`
- **Purpose**: NSS Hesiod backend for services database (`getservbyname_r`, `getservbyport_r`) with Hesiod-specific record format.
- **Important symbols/config**: Custom parser via `LINE_PARSER`; separator macro `ISSC_OR_SPACE(c)` treats `;` and whitespace as delimiters; parses `s_name`, `s_proto`, and `s_port` with `htons` conversion; optional protocol filter in `lookup`.
- **Dependencies**: Hesiod APIs, NSS APIs, network headers for byte-order helpers (`htons`, `ntohs`), parser infra from `files-parse.c`.
- **Integration role**: Normalizes Hesiod service records into `struct servent`; supports both name and numeric port queries with protocol disambiguation.
- **Risks/edge cases**: Port lookup string uses `ntohs(port)` implying caller supplies network-byte-order port as NSS API expects; protocol match is case-insensitive (`strcasecmp`) but only after successful parse; malformed/mixed records may cause partial match behavior.
- **Study notes**: Iterative matching logic is similar to `hesiod-proto.c`, but adds semantic filter (`protocol == NULL || strcasecmp(...) == 0`) after parse.

