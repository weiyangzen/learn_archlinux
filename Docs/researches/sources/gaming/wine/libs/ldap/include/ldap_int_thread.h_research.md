# Research: sources/gaming/wine/libs/ldap/include/ldap_int_thread.h

Source group: `group-020160-e1af3908529a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/ldap/include/getopt-compat.h`
- **Purpose:** Compatibility shim for `getopt(3)` in OpenLDAP/Wine builds.
- **Important symbols/config:** Macro-renames `optarg/optind/opterr/optopt/getopt` to `lutil_*`; declares imported globals/functions via `LDAP_LUTIL_V/F`.
- **Dependencies:** `ldap_cdefs.h` for calling/export macros and C/C++ extern wrapping.
- **Integration role:** Prevents symbol clashes with libc or other `getopt` providers while keeping a predictable internal implementation.
- **Risks/study notes:** Macro renaming is global in translation units that include this header; include-order can change behavior unexpectedly.

## `sources/gaming/wine/libs/ldap/include/lber.h`
- **Purpose:** Core public BER/LBER API: BER tags/types, encoding/decoding, `BerElement`, `Sockbuf`, memory, and I/O abstraction.
- **Important symbols/config:** Tag/class macros (`LBER_CLASS_*`, `LBER_*`), option IDs (`LBER_OPT_*`), `BerValue`, `Sockbuf_IO`, `ber_get_*` / `ber_put_*`, flatten/init/flush APIs, memory APIs.
- **Dependencies:** `lber_types.h`, `string.h`, and import/export macros from `ldap_cdefs.h` (indirectly).
- **Integration role:** Foundation layer for LDAP protocol marshalling used by `ldap.h` and internal transport/security code.
- **Risks/study notes:** Many deprecated entry points remain; ownership semantics vary (`alloc`, `freeit`, in-place vs copied bervals); option IDs are shared ABI contracts.

## `sources/gaming/wine/libs/ldap/include/lber_pvt.h`
- **Purpose:** Private/internal LBER helpers not intended as stable external API.
- **Important symbols/config:** `LBER_ALIGNED_BUFFER`, `BerElementBuffer`, `Sockbuf_Buf`, internal buffer/log/memory `_x` functions, berval search/compare utility macros.
- **Dependencies:** `lber.h`; relies on libc functions like `memchr`, `strncasecmp`, and `lutil_memrchr`.
- **Integration role:** Supports internal alloc contexts, buffered sockbuf operations, and efficient berval/string handling.
- **Risks/study notes:** Private APIs may change; many macros do pointer arithmetic and assume valid `bv_len/bv_val`.

## `sources/gaming/wine/libs/ldap/include/lber_types.h`
- **Purpose:** Generated base type definitions for BER integers/tags/lengths/socket types.
- **Important symbols/config:** `ber_int_t`, `ber_tag_t` (`ULONG`), `ber_len_t` (`ULONG`), `ber_slen_t` (`LONG`), `ber_socket_t`.
- **Dependencies:** `windef.h`, `ldap_cdefs.h`.
- **Integration role:** Normalizes ABI-visible scalar types across the stack.
- **Risks/study notes:** Type widths are platform-bound (here Windows-style `LONG/ULONG`); serialization/size assumptions must match this config.

## `sources/gaming/wine/libs/ldap/include/ldap.h`
- **Purpose:** Main public LDAP client API header (protocol constants, controls/OIDs, structs, and operation functions).
- **Important symbols/config:** LDAP versions, options (`LDAP_OPT_*`), result/error codes, request/response tags, `LDAP`, `LDAPMessage`, `LDAPControl`, `LDAPMod`, URL/DN APIs, sync API, extensive `ldap_*` operation prototypes.
- **Dependencies:** `lber.h`, `ldap_features.h`.
- **Integration role:** Central contract for libldap consumers and higher-level LDAP operations.
- **Risks/study notes:** Large deprecated surface; many compile-time feature gates; duplicated macro blocks (e.g., substring tags repeated) increase maintenance risk; control/OID constants are interoperability-critical.

