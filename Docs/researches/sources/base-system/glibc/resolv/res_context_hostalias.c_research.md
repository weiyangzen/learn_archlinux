# Research: sources/base-system/glibc/resolv/res_context_hostalias.c

Source group: `group-002557-517e80d43bab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/resolv/res-noaaaa.c`
- **Purpose:** Implements `RES_NOAAAA` behavior by translating outgoing AAAA queries to A queries, then rewriting response metadata back to look like AAAA.
- **Key symbols/config:** `__res_handle_no_aaaa`, `qtype_matches`, `RES_NOAAAA`, `T_AAAA/T_A`, `C_IN`.
- **Dependencies:** DNS wire parsing helpers (`__ns_name_unpack`, `__ns_name_skip`), send path (`__res_context_send`), resolver context options.
- **Integration role:** Hooked before normal send in query/send paths to preserve NXDOMAIN behavior while suppressing IPv6 data responses.
- **Risks/study notes:** Careful packet-shape checks reduce malformed-input issues; forcibly clears answer/authority/additional counts (turns positive A answers into NODATA-like AAAA response).

### FILE: `sources/base-system/glibc/resolv/res-putget.c`
- **Purpose:** Legacy marshal/unmarshal wrappers for 16/32-bit network-order DNS fields.
- **Key symbols/config:** `__putlong`, `__putshort`, `_getlong`, `_getshort`.
- **Dependencies:** `ns_put16/ns_put32/ns_get16/ns_get32` from nameser.
- **Integration role:** ABI-preserved compatibility helpers used by older resolver code/users.
- **Risks/study notes:** Very thin wrappers; main value is symbol continuity, not logic.

### FILE: `sources/base-system/glibc/resolv/res-state.c`
- **Purpose:** Returns thread-local resolver state pointer.
- **Key symbols/config:** `__res_state`, `__resp`.
- **Dependencies:** TLS setup from libc resolver internals.
- **Integration role:** Backing accessor for `_res` macro in public API.
- **Risks/study notes:** Minimal logic; correctness depends on TLS initialization in `res_libc.c`.

### FILE: `sources/base-system/glibc/resolv/res_context_hostalias.c`
- **Purpose:** Internal HOSTALIASES lookup implementation.
- **Key symbols/config:** `__res_context_hostalias`, `RES_NOALIASES`, `HOSTALIASES` env var.
- **Dependencies:** stdio/env APIs, `__libc_ns_samename` for canonical name comparison.
- **Integration role:** Used by search/query path to resolve single-label aliases before DNS lookups.
- **Risks/study notes:** Reads arbitrary file from env; simple parser, first-match semantics, bounded destination copy.

### FILE: `sources/base-system/glibc/resolv/res_data.c`
- **Purpose:** Provides `__res_close` in libresolv.
- **Key symbols/config:** `__res_close`, `_res.options & RES_INIT`, `__res_iclose`.
- **Dependencies:** global resolver state and socket-close helper.
- **Integration role:** Legacy public close entry point.
- **Risks/study notes:** Explicit `RES_INIT` guard prevents accidental close of fd 0 before initialization.

### FILE: `sources/base-system/glibc/resolv/res_debug.c`
- **Purpose:** Legacy resolver debug/pretty-print and DNS utility conversions.
- **Key symbols/config:** `fp_nquery`, `fp_query`, `p_type/p_class/p_rcode/p_option`, LOC converters (`loc_aton/loc_ntoa`), symbol tables (`__p_type_syms`, etc.).
- **Dependencies:** nameser parser/formatter APIs (`ns_initparse`, `ns_parserr`, `ns_sprintrr`), libc time/string/memory.
- **Integration role:** Supports diagnostic output (dig-style flags/sections) and legacy string<->enum helpers.
- **Risks/study notes:** Multiple static nonreentrant buffers; ABI-constrained symbol tables (incomplete type list by design); large legacy surface.

### FILE: `sources/base-system/glibc/resolv/res_enable_icmp.c`
- **Purpose:** Enables full ICMP error reporting on resolver UDP sockets.
- **Key symbols/config:** `__res_enable_icmp`, `IP_RECVERR`, `IPV6_RECVERR`.
- **Dependencies:** `setsockopt`, AF family constants.
- **Integration role:** Called during UDP socket setup in send path for better error detection.
- **Risks/study notes:** Returns `EAFNOSUPPORT` for non-IPv4/IPv6 families.

