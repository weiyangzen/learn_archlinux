# Research: sources/base-system/systemd/src/basic/generate-statx-attribute-list.sh

Source group: `group-008582-dcbabb69d918`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/basic/fs-util.h`
- **Purpose:** central declarations for filesystem/path helpers used across `basic/` (readlink/chmod/chown/touch/symlink/open/rename/link/unlink helpers).
- **Key symbols/config:** `PTR_TO_MODE`/`MODE_TO_PTR` encode `mode_t` into pointers with `+1` offset; `SymlinkFlags`, `UnlinkDeallocateFlags`, `XOpenFlags`; `at_flags_normalize_{nofollow,follow}` normalize mutually exclusive `AT_SYMLINK_*` flags.
- **Dependencies:** `basic-forward.h`, `lock-util.h`; many APIs mirror `*at()` syscalls and hide portability/atomicity details.
- **Integration role:** common contract layer for higher-level components to do safe filesystem mutations with consistent errno behavior.
- **Risks/study notes:** pointer-mode encoding is subtle and relies on `MODE_INVALID`; flag normalization assumes callers do not set both follow/nofollow.

### `sources/base-system/systemd/src/basic/gcrypt-util.c`
- **Purpose:** runtime loading/init of libgcrypt so crypto support is optional at runtime.
- **Key symbols/config:** `dlopen_gcrypt()`, `initialize_libgcrypt(secmem)`; large `DLSYM_PROTOTYPE` table; `#if HAVE_GCRYPT` gates build-time support.
- **Dependencies:** `sd-dlopen.h`, `log.h`, libgcrypt control constants/functions via `sym_*`.
- **Integration role:** enables journald forward-sealing and other crypto users without hard-linking libgcrypt.
- **Risks/study notes:** global symbol pointers + static handle make init effectively process-global; repeated init is guarded by `GCRYCTL_INITIALIZATION_FINISHED_P`.

### `sources/base-system/systemd/src/basic/gcrypt-util.h`
- **Purpose:** exported interface and symbol declarations for dynamically loaded gcrypt functions.
- **Key symbols/config:** `dlopen_gcrypt()`, `initialize_libgcrypt()`, extern `sym_gcry_*`; `sym_gcry_md_putc` macro copied from gcrypt header for dlsym path.
- **Dependencies:** `gcrypt.h` and `dlfcn-util.h` only when `HAVE_GCRYPT`; stub `sym_gcry_md_close()` when disabled.
- **Integration role:** lets callers compile against one API regardless of whether gcrypt is compiled in.
- **Risks/study notes:** macro depends on gcrypt internal handle layout (`bufpos`, `bufsize`, `buf`), so version drift must be watched.

### `sources/base-system/systemd/src/basic/generate-af-list.sh`
- **Purpose:** generates list of `AF_*` address-family macros from system headers at build time.
- **Key symbols/config:** preprocess with `CC -E -dM -include sys/socket.h`; excludes `AF_UNSPEC`/`AF_MAX`; selects aliases mapping to `AF_`/`PF_`.
- **Dependencies:** shell, compiler preprocessor, `grep`, `awk`.
- **Integration role:** keeps enum/string tables synced to target toolchain/kernel headers.
- **Risks/study notes:** output is environment-dependent (cross-build headers change result set).

### `sources/base-system/systemd/src/basic/generate-arphrd-list.sh`
- **Purpose:** emits `ARPHRD_*` names for ARP hardware type tables.
- **Key symbols/config:** preprocess `linux/if_arp.h`; regex selects `#define ARPHRD_*`; strips `ARPHRD_` prefix.
- **Dependencies:** compiler preprocessor, `awk`, `sed`.
- **Integration role:** build-time source of canonical hardware-type identifiers.
- **Risks/study notes:** kernel header variance affects generated set.

### `sources/base-system/systemd/src/basic/generate-capability-list.sh`
- **Purpose:** emits Linux capability macro names.
- **Key symbols/config:** preprocess `linux/capability.h`; selects `CAP_[A-Z_]+`; excludes `CAP_LAST_CAP`.
- **Dependencies:** compiler preprocessor, `awk`, `grep`.
- **Integration role:** feeds capability name tables without hardcoding kernel-version-specific lists.
- **Risks/study notes:** generated list depends on kernel UAPI headers used during build.

