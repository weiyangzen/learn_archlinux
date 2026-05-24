# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/sparse-endian.h

Source group: `group-004065-cdef2d90361a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/socket-util.c`
- **Purpose:** Low-level socket/address helpers (validation, parsing, AF_UNIX path handling, ancillary-data parsing, safer `recvmsg`, interface-name validation, bind helpers).
- **Important symbols/config:** `ifname_valid_char()`, `ifname_valid_full()`, `next_datagram_size_fd()`, `cmsg_find()`, `cmsg_find_and_copy_data()`, `sockaddr_un_set_path()`, `socket_bind_to_ifname()`, `socket_bind_to_ifindex()`, `socket_autobind()`, `recvmsg_safe()`, `connect_unix_path()`, `socket_address_parse_unix()`.
- **Dependencies:** kernel socket APIs (`recv`, `recvmsg`, `setsockopt`, `ioctl`, `bind`, `connect`), path/fd helpers (`openat`, `O_PATH`, `FORMAT_PROC_FD_PATH`), utility macros (`IN_SET`, `RET_NERRNO`, cleanup helpers), random (`random_u64`), parsing (`parse_ifindex`).
- **Integration role:** Core plumbing for higher-level NetworkManager/systemd-shared networking code; normalizes tricky AF_UNIX and control-message behavior.
- **Risks:**  
  - Large portions are `#if 0 /* NM_IGNORED */`; header exposes more APIs than this TU currently builds.  
  - AF_UNIX size semantics are subtle (abstract `@name` excludes trailing NUL in returned sockaddr length).  
  - `recvmsg_safe()` converts truncation to hard errors and closes received FDs; callers must expect this behavior.
- **Study notes:** Focus on AF_UNIX long-path workaround via `O_PATH` + `/proc/self/fd/*`, and why `next_datagram_size_fd()` prefers `recv(MSG_PEEK|MSG_TRUNC)` before `FIONREAD`.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/socket-util.h`
- **Purpose:** Public interface for socket/address helpers and typed socket abstractions.
- **Important symbols/config:** `union sockaddr_union`, `SocketAddress`, `SocketAddressBindIPv6Only`, `CMSG_FOREACH`, `CMSG_TYPED_DATA`, `CMSG_BUFFER_TYPE`, `UCRED_INVALID`, `SOMAXCONN_DELUXE`.
- **Dependencies:** Linux networking headers (`if_packet`, `netlink`, `vm_sockets`), endian helpers (`sparse-endian.h`), misc portability headers (`missing_*`).
- **Integration role:** Shared contract used by many modules for sockaddr handling, control messages, and socket option wrappers.
- **Risks:** API surface includes functions gated out in this fork (`NM_IGNORED` in `.c`), so linkage depends on which call sites are actually compiled.
- **Study notes:** The union deliberately over-allocates buffers (`un_buffer`, `ll_buffer`) to handle kernel edge-cases and sanitizer/alignment issues.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/sort-util.h`
- **Purpose:** Safer/type-aware wrappers around `bsearch`, `qsort`, and `qsort_r`.
- **Important symbols/config:** `comparison_userdata_fn_t`, `xbsearch_r()`, `typesafe_bsearch[_r]`, `typesafe_qsort[_r]`, `bsearch_safe_internal()`, `_qsort_safe()`, `cmp_int()`, `cmp_uint16()`.
- **Dependencies:** libc sort/search primitives, local macro/type-generic utilities.
- **Integration role:** Avoids repetitive casting/size bugs and avoids undefined behavior for `nmemb==0` with null base pointers.
- **Risks:** `qsort_r` ABI differs across libc families; this header assumes GNU-style signature.
- **Study notes:** `typesafe_*` macros enforce comparator prototypes at compile time, reducing silent mismatch errors.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/sparse-endian.h`
- **Purpose:** Endian-conversion layer with sparse-compatible bitwise types (`leXX_t`, `beXX_t`).
- **Important symbols/config:** `__sd_bitwise`, `__sd_force`, typed aliases, redefined `htobe*`/`be*toh`/`htole*`/`le*toh`.
- **Dependencies:** `<byteswap.h>`, `<endian.h>`, sparse (`__CHECKER__`).
- **Integration role:** Gives stronger type-safety for endianness-sensitive code without changing runtime behavior.
- **Risks:** Undef/redef of standard conversion macros can conflict with external assumptions if inclusion order is unusual.
- **Study notes:** On non-sparse builds, type tags collapse away; value is mainly static-analysis correctness.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/stat-util.c`
- **Purpose:** Stat/filesystem classification helpers and inode/filesystem identity checks.
- **Important symbols/config:** `verify_stat_at()`, `stat_verify_regular/directory/symlink/linked/device_node`, `is_dir*`, `is_symlink`, `is_fs_type*`, `proc_mounted()`, `stat_inode_same()`, `xstatfsat()`.
- **Dependencies:** `fstatat`, `fstatfs`, `statfs` magic constants (`PROC_SUPER_MAGIC`), fd/path wrappers (`xopenat`), utility macros.
- **Integration role:** Central validation layer for file type and fs-type checks used by higher-level configuration/state management.
- **Risks:**  
  - Boolean-like helpers return negative errno on failure and `0/1` for false/true; callers must not treat nonzero as always true.  
  - Many advanced helpers are compiled out with `NM_IGNORED`.