## `sources/gaming/wine/libs/ldap/include/ldap_avl.h`
- **Purpose:** Generic AVL/tree-AVL (threaded AVL) container interface.
- **Important symbols/config:** `Avlnode`, `TAvlnode`, callback typedefs (`AVL_CMP`, `AVL_APPLY`, etc.), insert/find/delete/free/apply APIs, traversal constants.
- **Dependencies:** `ldap_cdefs.h`.
- **Integration role:** Shared utility data structure for indexed internal lookups.
- **Risks/study notes:** Macro-heavy API with weak type safety; behavior depends on callback correctness and strict ordering guarantees.

## `sources/gaming/wine/libs/ldap/include/ldap_cdefs.h`
- **Purpose:** Cross-compiler/platform declaration and symbol-visibility macros.
- **Important symbols/config:** `LDAP_BEGIN_DECL/END_DECL`, `LDAP_P`, `LDAP_CONST`, `LDAP_GCCATTR`, and import/export macros (`LBER_F`, `LDAP_F`, `LDAP_LUTIL_F`, etc.).
- **Dependencies:** Compiler/platform predefines (`_WIN32`, GCC version, build macros).
- **Integration role:** Governs ABI linkage semantics for all headers in this set.
- **Risks/study notes:** Mis-set build flags (`LDAP_LIBS_DYNAMIC`, `SLAPD_IMPORT`, library-specific macros) can break variable imports/exports, especially on Windows.

## `sources/gaming/wine/libs/ldap/include/ldap_config.h`
- **Purpose:** Configure-generated install/path defaults.
- **Important symbols/config:** `LDAP_DIRSEP`, `LDAP_TMPDIR`, directory macros (`LDAP_BINDIR`, `LDAP_SYSCONFDIR`, etc.).
- **Dependencies:** Platform macros like `_WIN32`, `_P_tmpdir`.
- **Integration role:** Base path configuration consumed by defaults and tools.
- **Risks/study notes:** Most directory macros are empty in this generated file; downstream defaults may resolve to surprising paths if not overridden.

## `sources/gaming/wine/libs/ldap/include/ldap_defaults.h`
- **Purpose:** OpenLDAP runtime default filenames/locations and server defaults.
- **Important symbols/config:** `LDAP_CONF_FILE`, `LDAPI_SOCK`, `SLAPD_DEFAULT_*`, `LLOADD_DEFAULT_CONFIGFILE`, default limits and key DNs.
- **Dependencies:** `ldap_config.h`.
- **Integration role:** Canonical default values for config discovery and server behavior.
- **Risks/study notes:** Strongly depends on `ldap_config.h` path macros; empty/packaging-specific base dirs alter effective defaults.

## `sources/gaming/wine/libs/ldap/include/ldap_features.h`
- **Purpose:** Configure-generated API feature/version declarations.
- **Important symbols/config:** `LDAP_VENDOR_VERSION*`, `LDAP_API_FEATURE_X_OPENLDAP_REENTRANT`, `...THREAD_SAFE`.
- **Dependencies:** None besides preprocessor.
- **Integration role:** Compile-time feature signaling used by `ldap.h` and consumers.
- **Risks/study notes:** Placeholder-like version macros (`MAJOR 2`, `MINOR X`, `PATCH X`, `VERSION 000000`) indicate non-finalized/stubbed metadata; avoid assuming semantic version meaning.

## `sources/gaming/wine/libs/ldap/include/ldap_int_thread.h`
- **Purpose:** Internal low-level thread abstraction across pthread/GNU Pth/Solaris/NT/no-thread modes.
- **Important symbols/config:** Thread/mutex/cond/key typedefs per backend, init/destroy hooks, debug wrapper types, thread-pool startup/shutdown declarations.
- **Dependencies:** Backend headers chosen by `HAVE_*` macros (`pthread.h`, `windows.h`, etc.).
- **Integration role:** Portability substrate beneath `ldap_pvt_thread.h` and thread-aware internals.
- **Risks/study notes:** Branch-specific behavior diverges significantly; no-thread fallback uses dummy integer types; debug-wrap mode changes struct layout/contracts.

## `sources/gaming/wine/libs/ldap/include/ldap_log.h`
- **Purpose:** Logging/debug level definitions and macros for LDAP/LUTIL logging.
- **Important symbols/config:** `LDAP_LEVEL_*`, `LDAP_DEBUG_*`, `Log`/`Debug` macros, `lutil_debug()` declarations.
- **Dependencies:** `stdio.h`, `ldap_cdefs.h`, optional syslog/macros.
- **Integration role:** Unified logging facade used across libldap/liblber internals.
- **Risks/study notes:** Behavior is heavily compile-time gated (`LDAP_DEBUG`, `LDAP_SYSLOG`, `OLD_DEBUG`); logging may compile out entirely.