### `sources/base-system/systemd/src/basic/generate-errno-list.sh`
- **Purpose:** emits `E*` errno symbols while filtering problematic aliases.
- **Key symbols/config:** excludes specific parisc aliases (`ECANCELLED`, `EREFUSED`, `EFSBADCRC`, `EFSCORRUPTED`) before `awk` extraction.
- **Dependencies:** compiler preprocessor, `grep`, `awk`.
- **Integration role:** stable errno list generation across architectures.
- **Risks/study notes:** alias filtering is architecture-informed; future alias additions may need updates.

### `sources/base-system/systemd/src/basic/generate-statx-attribute-list.sh`
- **Purpose:** emits `STATX_ATTR_*` attribute flags.
- **Key symbols/config:** preprocess `linux/stat.h`; regex for uppercase attribute macros.
- **Dependencies:** compiler preprocessor, `awk`.
- **Integration role:** keeps statx attribute string/enum handling synchronized with headers.
- **Risks/study notes:** header evolution changes output.

### `sources/base-system/systemd/src/basic/generate-statx-mask-list.sh`
- **Purpose:** emits `STATX_*` mask flags excluding aggregate/attr groups.
- **Key symbols/config:** filters out `STATX_BASIC_STATS`, `STATX_ALL`, and `STATX_ATTR_*`; then selects `STATX_*`.
- **Dependencies:** compiler preprocessor, `grep`, `awk`.
- **Integration role:** build-time mask symbol table generator.
- **Risks/study notes:** careful filtering avoids mixing attribute and mask namespaces.

### `sources/base-system/systemd/src/basic/glob-util.c`
- **Purpose:** hardened wrappers around `glob()` plus helper utilities.
- **Key symbols/config:** `safe_glob_full()`, `glob_first()`, `glob_extend()`, `glob_non_glob_prefix()`, `string_is_glob()`.
- **Dependencies:** libc `glob`, `dirent-util`, `strv`; non-glibc path uses `safe_glob_verify()` and filtering.
- **Integration role:** provides consistent glob behavior and error mapping (`-ENOENT`, `-ENOMEM`, `-EIO`) across libc variants.
- **Risks/study notes:** non-glibc path explicitly filters `.`/`..`-style segments; behavior differences across libc are intentional and important for callers.

### `sources/base-system/systemd/src/basic/glob-util.h`
- **Purpose:** API surface for safe globbing.
- **Key symbols/config:** `safe_glob[_full]`, `glob_first`, `glob_exists`, `glob_extend`, `glob_non_glob_prefix`, `string_is_glob`.
- **Dependencies:** `glob.h`, `basic-forward.h`.
- **Integration role:** shared utility header used by parsing/loading code that accepts glob patterns.
- **Risks/study notes:** comment notes `glob_first` result order is non-stable/system-dependent.

### `sources/base-system/systemd/src/basic/glyph-util.c`
- **Purpose:** terminal glyph rendering with ASCII fallback and UTF/emoji support.
- **Key symbols/config:** `emoji_enabled()` (cached, env/TERM/locale driven), `glyph_full()` static lookup table.
- **Dependencies:** env + locale helpers (`env-util.h`, `locale-util.h`).
- **Integration role:** unified output decoration for CLI tools/log views.
- **Risks/study notes:** cached decision is process-lifetime; runtime locale/TERM changes after first call won’t be reflected.

### `sources/base-system/systemd/src/basic/glyph-util.h`
- **Purpose:** glyph enum and convenience accessors.
- **Key symbols/config:** `Glyph` enum (`_GLYPH_FIRST_EMOJI` split), `glyph()`, `optional_glyph()`, check-mark helpers.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** compile-time symbol set for user-facing text UI code.
- **Risks/study notes:** enum/table index consistency with `glyph-util.c` is critical.

### `sources/base-system/systemd/src/basic/gunicode.c`
- **Purpose:** minimal UTF-8/unicode primitives (borrowed from GLib lineage).
- **Key symbols/config:** `utf8_prev_char()`, `unichar_iswide()` interval table + `bsearch`, `utf8_skip_data[256]`.
- **Dependencies:** stdlib + local header.
- **Integration role:** low-level character width and UTF-8 stepping support for output formatting.
- **Risks/study notes:** width table comment says last update Unicode 6.0, so modern emoji/width behavior may lag current Unicode standards.

