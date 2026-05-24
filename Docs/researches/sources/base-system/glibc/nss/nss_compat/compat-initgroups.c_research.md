# Research: sources/base-system/glibc/nss/nss_compat/compat-initgroups.c

Source group: `group-002490-407946713d85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/nss/nss_compat/compat-grp.c`

- **Purpose**: Implements `nss_compat` group resolution (`setgrent/getgrent/getgrnam/getgrgid`) by combining local `/etc/group` parsing with compat directives (`+`, `-`) and delegating to the configured backend (typically NIS/NIS+) when needed.
- **Important symbols/configuration**:
  - Global backend hooks: `setgrent_impl`, `getgrnam_r_impl`, `getgrgid_r_impl`, `getgrent_r_impl`, `endgrent_impl`.
  - Stateful cursor: `ent_t` (`files` mode switch, file stream, blacklist, backend setent status).
  - Entry points: `_nss_compat_setgrent`, `_nss_compat_getgrent_r`, `_nss_compat_getgrnam_r`, `_nss_compat_getgrgid_r`, `_nss_compat_endgrent`.
  - Compat control flow in parsers:
    - `-group` => add to blacklist.
    - `+group` => fetch named group from backend; blacklist it to avoid duplicate when later hitting bare `+`.
    - bare `+` (`+:...`) => switch to backend enumeration mode.
- **Dependencies**:
  - Glibc NSS core: `__nss_database_get`, `__nss_lookup_function`.
  - File parser include: `_nss_files_parse_grent` via `files-parse.c`.
  - File open helper: `__nss_files_fopen`.
  - Thread safety: `__libc_lock_*`.
- **Integration role**: This is the compat-layer adapter between traditional `/etc/group` compat syntax and dynamic NSS backends, ensuring legacy `+/-` semantics remain functional.
- **Risks / edge cases**:
  - Blacklist buffer allocation failures silently degrade filtering.
  - Uses VLAs (`char buf[len]`, `char buf[namelen+3]`) on stack.
  - ERANGE retry logic depends on `fgetpos/fsetpos` correctness and caller buffer growth.
  - Global state (`ext_ent`, function pointers) requires strict lock discipline.
- **Study notes**:
  - Repeated parser loop pattern (sentinel byte + rewind on overflow) is shared across compat modules.
  - `NSS_STATUS_RETURN` is treated specially as “parse/problematic entry, continue/convert”.

---

## `sources/base-system/glibc/nss/nss_compat/compat-initgroups.c`

- **Purpose**: Implements `_nss_compat_initgroups_dyn` to build supplementary group lists for a user, honoring `/etc/group` compat directives and blacklist semantics while leveraging backend acceleration when possible.
- **Important symbols/configuration**:
  - Backend hooks include `initgroups_dyn_impl` plus group lookup/enumeration APIs.
  - `ent_t` adds `need_endgrent` and `skip_initgroups_dyn` flags:
    - `skip_initgroups_dyn` triggers fallback to full `getgrent_r` walk.
    - `need_endgrent` tracks whether delegated backend enumeration needs closing.
  - Group accumulation helpers: `add_group`, `check_and_add_group`.
  - Main worker: `internal_getgrent_r` + `getgrent_next_nss`.
- **Dependencies**:
  - NSS dispatch + `files-parse.c` parser.
  - `scratch_buffer` for adaptive temporary buffer growth.
  - `realloc/malloc/free` for dynamic gid arrays.
- **Integration role**: Bridges fast backend-provided membership (`initgroups_dyn`) with compat blacklist/filter semantics that backend alone cannot fully enforce.
- **Risks / edge cases**:
  - If blacklist exists, code may need `getgrgid_r` per returned gid; expensive for large result sets.
  - Fallback path for split-groups/backend limits is complex; correctness depends on state flags.
  - Allocation failures generally return TRYAGAIN or silently skip additions.
- **Study notes**:
  - Good example of hybrid strategy: bulk backend fetch first, then correctness reconciliation with local compat rules.

---

## `sources/base-system/glibc/nss/nss_compat/compat-pwd.c`

- **Purpose**: Implements passwd compat NSS (`setpwent/getpwent/getpwnam/getpwuid`) with support for `+/-user` and `+/-@netgroup` directives in `/etc/passwd`.
- **Important symbols/configuration**:
  - State `ent_t` includes netgroup traversal state (`netgroup`, `first`, `netgrdata`), overlay passwd template (`pwd`), blacklist, file/backend mode.
  - Overlay helpers:
    - `copy_pwd_changes` applies field overrides from compat entries.
    - `pwd_need_buflen` computes extra space for overlaid strings.
  - Netgroup path: `getpwent_next_nss_netgr` uses internal netgroup iterators + `__nss_get_default_domain`.
  - Main exports: `_nss_compat_getpwent_r`, `_nss_compat_getpwnam_r`, `_nss_compat_getpwuid_r` (+ set/end).