## `sources/gaming/wine/libs/ldap/include/ldap_pvt.h`
- **Purpose:** Private OpenLDAP utility/internal API (URL parsing, scope conversion, time/host helpers, SASL/TLS internals, filter encoding, MP arithmetic abstraction).
- **Important symbols/config:** `ldap_url_parse_ext`, scope conversions, time wrappers, SASL install/remove hooks, TLS private APIs, `LDAP_ASCII` class macros, MP type macros (`ldap_pvt_mp_t` family).
- **Dependencies:** `openldap.h`, `lber.h`, `lber_pvt.h`, optional Cyrus SASL/TLS/OpenSSL/GMP feature macros.
- **Integration role:** Internal glue layer joining protocol, transport, SASL/TLS, parsing, and utility subsystems.
- **Risks/study notes:** Not stable public API; lots of conditional compilation; ASCII-only classification macros intentionally avoid locale behavior.

## `sources/gaming/wine/libs/ldap/include/ldap_pvt_thread.h`
- **Purpose:** Higher-level portable thread API and thread-pool API used in OpenLDAP internals.
- **Important symbols/config:** `ldap_pvt_thread_*` wrappers, mutex/cond/rwlock/key APIs, pool lifecycle/submit/query/pause APIs, default thread stack size macro.
- **Dependencies:** `ldap_cdefs.h`, `ldap_int_thread.h`.
- **Integration role:** Main internal threading contract used by libldap/slapd-style code.
- **Risks/study notes:** API is broad and stateful; pool/key lifecycle misuse can leak or deadlock; compile-time stack size defaults may be nontrivial on constrained platforms.

## `sources/gaming/wine/libs/ldap/include/ldap_pvt_uc.h`
- **Purpose:** Internal Unicode/UTF-8 handling and normalization/comparison utilities.
- **Important symbols/config:** UTF-8 traversal/length macros, `ldap_ucs_to_utf8s`, normalization (`UTF8bvnormalize`, `UTF8bvnormcmp`), casefold/NFC flags.
- **Dependencies:** `lber.h`, `ac/bytes.h`.
- **Integration role:** Backend for schema/text matching and normalization-sensitive comparisons.
- **Risks/study notes:** Correctness depends on strict UTF-8 validity and normalization mode flags; macro shortcuts can hide boundary assumptions.

## `sources/gaming/wine/libs/ldap/include/ldap_queue.h`
- **Purpose:** Namespaced BSD-style queue/list macro suite (`LDAP_*`).
- **Important symbols/config:** SLIST/STAILQ/LIST/TAILQ/CIRCLEQ head/entry/insert/remove/iterate macros.
- **Dependencies:** Standard C macro environment; some macros rely on `offsetof`.
- **Integration role:** Generic intrusive container toolkit used across components without runtime library deps.
- **Risks/study notes:** Macro APIs can evaluate arguments multiple times and bypass type safety; caller must manage initialization and lifetimes carefully.

## `sources/gaming/wine/libs/ldap/include/ldap_schema.h`
- **Purpose:** Schema parse/serialize/free API for LDAP syntax, matching rules, attribute types, object classes, and related structures.
- **Important symbols/config:** `LDAPSyntax`, `LDAPAttributeType`, `LDAPObjectClass`, parse flags (`LDAP_SCHEMA_ALLOW_*`), error codes (`LDAP_SCHERR_*`), `*_2str/_2bv` and `str2*` APIs.
- **Dependencies:** `ldap_cdefs.h`; relies on berval types via function signatures.
- **Integration role:** Shared schema text processing for client/server tooling.
- **Risks/study notes:** Liberal parse flags can accept non-strict schema; memory ownership follows dedicated free functions and must be respected.