### `sources/base-system/systemd/src/basic/gunicode.h`
- **Purpose:** declarations/macros for UTF-8 stepping and width checks.
- **Key symbols/config:** `utf8_next_char(p)` macro uses `utf8_skip_data`; `unichar_iswide()`.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** fast inline UTF-8 iteration helper used in text-processing paths.
- **Risks/study notes:** `utf8_next_char` assumes valid UTF-8; callers must validate beforehand.

### `sources/base-system/systemd/src/basic/hash-funcs.c`
- **Purpose:** canonical hash/compare implementations and `hash_ops` instances.
- **Key symbols/config:** string/path/trivial/`uint64_t`/`dev_t` hash+compare; many `DEFINE_HASH_OPS*` variants with destructor policies.
- **Dependencies:** `siphash24`, `path-util`, `strv`.
- **Integration role:** pluggable key semantics for `hashmap`/`set`.
- **Risks/study notes:** `path_hash_func()` intentionally normalizes duplicate/trailing slashes; must stay aligned with `path_compare()` semantics.

### `sources/base-system/systemd/src/basic/hash-funcs.h`
- **Purpose:** type-safe macro framework for defining `hash_ops`.
- **Key symbols/config:** `struct hash_ops`, `_DEFINE_HASH_OPS*` macro family, public extern ops declarations.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** shared contract between container structures (`hashmap`) and key-type-specific hashing logic.
- **Risks/study notes:** macro-heavy API enforces function signatures at compile time; misuse usually fails with complex compiler diagnostics.

### `sources/base-system/systemd/src/basic/hashmap.c`
- **Purpose:** full hashmap/set/ordered-hashmap implementation using open addressing + Robin Hood hashing + linear probing.
- **Key symbols/config:** direct vs indirect storage, DIB metadata (`DIB_RAW_*`), resize/rehash, ordered iteration links, iterated cache, mempool integration.
- **Dependencies:** `siphash24`, alloc/memory utils, mempool, iterator/set helpers, optional valgrind/debug hooks.
- **Integration role:** core container primitive used pervasively in systemd with deterministic semantics for ordered maps.
- **Risks/study notes:** complex invariants around backward-shift deletion, iterator safety during removals, and rehash logic; debug mode adds mutation guards helpful for auditing iterator misuse.

### `sources/base-system/systemd/src/basic/hashmap.h`
- **Purpose:** public API and typed wrappers for hashmap/set structures.
- **Key symbols/config:** typed constructors, CRUD, merge/move, iteration macros, sorted dumps, reserve/caching APIs.
- **Dependencies:** `hash-funcs.h`, `iterator.h`.
- **Integration role:** high-level consumers use this header while implementation remains runtime-polymorphic via `HashmapBase`.
- **Risks/study notes:** underscore-prefixed functions are internal polymorphic layer; user code should stick to typed wrappers/macros.

### `sources/base-system/systemd/src/basic/hexdecoct.c`
- **Purpose:** binary/text codec helpers for oct/dec/hex, base32hex, base64, plus hexdump.
- **Key symbols/config:** encode/decode char helpers; `unhexmem_full`/`unbase64mem_full` with whitespace tolerance and optional secure erase; `base64_append`; `hexdump`.
- **Dependencies:** string/memory/alloc helpers, stdio/ctype.
- **Integration role:** common serialization/parsing toolkit for IDs, binary blobs, diagnostics.
- **Risks/study notes:** many boundary checks and padding validations are security-relevant; secure mode relies on cleanup erase macros being honored by toolchain.

### `sources/base-system/systemd/src/basic/hexdecoct.h`
- **Purpose:** declarations for codec/hexdump utilities.
- **Key symbols/config:** `_full` variants exposing length/security knobs; convenience wrappers defaulting to `SIZE_MAX` and non-secure mode.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** shared interface for modules needing binary/text conversions.
- **Risks/study notes:** callers should prefer `_full` variants when handling secrets or bounded non-NUL input.

### `sources/base-system/systemd/src/basic/hmac.c`
- **Purpose:** internal fallback HMAC-SHA256 implementation.
- **Key symbols/config:** `hmac_sha256()` with RFC/FIPS-style inner/outer padding and key hashing for oversized keys.
- **Dependencies:** local `sha256` implementation, memory erase helpers.
- **Integration role:** crypto primitive where external OpenSSL linkage is undesirable.
- **Risks/study notes:** intentionally unoptimized; key material cleanup is explicitly attempted via `CLEANUP_ERASE`.