### FILE: `sources/base-system/glibc/resolv/res_get_nsaddr.c`
- **Purpose:** Returns effective nameserver socket address at index.
- **Key symbols/config:** `__res_get_nsaddr`, `statp->nsaddr_list`, `statp->_u._ext.nsaddrs`.
- **Dependencies:** resolver state layout and assertions.
- **Integration role:** Unifies IPv4-in-legacy-struct and extended/larger addresses access.
- **Risks/study notes:** Assumes caller bounds-checks `n`; distinguishes stale/updated user modifications.

### FILE: `sources/base-system/glibc/resolv/res_hconf.c`
- **Purpose:** Parses `/etc/host.conf` compatibility settings and env overrides; provides reorder/trim helpers.
- **Key symbols/config:** `_res_hconf_init`, `_res_hconf_reorder_addrs`, `_res_hconf_trim_domain(s)`, flags `HCONF_FLAG_MULTI/HCONF_FLAG_REORDER`.
- **Dependencies:** libc once/locks/atomics, interface ioctls (`SIOCGIFCONF/SIOCGIFNETMASK`), hostent mutation.
- **Integration role:** Secondary policy layer affecting host lookup behavior (address order, domain trimming).
- **Risks/study notes:** IPv4-only reorder logic; complex concurrency comments with acquire/release semantics; parser tolerates inline comments and reports malformed directives.

### FILE: `sources/base-system/glibc/resolv/res_hconf.h`
- **Purpose:** Declares host.conf-derived state and APIs.
- **Key symbols/config:** `struct hconf`, `TRIMDOMAINS_MAX`, `HCONF_FLAG_*`, `_res_hconf`.
- **Dependencies:** `netdb.h` for `hostent`.
- **Integration role:** Contract between parser/init code and lookup consumers.
- **Risks/study notes:** `initialized` retained for compatibility; comments require strict happens-before usage if read directly.

### FILE: `sources/base-system/glibc/resolv/res_hostalias.c`
- **Purpose:** Public legacy hostalias wrappers around context-based internal helper.
- **Key symbols/config:** `res_hostalias`, `hostalias`, `context_hostalias_common`.
- **Dependencies:** context acquisition/release (`__resolv_context_get*`, `__resolv_context_put`).
- **Integration role:** Bridges legacy API to modern context/resolver framework.
- **Risks/study notes:** `hostalias` uses static buffer (not thread-safe as value storage), though context handling is thread-aware.

### FILE: `sources/base-system/glibc/resolv/res_init.c`
- **Purpose:** Core resolver initialization and `resolv.conf` parsing/loading.
- **Key symbols/config:** `res_ninit`, `__res_vinit`, `__resolv_conf_load`, `res_setoptions`; options include `no-aaaa`, `strict-error`, `edns0`, etc.
- **Dependencies:** dynamic array skeletons, inet parsing, `resolv_conf` object APIs, host.conf init, file change detection.
- **Integration role:** Produces canonical `resolv_conf` and attaches it to `res_state`; central entry point for defaults + env (`LOCALDOMAIN`, `RES_OPTIONS`) + file.
- **Risks/study notes:** Mixed IPv4/IPv6 nameserver parsing (includes scope IDs); falls back to loopback NS if none found; clamps ndots/timeout/attempts to max constants.

### FILE: `sources/base-system/glibc/resolv/res_isourserver.c`
- **Purpose:** Legacy check whether a source address matches configured nameservers.
- **Key symbols/config:** `res_isourserver`, internal `res_ourserver_p`.
- **Dependencies:** `__res_get_nsaddr`, AF_INET/AF_INET6 comparisons, `in6addr_any`.
- **Integration role:** Compatibility utility for old resolver workflows.
- **Risks/study notes:** Uses port + address matching; accepts wildcard server address (`INADDR_ANY` / `in6addr_any`).

### FILE: `sources/base-system/glibc/resolv/res_libc.c`
- **Purpose:** libc-side resolver globals/init plumbing (vs libresolv side).
- **Key symbols/config:** `res_init`, global `_res`, TLS `__resp`, compat symbols.
- **Dependencies:** `__res_vinit`, `res_randomid`, `__res_iclose`, shlib compat macros.
- **Integration role:** Defines canonical resolver state storage and initialization semantics for libc consumers.
- **Risks/study notes:** Preserves legacy “pre-res_init field overrides” behavior partially; symbol-version complexity is high.