## `sources/gaming/wine/libs/ldap/include/ldap_utf8.h`
- **Purpose:** Public UTF-8 conversion helpers for UCS-4, wide-char, and multibyte conversions.
- **Important symbols/config:** `ldap_x_utf8_to_ucs4`, `ldap_x_ucs4_to_utf8`, wide/multibyte conversion APIs, `LDAP_MAX_UTF8_LEN`.
- **Dependencies:** `lber_types.h` and C wide-char types.
- **Integration role:** Public-facing text conversion utilities for platform/locale bridging.
- **Risks/study notes:** `LDAP_MAX_UTF8_LEN` depends on `sizeof(wchar_t)`; behavior varies between Windows/Unix style wide-char widths.

## `sources/gaming/wine/libs/ldap/include/ldif.h`
- **Purpose:** LDIF parsing/formatting/file-record I/O utilities.
- **Important symbols/config:** line-width/base64 sizing macros, `ldif_parse_line*`, `ldif_open/read_record`, `ldif_put*`, `ldif_is_not_printable`, `LDIFFP`.
- **Dependencies:** `ldap_cdefs.h`, `ber_len_t` types via included headers.
- **Integration role:** Conversion boundary between textual LDIF and LDAP operation/value structures.
- **Risks/study notes:** Size/wrap math and base64 handling are sensitive for large values; URL fetch helpers add external-input exposure.

## `sources/gaming/wine/libs/ldap/include/lutil.h`
- **Purpose:** Broad utility API: base64, entropy, password schemes, time utilities, parsing, UUID, socket pair, string/memory helpers.
- **Important symbols/config:** `lutil_b64_ntop/pton`, password APIs (`lutil_passwd_*`), `lutil_tm`/`lutil_timet`, numeric parsers (`lutil_ato*`), UUID/time helpers.
- **Dependencies:** `ldap_cdefs.h`, `lber_types.h`, `ac/socket.h`, plus many optional platform features.
- **Integration role:** Shared utility layer used by LBER/LDAP internals and tools.
- **Risks/study notes:** Security-sensitive password/entropy flows are compile-time feature dependent; callback registration and scheme handling require strict caller discipline.

## `sources/gaming/wine/libs/ldap/include/lutil_lockf.h`
- **Purpose:** Portable wrappers for file lock/unlock operations.
- **Important symbols/config:** `lutil_lockf(int fd)`, `lutil_unlockf(int fd)`.
- **Dependencies:** `LDAP_BEGIN_DECL` / `LDAP_LUTIL_F` infrastructure.
- **Integration role:** Abstracts exclusive lock semantics for cross-platform callers.
- **Risks/study notes:** Lock semantics vary by OS/filesystem (advisory vs other behavior); blocking behavior is explicit.

## `sources/gaming/wine/libs/ldap/include/openldap.h`
- **Purpose:** OpenLDAP-specific public extensions beyond generic `ldap.h`.
- **Important symbols/config:** protocol constants (`LDAP_PROTO_TCP/UDP/IPC/EXT`), `ldap_init_fd`.
- **Dependencies:** `ldap.h`.
- **Integration role:** Allows creating LDAP handles from existing FDs and non-default transport wiring.
- **Risks/study notes:** Caller must align `fd/proto/url` consistently; misuse can produce subtle connection-state issues.

## `sources/gaming/wine/libs/ldap/include/portable.h`
- **Purpose:** Large configure-generated portability matrix controlling feature detection, platform capabilities, and build-time behavior.
- **Important symbols/config:** `HAVE_*` macros, thread/TLS/SASL toggles, type sizes, package/version macros, Windows-specific settings, and final common includes.
- **Dependencies:** Autoconf output plus local `ac/*` headers, `ldap_cdefs.h`, `ldap_features.h`.
- **Integration role:** Global compile-time contract that drives conditional code paths across the entire LDAP stack.
- **Risks/study notes:** This snapshot is Windows-cross oriented (`CROSS_COMPILING 1`, many Unix features off); stale/mismatched generated headers are a major source of subtle runtime/ABI bugs.

## `sources/gaming/wine/libs/ldap/include/sasl.h`
- **Purpose:** Wine-provided minimal compatible Cyrus-SASL header.
- **Important symbols/config:** SASL status codes, security flags/properties structs, callback/interact structs, core client encode/decode/init function prototypes.
- **Dependencies:** None beyond standard C types.
- **Integration role:** Compatibility shim so LDAP/SASL-dependent code can compile without full upstream SASL headers.
- **Risks/study notes:** Declared as minimal; potential API/ABI gaps versus real Cyrus SASL must be assumed and validated at link/runtime.