### `sources/base-system/systemd/src/basic/hmac.h`
- **Purpose:** API for fallback HMAC-SHA256.
- **Key symbols/config:** single `hmac_sha256()` declaration, caller-provided output buffer.
- **Dependencies:** `sha256.h`.
- **Integration role:** lightweight header for components requiring deterministic local HMAC.
- **Risks/study notes:** comment explicitly recommends preferring OpenSSL when available.

### `sources/base-system/systemd/src/basic/hostname-util.c`
- **Purpose:** hostname validation/cleanup, default hostname sourcing, machine spec/tag parsing helpers.
- **Key symbols/config:** `hostname_is_valid()`, `hostname_cleanup()`, `is_localhost()`, `split_user_at_host()`, `machine_tags_from_string()`, env-overridable `etc_*` paths.
- **Dependencies:** env/os-release parsing, string/strv utilities, user-name validation.
- **Integration role:** central hostname/machine token policy used by CLI and machine-management code.
- **Risks/study notes:** validation is intentionally stricter than full DNS; placeholders (`?`) and `.host` support are flag-controlled.

### `sources/base-system/systemd/src/basic/hostname-util.h`
- **Purpose:** public contract for hostname/machine tag utilities.
- **Key symbols/config:** `ValidHostnameFlags`, `LINUX_HOST_NAME_MAX`, synthetic hostname helpers (`_gateway`, `_outbound`, DNS stubs), `MACHINE_TAGS_MAX`.
- **Dependencies:** `strv.h`.
- **Integration role:** reusable validation logic across modules.
- **Risks/study notes:** Linux hostname max intentionally clamps POSIX `HOST_NAME_MAX` to 64 semantics.

### `sources/base-system/systemd/src/basic/in-addr-util.c`
- **Purpose:** comprehensive IPv4/IPv6 helpers for classification, parsing/formatting, prefix math, masking, and hashing.
- **Key symbols/config:** null/link-local/multicast/localhost checks; `in_addr_prefix_nth/random_prefix/range`; string conversion helpers with ifindex/port/server-name formatting; hash ops for address structs.
- **Dependencies:** inet APIs, endian/log/random/parse/siphash helpers.
- **Integration role:** foundational IP utility layer for network and resolver-adjacent code.
- **Risks/study notes:** prefix arithmetic includes many overflow checks; correctness around bit masks and host/network byte order is central. Review inline helpers in header together with this file for semantic consistency.

### `sources/base-system/systemd/src/basic/in-addr-util.h`
- **Purpose:** API/types/macros for address operations.
- **Key symbols/config:** `union in_addr_union`, `struct in_addr_data`, family-size helpers/macros, string conversion compound-literal helpers, hash ops externs.
- **Dependencies:** `<netinet/in.h>`, `basic-forward.h`.
- **Integration role:** common type/utility interface for family-generic address handling.
- **Risks/study notes:** inline `in_addr_data_is_set()` currently returns `in_addr_data_is_null(a)` (appears inverted vs name), worth targeted verification in callers/tests.

### `sources/base-system/systemd/src/basic/initrd-util.c`
- **Purpose:** detect whether process runs in initrd, with override hook.
- **Key symbols/config:** cached `saved_in_initrd`; `SYSTEMD_IN_INITRD` env override; fallback `access("/etc/initrd-release")`; `in_initrd_force()`.
- **Dependencies:** env parsing + logging.
- **Integration role:** boot-path behavior gating across early-boot components.
- **Risks/study notes:** cached result is sticky for process lifetime unless force-overridden.

### `sources/base-system/systemd/src/basic/initrd-util.h`
- **Purpose:** initrd detection API.
- **Key symbols/config:** `in_initrd()`, `in_initrd_force(bool)`.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** lightweight shared predicate for boot-stage conditionals.
- **Risks/study notes:** forcing value is global state, mainly for tests/special flows.

### `sources/base-system/systemd/src/basic/inotify-util.c`
- **Purpose:** safe iteration and helper wrappers for inotify.
- **Key symbols/config:** `inotify_event_next()` validates buffer layout before advancing; `inotify_add_watch_fd()` watches via `/proc/self/fd/*`; `inotify_add_watch_and_warn()` adds better diagnostics.
- **Dependencies:** fd/log/memory helpers, inotify syscalls.
- **Integration role:** prevents malformed-buffer misuse and centralizes watch error handling.
- **Risks/study notes:** iterator relies on trusted `size` from read result; incorrect caller size can suppress events or trigger warnings.