- **Dependencies**:
  - NSS backend hooks for passwd DB.
  - Internal netgroup API (`netgroup.h`) and cached default domain helper (`nisdomain.h`).
  - Files parser `_nss_files_parse_pwent`.
- **Integration role**: Central compat implementation for account lookup; maps old NIS-style passwd inclusion/exclusion semantics onto modern NSS calls.
- **Risks / edge cases**:
  - Fixed temporary buffer (`char buf2[1024]`) in `-@netgroup` handling is explicitly marked `XXX`.
  - Multiple VLAs and many buffer-splitting operations increase subtle ERANGE/stack risks.
  - Field overlay logic depends on careful in-buffer layout; misuse can corrupt returned string pointers.
  - `internal_setpwent` resets `ent->netgroup` before checking it for cleanup, making that cleanup branch effectively unreachable there.
- **Study notes**:
  - Understand distinction between:
    - Full enumeration (`getpwent`) stateful mode transitions.
    - Direct lookups (`getpwnam/getpwuid`) that instantiate local `ent_t`.

---

## `sources/base-system/glibc/nss/nss_compat/compat-spwd.c`

- **Purpose**: Shadow equivalent of passwd compat logic (`setspent/getspent/getspnam`), including `+/-user` and `+/-@netgroup` processing for `/etc/shadow`.
- **Important symbols/configuration**:
  - Similar `ent_t` structure to passwd version, with `struct spwd pwd` overlay template.
  - Overlay helpers: `give_spwd_free`, `spwd_need_buflen`, `copy_spwd_changes`.
  - Key workers: `getspent_next_file`, `getspent_next_nss`, `getspent_next_nss_netgr`, `internal_getspnam_r`.
  - Exported NSS hooks: `_nss_compat_setspent`, `_nss_compat_getspent_r`, `_nss_compat_getspnam_r`, `_nss_compat_endspent`.
- **Dependencies**:
  - NSS shadow backend hooks (`setspent/getspent/getspnam/endspent`).
  - Netgroup internals and `__nss_get_default_domain`.
  - `_nss_files_parse_spent` parser.
- **Integration role**: Maintains compat semantics for sensitive shadow lookups so `/etc/shadow` compat directives work consistently with passwd/group behavior.
- **Risks / edge cases**:
  - Same fixed-size netgroup temp buffer (`1024`) + VLA usage risks as passwd module.
  - Complex status conversions (`RETURN`, `NOTFOUND`, `TRYAGAIN`) can be fragile under backend quirks.
  - `internal_setspent` has same pattern as passwd: resets `ent->netgroup` before conditional cleanup check.
- **Study notes**:
  - Compare line-by-line with `compat-pwd.c`; most patterns are mirrored but with shadow-specific field semantics (`sp_warn=-1`, `sp_flag=~0ul` sentinels).

---

## `sources/base-system/glibc/nss/nss_compat/nisdomain.c`

- **Purpose**: Provides cached retrieval of default NIS domain name for compat netgroup filtering.
- **Important symbols/configuration**:
  - Static cache: `domainname[MAXDOMAINNAMELEN]`.
  - Lock: `domainname_lock`.
  - API: `__nss_get_default_domain(char **outdomain)`.
  - Treats `"(none)"` specially as “unset domain” and returns `ENOENT`.
- **Dependencies**:
  - `getdomainname(2)`, `errno`, glibc lock primitives.
- **Integration role**: Shared utility used by compat passwd/shadow netgroup logic to validate domain-specific netgroup members.
- **Risks / edge cases**:
  - Global process-wide cache never refreshes after first successful read.
  - Behavior depends on platform `getdomainname` conventions (`"(none)"` hack).
- **Study notes**:
  - Simple but critical for avoiding cross-domain netgroup matches.

---

## `sources/base-system/glibc/nss/nss_compat/nisdomain.h`

- **Purpose**: Declares the internal helper for retrieving default NIS domain.
- **Important symbols/configuration**:
  - `extern int __nss_get_default_domain (char **outdomain);`
  - Contract: returns `0` on success, errno-style code on failure; `*outdomain` may be `NULL` when unset.
- **Dependencies**: Included by compat modules that need domain-aware netgroup filtering.
- **Integration role**: Thin interface boundary for `nisdomain.c`; keeps domain lookup implementation centralized.
- **Risks / edge cases**: Caller must handle both nonzero return and `outdomain == NULL`.
- **Study notes**:
  - Used in netgroup iteration loops; error handling there affects whether compat returns `UNAVAIL` vs continue behavior.