### FILE: `sources/base-system/glibc/resolv/res_mkquery.c`
- **Purpose:** Constructs DNS query packets (and optional EDNS OPT RR).
- **Key symbols/config:** `__res_context_mkquery`, `___res_nmkquery`, `___res_mkquery`, `__res_nopt`.
- **Dependencies:** name compression (`__ns_name_compress`), random query IDs (`random_bits`), context options (`RES_TRUSTAD`, DNSSEC/EDNS flags).
- **Integration role:** Query builder used by high-level query/search/send paths.
- **Risks/study notes:** Strict buffer checks; opcode support is intentionally narrow (`QUERY`, `NS_NOTIFY_OP`); preserves legacy ignored parameters in public signatures.

### FILE: `sources/base-system/glibc/resolv/res_nameinquery.c`
- **Purpose:** Tests whether a specific `(name,type,class)` exists in packet question section.
- **Key symbols/config:** `__libc_res_nameinquery`.
- **Dependencies:** DNS expand helper (`__libc_dn_expand`), section parsing macros.
- **Integration role:** Primitive used by packet-matching logic.
- **Risks/study notes:** Returns `-1` on malformed packet boundaries; strict parser.

### FILE: `sources/base-system/glibc/resolv/res_queriesmatch.c`
- **Purpose:** Compares whether two packets contain the same query set.
- **Key symbols/config:** `__libc_res_queriesmatch`.
- **Dependencies:** `__libc_res_nameinquery`, `__libc_dn_expand`, header/QDCOUNT parsing.
- **Integration role:** Response validation in UDP/TCP receive paths.
- **Risks/study notes:** Special-cases dynamic update opcode; malformed packets return `-1`.

### FILE: `sources/base-system/glibc/resolv/res_query.c`
- **Purpose:** High-level query/search/querydomain implementations (`res_query`, `res_search`, `res_n*` variants).
- **Key symbols/config:** `__res_context_query`, `__res_context_search`, `T_QUERY_A_AND_AAAA`, `RES_DNSRCH`, `RES_NOTLDQUERY`, `RES_NOAAAA`.
- **Dependencies:** query builder/sender, hostalias helper, context search list accessors, scratch buffer.
- **Integration role:** Main policy layer combining name qualification rules, dual-stack behavior, retries over search domains, and `h_errno` mapping.
- **Risks/study notes:** Complex error semantics (NO_DATA/HOST_NOT_FOUND/TRY_AGAIN/NO_RECOVERY); careful memory handling for reallocatable dual-response buffers.

### FILE: `sources/base-system/glibc/resolv/res_randomid.c`
- **Purpose:** Legacy resolver query ID generator.
- **Key symbols/config:** `res_randomid` (returns low 16 bits of `random_bits`).
- **Dependencies:** libc random bit source.
- **Integration role:** Backward-compatible ID generator used when needed by legacy init/query paths.
- **Risks/study notes:** Deliberately limited to 16-bit DNS ID space.

### FILE: `sources/base-system/glibc/resolv/res_send.c`
- **Purpose:** Core transport engine for sending DNS queries over UDP/TCP, retries, rotation, validation, truncation fallback.
- **Key symbols/config:** `__res_context_send`, `send_dg`, `send_vc`, `nameserver_offset`, `mask_ad_bit`, flags `RES_ROTATE/RES_USEVC/RES_SNGLKUP/RES_SNGLKUPREOP/RES_STRICTERR`.
- **Dependencies:** sockets/poll/ioctl/sendmmsg/readv, resolver state extensions, ICMP-enabling helper, query-match helpers.
- **Integration role:** Lowest-level I/O backend for all resolver queries.
- **Risks/study notes:** Highest complexity/risk file: mixed UDP/TCP state machines, dual-query interleaving, buffer realloc/truncation paths, historical compatibility behaviors, extensive timeout/retry edge cases.

### FILE: `sources/base-system/glibc/resolv/resolv-deprecated.c`
- **Purpose:** Forwards deprecated libresolv-exported APIs to libc implementations.
- **Key symbols/config:** `ns_makecanon`, `ns_samename`, `res_nameinquery`, `res_queriesmatch`.
- **Dependencies:** corresponding `__libc_*` internal functions.
- **Integration role:** ABI continuity while implementation lives in libc.
- **Risks/study notes:** Minimal logic; dependency inversion is intentional for symbol-version stability.