### `sources/base-system/systemd/src/basic/inotify-util.h`
- **Purpose:** inotify helper API + iteration macros.
- **Key symbols/config:** `INOTIFY_EVENT_MAX`, `union inotify_event_buffer`, `FOREACH_INOTIFY_EVENT*` macros.
- **Dependencies:** `<sys/inotify.h>`, `<syslog.h>`.
- **Integration role:** standard loop pattern for decoding read buffers.
- **Risks/study notes:** macro warns it evaluates args multiple times.

### `sources/base-system/systemd/src/basic/io-util.c`
- **Purpose:** robust blocking/nonblocking I/O loops, polling wrappers, and sparse writing.
- **Key symbols/config:** `flush_fd`, `loop_read`, `loop_write_full`, `ppoll_usec_full`, `fd_wait_for_event`, `sparse_write`; compile-time `POLL*==EPOLL*` assertions.
- **Dependencies:** poll/fcntl/read/write/time helpers, optional fiber operations.
- **Integration role:** centralizes EINTR/EAGAIN/timeout behavior and fiber-aware suspension semantics.
- **Risks/study notes:** behavior differs for fiber vs non-fiber paths; timeout semantics (`0`, finite, `USEC_INFINITY`) are intentional and should be preserved when modifying.

### `sources/base-system/systemd/src/basic/io-util.h`
- **Purpose:** API declarations and small file-size validity helpers.
- **Key symbols/config:** `EPOLL_POLL_COMMON_MASK`, read/write/poll APIs, `FILE_SIZE_VALID*` inline checks.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** shared low-level I/O contract.
- **Risks/study notes:** `FILE_SIZE_VALID` enforces kernel signed-size limit assumptions (2^63 boundary).

### `sources/base-system/systemd/src/basic/iovec-util.c`
- **Purpose:** utility operations on single `struct iovec` and iovec arrays.
- **Key symbols/config:** constants `iovec_nul_byte`/`iovec_empty`; size accumulation, incremental consumption, duplication, append, cleanup helpers.
- **Dependencies:** alloc/string utilities and fundamental iovec helpers.
- **Integration role:** supports safe buffer composition and transfer accounting in message-building paths.
- **Risks/study notes:** overflow handling returns sentinel (`SIZE_MAX`) in `iovec_total_size`; callers must check.

### `sources/base-system/systemd/src/basic/iovec-util.h`
- **Purpose:** declarations/macros for iovec convenience operations.
- **Key symbols/config:** `IOVEC_MAKE_STRING`, `CONST_IOVEC_MAKE_STRING`, `IOVEC_MAKE_BYTE`, compare/dup/append APIs.
- **Dependencies:** `<sys/uio.h>`, `../fundamental/iovec-util.h`.
- **Integration role:** shared iovec manipulation surface for serialization/logging/network code.
- **Risks/study notes:** macro-generated temporary iovecs are convenient but require attention to lifetime/ownership of `iov_base`.

### `sources/base-system/systemd/src/basic/iovec-wrapper.c`
- **Purpose:** dynamic container (`iovec_wrapper`) for arrays of iovecs with ownership-aware put/consume/extend operations.
- **Key symbols/config:** lifecycle (`iovw_done*`, `iovw_free*`), structural compare, append/merge/rebase, string-field helpers, `iovec_split`/`iovw_merge` (length-prefixed framing).
- **Dependencies:** alloc/string/unaligned utilities + iovec helpers.
- **Integration role:** ergonomic builder/parser for multi-field framed payloads.
- **Risks/study notes:** functions distinguish borrowed vs owned memory carefully; rollback paths in multi-append functions are critical for leak safety.

### `sources/base-system/systemd/src/basic/iovec-wrapper.h`
- **Purpose:** public API for `struct iovec_wrapper`.
- **Key symbols/config:** full/shortcut variants for put/consume/extend, replaceable string fields, concat/size/merge/split utilities, cleanup macros.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** higher-level modules use this as a typed mutable buffer list abstraction.
- **Risks/study notes:** `accept_zero` toggles whether zero-length records are preserved; this impacts framing behavior and should be chosen deliberately.