- **Study notes:** `verify_stat_at(..., verify=false)` pattern is important: it maps “matches?” into boolean while preserving syscall errors.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/stat-util.h`
- **Purpose:** Public stat/fs utility API and inline helpers/macros.
- **Important symbols/config:** `statfs_f_type_t`, `F_TYPE_EQUAL`, `stat_is_set()`, wrappers like `path_is_fs_type()`, `inode_same()`.
- **Dependencies:** stat/vfs headers, `fs-util.h`, `time-util.h`, hash/siphash interfaces.
- **Integration role:** Shared declarations for file verification, fs categorization, inode identity utilities.
- **Risks:** Declares functions currently behind `NM_IGNORED` in implementation; safe only if unused in this build.
- **Study notes:** `stat_is_set()` uses `st_dev!=0 && st_mode!=MODE_INVALID` as initialization sentinel; relevant for cached-struct logic.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/stdio-util.h`
- **Purpose:** Small stdio formatting safety helpers and varargs-advance macro.
- **Important symbols/config:** `snprintf_ok()`, `xsprintf`, `VA_FORMAT_ADVANCE`.
- **Dependencies:** `vsnprintf`, assertions, (conditionally) `parse_printf_format`.
- **Integration role:** Defensive formatting utility used to avoid silent truncation and to walk varargs in format-driven code.
- **Risks:** `VA_FORMAT_ADVANCE` depends on glibc-style format parser symbols; portability is limited.
- **Study notes:** `xsprintf` is assert-based; intended for fixed-size stack arrays that are guaranteed large enough.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/string-table.c`
- **Purpose:** Generic linear lookup of string-to-index tables.
- **Important symbols/config:** `string_table_lookup()`.
- **Dependencies:** `streq_ptr()` from string utilities.
- **Integration role:** Backend for enum↔string conversion macros defined in `string-table.h`.
- **Risks:** O(n) lookup; fine for small enum tables but not suitable for large dynamic maps.
- **Study notes:** Returns `-EINVAL` for null key and no-match; this convention is propagated by macro-generated converters.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/string-table.h`
- **Purpose:** Macro framework to generate enum/string conversion functions (with optional bool/numeric fallbacks).
- **Important symbols/config:** `DEFINE_STRING_TABLE_LOOKUP*`, `*_WITH_BOOLEAN`, `*_WITH_FALLBACK`, `DUMP_STRING_TABLE`.
- **Dependencies:** `parse_boolean()`, `safe_atou()`, `string_table_lookup()`, allocation (`strdup`, `asprintf`).
- **Integration role:** Standardized conversion pattern across the codebase for config parsing and pretty-printing.
- **Risks:** Macro-generated functions rely on `name##_table` shape and index validity; sparse tables require careful handling.
- **Study notes:** Fallback variants accept numeric strings, which broadens accepted input and can affect strictness expectations.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/string-util.c`
- **Purpose:** Core string manipulation primitives (case ops, replace, splitting helpers, safety checks, edit distance, etc.).
- **Important symbols/config:** `first_word`, `strprepend`, `strextendn`, `truncate_nl_full`, ASCII case/compare helpers, `string_has_cc`, `strreplace`, `strextend_with_separator_internal`, `strextendf_with_separator`, `split_pair`, `free_and_strdup*`, `make_cstring`, `version_is_valid*`, `strlevenshtein`, `strrstr_internal`, `str_common_prefix`.
- **Dependencies:** many local utility layers (`alloc`, `extract-word`, `utf8`, logging, path checks).
- **Integration role:** Foundational utility layer consumed by parsers, CLI-like formatting, config handling, and collection helpers (`strv`).
- **Risks:**  
  - Mixed ownership semantics (some APIs return newly allocated buffers, others mutate in place).  
  - Large `NM_IGNORED` blocks mean declared APIs in header may not be present in this build.
- **Study notes:** `make_cstring()` is key for validating sized buffers with optional/required trailing NUL policy.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/string-util.h`
- **Purpose:** Broad string utility API plus constants/macros for charset and common conversions.
- **Important symbols/config:** charset constants (`WHITESPACE`, `ALPHANUMERICAL`, etc.), `strjoin/strjoina`, `in_charset`, `char_is_cc`, `strdup_to`, `MakeCStringMode`, many `strv`-adjacent helpers.
- **Dependencies:** `alloc-util`, `macro`, UTF-8 helpers.
- **Integration role:** Ubiquitous header used across modules for both trivial and advanced string operations.
- **Risks:** API breadth is large; some declarations correspond to code excluded by `NM_IGNORED`, so consumers must align with build profile.
- **Study notes:** `const_generic` wrappers preserve constness in pointer-return helpers (`strstr_ptr`, `strrstr`, etc.).

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/strv.c`
- **Purpose:** Dynamic NULL-terminated string-vector (`char**`) utilities for search, copy, join/split, append/prepend, dedup, matching.
- **Important symbols/config:** find-family (`strv_find*`), `strv_copy_n`, `strv_length`, `strv_extend_strv[_consume]`, `strv_split_full`, `strv_split_newlines_full`, `strv_join_full`, push/consume/insert helpers, `strv_uniq`, `strv_remove`, `strv_fnmatch_full`, `strv_skip`, `strv_extend_n`.
- **Dependencies:** string utilities, extract-word parser, allocation helpers, `fnmatch`.
- **Integration role:** Common container primitive for config tokens, env-style entries, and argument lists.
- **Risks:**  
  - Frequent realloc patterns can be O(n²) if higher-level code ignores `_with_size` APIs.  
  - Ownership-transfer APIs (`_consume`) require strict caller discipline.
- **Study notes:** `strv_find_closest()` uses prefix first then Levenshtein (distance cutoff 5) for user-facing suggestion behavior.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/strv.h`
- **Purpose:** Public interface/macros for `strv` operations.
- **Important symbols/config:** `STRV_IGNORE`, `STRV_IFNOTNULL`, `STRV_FOREACH*`, `STR_IN_SET`/`STRCASE_IN_SET`, `strv_new`, `strv_split*`, `strv_join*`, hashmap integration helpers.
- **Dependencies:** `extract-word`, `hashmap`, `string-util`, alloc/macro utility headers.
- **Integration role:** Standard list abstraction used pervasively in parsing and internal data passing.
- **Risks:** Header declares some functions that are disabled in current `strv.c` via `NM_IGNORED`; link safety depends on call-site gating.
- **Study notes:** Macro toolkit is powerful but can obscure control flow; debugging often benefits from expanding macros mentally.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/strxcpyx.c`
- **Purpose:** Safe copy/concat primitives that always NUL-terminate (unless `size==0`) and track truncation.
- **Important symbols/config:** `strnpcpy_full`, `strpcpy_full`, `strpcpyf_full`, `strpcpyl_full`, `strnscpy_full`, `strscpy_full`, `strscpyl_full`.
- **Dependencies:** `mempcpy`, `vsnprintf`, stdarg.
- **Integration role:** Lightweight alternative to ad-hoc `snprintf`/`strncpy` patterns for robust bounded string assembly.
- **Risks:** Return value is “remaining size” (not bytes written), which is easy to misuse if caller expects `snprintf` semantics.
- **Study notes:** `size==0` is intentional noop behavior for loop-friendly accumulation.

### FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/strxcpyx.h`
- **Purpose:** API declarations and convenience wrappers for bounded copy/concat helpers.
- **Important symbols/config:** `_full` variants with `ret_truncated`, short wrappers (`strpcpy`, `strscpy`, `strscpyl`, `strpcpyf`), format/sentinel attributes.
- **Dependencies:** `macro.h` for attributes.
- **Integration role:** Exposes consistent string-building interface across low-level modules.
- **Risks:** Vararg sentinel APIs (`*_l_full`) require proper NULL termination of argument lists.
- **Study notes:** Prefer `_full` forms when truncation must be distinguished from exact fit.