### FILE: `sources/base-system/glibc/resolv/resolv-internal.h`
- **Purpose:** Internal resolver interfaces/constants shared across glibc.
- **Key symbols/config:** private flags (`RES_F_*`), `UHEADER` unaligned header type, `RESOLV_EDNS_BUFFER_SIZE=1200`, internal function declarations.
- **Dependencies:** public resolver types + internal modules.
- **Integration role:** Glue header for resolver internals (`res_send`, `res_query`, context, no-aaaa, etc.).
- **Risks/study notes:** Central contract; mismatches here can break multiple translation units.

### FILE: `sources/base-system/glibc/resolv/resolv.h`
- **Purpose:** Public resolver API/ABI header.
- **Key symbols/config:** resolver options (`RES_*`), defaults, legacy/public prototypes, `_res` macro via `__res_state()`, deprecation annotations.
- **Dependencies:** nameser types, `res_state` struct, libc attribute macros.
- **Integration role:** External-facing interface for both old and current resolver entry points.
- **Risks/study notes:** Strong backward-compat burden; many deprecated APIs retained and macro-renamed symbols complicate maintenance.

### FILE: `sources/base-system/glibc/resolv/resolv_conf.c`
- **Purpose:** Manages extended resolver config objects independent of `struct __res_state`.
- **Key symbols/config:** `__resolv_conf_get_current/get/put/attach/detach`, cache with file-change detection, global indexed association (`INDEX_MAGIC`), refcounting.
- **Dependencies:** dynarray, locks/atomics, alloc_buffer, `file_change_detection`.
- **Integration role:** Provides immutable-ish configuration objects, sharing/caching across contexts while tolerating legacy `res_state` mutation.
- **Risks/study notes:** Concurrency + lifetime sensitive; index/free-list indirection defends against stale copied `res_state` structs.

### FILE: `sources/base-system/glibc/resolv/resolv_conf.h`
- **Purpose:** Declares extended resolver config object and management APIs.
- **Key symbols/config:** `struct resolv_conf` fields (nameservers/search/sort/options/retrans/retry/ndots), attach/detach/load/get functions.
- **Dependencies:** networking structs and `file_change_detection` forward-decls.
- **Integration role:** Interface between parser (`res_init`), context manager, and send/query layers.
- **Risks/study notes:** Object lifetime is explicit (`get`/`put`); misuse can leak or race.

### FILE: `sources/base-system/glibc/resolv/resolv_context.c`
- **Purpose:** Thread-local temporary resolver context allocation/reuse and init/reload orchestration.
- **Key symbols/config:** `__resolv_context_get*`, `__resolv_context_put`, TLS `current` chain, `maybe_init`.
- **Dependencies:** `resolv_conf` APIs, `_res`, `__res_vinit`, resolver close/put flows.
- **Integration role:** Central context wrapper used by most modern resolver entry points; enables per-thread resource cleanup and nested reuse.
- **Risks/study notes:** Subtle ownership rules (`__from_res`, refcount reuse); preserves errno/h_errno expectations in put/free path.

### FILE: `sources/base-system/glibc/resolv/resolv_context.h`
- **Purpose:** Defines `struct resolv_context` and helper accessors.
- **Key symbols/config:** context fields (`resp`, `conf`, refcount flags), inline accessors for search list/nameservers/sort entries.
- **Dependencies:** `res_state`, `resolv_conf`.
- **Integration role:** Shared API for resolver internals to consume config either from extended conf or fallback `res_state`.
- **Risks/study notes:** Accessors intentionally prefer `conf` when available; fallback paths preserve legacy behavior.

### FILE: `sources/base-system/glibc/resolv/tst-aton.c`
- **Purpose:** Regression/compat test for legacy `inet_aton` parsing behavior.
- **Key symbols/config:** table-driven `tests[]`, `do_test`.
- **Dependencies:** `inet_aton`, network byte-order conversion.
- **Integration role:** Locks down acceptance/rejection of unusual decimal/octal/hex and trailing-character forms.
- **Risks/study notes:** Encodes legacy quirks (e.g., permissive forms like `"256"` valid, whitespace/newline handling), useful when auditing parser changes.

