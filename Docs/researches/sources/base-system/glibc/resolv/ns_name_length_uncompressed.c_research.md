# Research: sources/base-system/glibc/resolv/ns_name_length_uncompressed.c

Source group: `group-002556-194220c68670`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/resolv/Depend`
- **Purpose:** Declares subdir build dependencies.
- **Important symbols/config:** `nptl`, `htl` (thread-library related subcomponents).
- **Dependencies:** Ties resolver build/tests to thread runtime variants.
- **Integration role:** Ensures resolver async/threaded pieces are built with thread-layer prerequisites.
- **Risks / study notes:** Small file, but dependency drift here can silently break `getaddrinfo_a`/ANL behavior.

## `sources/base-system/glibc/resolv/Makefile`
- **Purpose:** Central build/test orchestration for resolver, `libresolv`, `libnss_dns`, and compatibility `libanl`.
- **Important symbols/config:** `routines`, `libresolv-routines`, `tests`, `tests-internal`, `xtests`, conditional blocks on `have-thread-library`, `build-shared`, `have-anl-library`.
- **Dependencies:** `../Makeconfig`, `../Rules`, locale generation, thread libs, `libdl`, malloc debug preload, NSS DNS module linkage to `libresolv`.
- **Integration role:** Defines which resolver APIs land in libc vs libresolv, test matrix, symbol-compat support libraries.
- **Risks / study notes:** Heavy conditionality; changing routine/test lists can alter ABI surface, thread-only behavior, and regression coverage.

## `sources/base-system/glibc/resolv/README`
- **Purpose:** Historical/architectural notes for glibc resolver (BIND-derived subset + glibc adaptations).
- **Important symbols/config:** Notes on `_res`, `res_*` vs `res_n*`, disabled `RES_DEBUG`, IPv6 nameserver support, hook caveats.
- **Dependencies:** Documents relationship to BIND 8 code and glibc thread model.
- **Integration role:** Clarifies design intent and compatibility constraints for legacy resolver APIs.
- **Risks / study notes:** Explicitly warns legacy interfaces remain thread-unsafe; useful when triaging bug reports around `_res` semantics.

## `sources/base-system/glibc/resolv/Versions`
- **Purpose:** ELF symbol version map for `libc`, `libresolv`, `libnss_dns`, `libanl`.
- **Important symbols/config:** Version nodes (`GLIBC_2.0`…`GLIBC_2.44`, `GLIBC_PRIVATE`), exported/compat symbols (`dn_*`, `ns_*`, `gai_*`, `res_*`).
- **Dependencies:** Consumed by linker/versioning machinery.
- **Integration role:** Preserves ABI across migration of APIs between DSOs (notably ANL and resolver symbols into libc).
- **Risks / study notes:** High ABI risk file; wrong node placement breaks old binaries or leaks internals.

## `sources/base-system/glibc/resolv/base64.c`
- **Purpose:** Base64 encode/decode used by resolver presentation/parsing helpers.
- **Important symbols/config:** `b64_ntop`, `b64_pton`, strict padding/state checks, subliminal-channel zero-bit check.
- **Dependencies:** `resolv.h`, `arpa/nameser.h`, libc string/ctype.
- **Integration role:** Used in DNS RR formatting/parsing paths (e.g., CERT-like data).
- **Risks / study notes:** Carefully bounded writes; decode accepts whitespace and validates trailing `=` rules.

## `sources/base-system/glibc/resolv/compat-gethnamaddr.c`
- **Purpose:** Obsolete libresolv host lookup compatibility implementation kept for ABI.
- **Important symbols/config:** `res_gethostbyname*`, `res_gethostbyaddr`, `_getht*`, static global buffers, `getanswer`, address sorting/mapping.
- **Dependencies:** `resolv_context`, internal DNS query helpers, `/etc/hosts`, `_res` sort list.
- **Integration role:** Exports legacy symbols even though modern glibc resolver paths don’t use this code.
- **Risks / study notes:** Non-reentrant static storage, explicitly unmaintained, and subtle legacy behavior (including AF handling quirks) makes it hazardous for new code.

## `sources/base-system/glibc/resolv/compat-hooks.c`
- **Purpose:** Compatibility wrappers for obsolete resolver send hooks.
- **Important symbols/config:** `res_send_setqhook`, `res_send_setrhook`, `SHLIB_COMPAT(libresolv, GLIBC_2_0, GLIBC_2_25)`.
- **Dependencies:** `_res` structure fields used as storage only.
- **Integration role:** Keeps old binaries linking against hook APIs.
- **Risks / study notes:** Hooks are effectively vestigial; compatibility-only surface.

## `sources/base-system/glibc/resolv/dn_comp.c`
- **Purpose:** Legacy `dn_comp` wrapper for DNS name compression.
- **Important symbols/config:** `___dn_comp` delegating to `__ns_name_compress`, symbol version bridging.
- **Dependencies:** `arpa/nameser.h`, resolver name-compression core.
- **Integration role:** Maintains historical API while routing to modern implementation.
- **Risks / study notes:** Mostly ABI glue; behavior changes come from `__ns_name_compress`.

## `sources/base-system/glibc/resolv/dn_expand.c`
- **Purpose:** Legacy compressed-name expansion wrapper.
- **Important symbols/config:** `___dn_expand` -> `__ns_name_uncompress`, special-case root `"."` to `""`.
- **Dependencies:** name uncompress core and shlib compat.
- **Integration role:** Common compatibility entrypoint used by parsing code.
- **Risks / study notes:** Root-label normalization difference is intentional and compatibility-sensitive.

## `sources/base-system/glibc/resolv/dn_skipname.c`
- **Purpose:** Legacy helper to skip compressed DNS name in wire message.
- **Important symbols/config:** `___dn_skipname` delegates to `__ns_name_skip`.
- **Dependencies:** nameser skip logic, compatibility symboling.
- **Integration role:** Used by RR parsing helpers and legacy callers.
- **Risks / study notes:** Error propagation relies on `__ns_name_skip` correctness.

## `sources/base-system/glibc/resolv/gai_cancel.c`
- **Purpose:** Implements async lookup cancellation API.
- **Important symbols/config:** `__gai_cancel`, mutex-protected queue removal, returns `EAI_CANCELED`/`EAI_NOTCANCELED`/`EAI_ALLDONE`.
- **Dependencies:** `gai_misc` queue internals, pthread mutex.
- **Integration role:** Part of GNU async `getaddrinfo_a` control plane.
- **Risks / study notes:** Correctness depends on queue state transitions under global lock.

## `sources/base-system/glibc/resolv/gai_error.c`
- **Purpose:** Returns status of an async GAI request.
- **Important symbols/config:** `__gai_error` returns `req->__return`.
- **Dependencies:** `struct gaicb` internal field conventions.
- **Integration role:** Lightweight poll API for `getaddrinfo_a`.
- **Risks / study notes:** Caller must manage request lifetime and synchronization.

## `sources/base-system/glibc/resolv/gai_misc.c`
- **Purpose:** Core async GAI scheduler: request pool, queue, worker-thread lifecycle.
- **Important symbols/config:** global pool/freelist, `requests` list, `nthreads`, `idle_thread_count`, `optim` defaults, `__gai_enqueue_request`, `__gai_remove_request`, `handle_requests`.
- **Dependencies:** pthread mutex/cond/thread APIs, `getaddrinfo`, notify helpers.
- **Integration role:** Execution engine behind `getaddrinfo_a`, `gai_cancel`, `gai_suspend`.
- **Risks / study notes:** Global mutable state + threading; cancellation and wakeup paths are key audit points.

## `sources/base-system/glibc/resolv/gai_misc.h`
- **Purpose:** Internal async GAI data structures and prototypes.
- **Important symbols/config:** `waitlist`, `requestlist`, `gaiinit`, `__gai_requests_mutex`, notify/enqueue/remove APIs.
- **Dependencies:** `netdb.h`, `signal.h`, pthread type availability via includes.
- **Integration role:** Contract between async GAI source files.
- **Risks / study notes:** Struct layout and field semantics are concurrency-critical.

## `sources/base-system/glibc/resolv/gai_notify.c`
- **Purpose:** Completion notification handling for async requests.
- **Important symbols/config:** `__gai_notify_only`, `__gai_notify`, `SIGEV_THREAD` wrapper allocation, `SIGEV_SIGNAL` path via `__gai_sigqueue`.
- **Dependencies:** pthread creation, waitlist counters, signal queue backend.
- **Integration role:** Bridges completed work to waiters/callbacks/signals.
- **Risks / study notes:** Lifetime handling is subtle (`sigev` copy, counter free-on-last completion).

## `sources/base-system/glibc/resolv/gai_sigqueue.c`
- **Purpose:** Stubbed signal-queue backend for async notifications.
- **Important symbols/config:** `__gai_sigqueue` sets `errno=ENOSYS`, returns `-1`.
- **Dependencies:** none beyond errno/signal types.
- **Integration role:** Placeholder when platform-specific implementation absent.
- **Risks / study notes:** `SIGEV_SIGNAL` notifications may be unavailable; callers see failure path.

## `sources/base-system/glibc/resolv/gai_suspend.c`
- **Purpose:** Wait API for async GAI requests (time64-aware).
- **Important symbols/config:** `___gai_suspend_time64`, waiter registration/removal, timeout conversion, cancel-state suppression, mapping to `EAI_*`.
- **Dependencies:** queue mutex, condition variable paths, time conversion helpers.
- **Integration role:** Blocking wait primitive for `getaddrinfo_a`.
- **Risks / study notes:** Complex cleanup on timeout/cancel; correctness depends on removing waitlist hooks reliably.

## `sources/base-system/glibc/resolv/getaddrinfo_a.c`
- **Purpose:** Batch async `getaddrinfo` enqueue API (`GAI_WAIT`/`GAI_NOWAIT`).
- **Important symbols/config:** `__getaddrinfo_a`, per-request queue entries, sync wait path, async sigevent waitlist allocation.
- **Dependencies:** `gai_misc` scheduler/notify internals, pthread mutex/cond.
- **Integration role:** Public GNU extension entrypoint over async GAI engine.
- **Risks / study notes:** Memory/cancellation/waitlist lifecycle is nontrivial; watch no-work and partial-enqueue behavior.

## `sources/base-system/glibc/resolv/herror.c`
- **Purpose:** Legacy host lookup error strings and printer.
- **Important symbols/config:** `h_errlist`, `h_nerr`, `herror`, `hstrerror`.
- **Dependencies:** i18n (`libintl`), non-canceling writev helper, global/thread `h_errno`.
- **Integration role:** Compatibility diagnostics for `gethostby*` era APIs.
- **Risks / study notes:** Legacy error model separate from `getaddrinfo` (`EAI_*`).

## `sources/base-system/glibc/resolv/inet_addr.c`
- **Purpose:** Legacy IPv4 textual parsing APIs (`inet_aton`, `inet_addr`) and strict helper.
- **Important symbols/config:** `inet_aton_end`, `__inet_aton_exact`, `__inet_aton_ignore_trailing`, supports C-style bases (octal/hex/decimal shorthand).
- **Dependencies:** strtoul internals, endian conversion, errno handling.
- **Integration role:** Compatibility networking parser used by old code/tests.
- **Risks / study notes:** Accepts legacy syntaxes and trailing-space semantics; can differ from strict modern parsers.

## `sources/base-system/glibc/resolv/inet_net_ntop.c`
- **Purpose:** Format IPv4 network numbers as CIDR strings.
- **Important symbols/config:** `inet_net_ntop`, `inet_net_ntop_ipv4`, `/bits` handling, `EMSGSIZE`/`EINVAL`.
- **Dependencies:** stdio formatting helpers.
- **Integration role:** libresolv utility API for network-number presentation.
- **Risks / study notes:** AF limited to IPv4; buffer sizing must account for suffix.

## `sources/base-system/glibc/resolv/inet_net_pton.c`
- **Purpose:** Parse IPv4 network specs (hex/dotted/CIDR) into binary + prefix length.
- **Important symbols/config:** `inet_net_pton`, `inet_net_pton_ipv4`, classful default mask fallback, `ENOENT` vs `EMSGSIZE`.
- **Dependencies:** ctype/stdlib utilities.
- **Integration role:** Complements `inet_net_ntop` for legacy network-number parsing.
- **Risks / study notes:** Supports legacy/classful behavior that may surprise modern CIDR-only expectations.

## `sources/base-system/glibc/resolv/inet_neta.c`
- **Purpose:** Format 32-bit network number to dotted textual form.
- **Important symbols/config:** `inet_neta`, emits non-zero octets, special `0.0.0.0`.
- **Dependencies:** stdio/string.
- **Integration role:** Legacy libresolv utility.
- **Risks / study notes:** Niche/legacy semantics, not equivalent to full address formatting in all contexts.

## `sources/base-system/glibc/resolv/inet_ntop.c`
- **Purpose:** IPv4/IPv6 binary-to-text conversion implementation.
- **Important symbols/config:** `__inet_ntop`, internal fast formatters (`put_uint8`, `put_uint16`), zero-run compression for IPv6, IPv4-mapped handling, `ENOSPC`.
- **Dependencies:** nameser constants, `_itoa` digits, endian conversions.
- **Integration role:** Core libc networking primitive used broadly.
- **Risks / study notes:** IPv6 canonicalization decisions (longest zero run) affect string stability expectations.

## `sources/base-system/glibc/resolv/inet_pton.c`
- **Purpose:** Thin wrapper for text-to-binary conversion using full-length parser.
- **Important symbols/config:** `__inet_pton` delegates to `__inet_pton_length(strlen(src))`.
- **Dependencies:** `resolv-internal` for length-aware parser symbol.
- **Integration role:** Public `inet_pton` entrypoint.
- **Risks / study notes:** Behavior mostly defined in `inet_pton_length.c`.

## `sources/base-system/glibc/resolv/inet_pton_length.c`
- **Purpose:** Length-aware IPv4/IPv6 parser core.
- **Important symbols/config:** `__inet_pton_length`, `inet_pton4`, `inet_pton6`, strict dotted-quad and RFC-style IPv6 parsing.
- **Dependencies:** nameser constants, ctype/mem utilities, errno for unsupported AF.
- **Integration role:** Parser backend for `inet_pton` and internal users needing bounded input.
- **Risks / study notes:** Strict parser (no octal/hex shorthand) intentionally diverges from `inet_aton`-style legacy.

## `sources/base-system/glibc/resolv/libanl-compat.c`
- **Purpose:** Occupies legacy `libanl` symbol versions with placeholder function.
- **Important symbols/config:** `__libanl_version_placeholder_1`, compat symbol alias to `__libanl_version_placeholder`.
- **Dependencies:** shlib compat infrastructure.
- **Integration role:** Prevents undesired weak version definitions during link.
- **Risks / study notes:** ABI plumbing; not functional runtime logic.

## `sources/base-system/glibc/resolv/mapv4v6addr.h`
- **Purpose:** Inline helper to map IPv4 bytes to IPv4-mapped IPv6 form.
- **Important symbols/config:** `map_v4v6_address` writes `::ffff:a.b.c.d`.
- **Dependencies:** `INADDRSZ`, `memcpy`, nameser includes.
- **Integration role:** Shared utility in legacy resolver paths.
- **Risks / study notes:** In-place assumptions matter; callers must provide ≥16-byte destination.

## `sources/base-system/glibc/resolv/netdb.h`
- **Purpose:** Public network DB and name-resolution API declarations.
- **Important symbols/config:** `h_errno` model, `hostent/servent/protoent/addrinfo/gaicb`, `EAI_*`, `AI_*`, `NI_*`, async GAI APIs.
- **Dependencies:** feature-test macros, socket types, GNU extension gates.
- **Integration role:** External contract consumed by applications and internal resolver code.
- **Risks / study notes:** Macro/feature gating impacts ABI/API visibility; changes are externally breaking.

## `sources/base-system/glibc/resolv/ns_date.c`
- **Purpose:** Parse DNS date string (`yyyymmddhhmmss`) to epoch seconds.
- **Important symbols/config:** `ns_datetosecs`, manual leap/year calculations, helper `datepart`.
- **Dependencies:** ctype/time/string.
- **Integration role:** libresolv utility for DNS text handling.
- **Risks / study notes:** 32-bit result and manual calendar math are legacy constraints; input strictly 14 digits.

## `sources/base-system/glibc/resolv/ns_makecanon.c`
- **Purpose:** Canonicalize domain names to trailing-dot absolute form.
- **Important symbols/config:** `__libc_ns_makecanon`, handles escaped dots/backslashes, `EMSGSIZE`.
- **Dependencies:** `strlen`, `strcpy`, errno.
- **Integration role:** Used by name comparison helpers.
- **Risks / study notes:** Escaping rules are subtle and directly affect equality logic.

## `sources/base-system/glibc/resolv/ns_name.c`
- **Purpose:** Binary DNS name utilities: lowercase conversion and compression-pointer rollback.
- **Important symbols/config:** `ns_name_ntol`, `ns_name_rollback`, `labellen`.
- **Dependencies:** nameser formats, ctype.
- **Integration role:** Support code for packing/compression workflows.
- **Risks / study notes:** Rejects compressed/extended labels in `ntol`; strict size checks.

## `sources/base-system/glibc/resolv/ns_name_compress.c`
- **Purpose:** Presentation name -> compressed wire-format helper.
- **Important symbols/config:** `___ns_name_compress` (`__ns_name_pton` + `__ns_name_pack`), symbol versioning.
- **Dependencies:** core name parse/pack functions.
- **Integration role:** Public and internal compression API bridge.
- **Risks / study notes:** Compression behavior depends on caller-managed pointer table.

## `sources/base-system/glibc/resolv/ns_name_length_uncompressed.c`
- **Purpose:** Compute/validate length of uncompressed wire-format name.
- **Important symbols/config:** `__ns_name_length_uncompressed`, rejects compression and malformed labels, enforces `NS_MAXCDNAME`.
- **Dependencies:** nameser constants, errno.
- **Integration role:** Used by lightweight RR cursor initialization.
- **Risks / study notes:** Designed for strict uncompressed question names; not general compressed-name parser.

## `sources/base-system/glibc/resolv/ns_name_ntop.c`
- **Purpose:** Uncompressed wire-format name -> presentation conversion.
- **Important symbols/config:** `___ns_name_ntop`, escaping rules for specials/non-printables, root as `"."`.
- **Dependencies:** nameser constants, errno.
- **Integration role:** Core renderer used by higher-level uncompress helpers.
- **Risks / study notes:** Buffer checks are pervasive; compression bytes are rejected.

## `sources/base-system/glibc/resolv/ns_name_pack.c`
- **Purpose:** Pack binary uncompressed name to possibly-compressed wire form.
- **Important symbols/config:** `___ns_name_pack`, `dn_find`, pointer-table updates/rollback on failure.
- **Dependencies:** nameser compression format, errno/string ops.
- **Integration role:** Central compression engine backing resolver query construction.
- **Risks / study notes:** Compression pointer logic is correctness-critical; malformed pointer tables can cause hard-to-debug failures.

## `sources/base-system/glibc/resolv/ns_name_pton.c`
- **Purpose:** Presentation string -> uncompressed binary DNS name.
- **Important symbols/config:** `___ns_name_pton`, escape and numeric `\DDD` handling, full/partial qualification return codes.
- **Dependencies:** nameser limits, errno.
- **Integration role:** Entry parser used by validation and compression paths.
- **Risks / study notes:** Strict label/domain length enforcement; escape parsing errors map to `EMSGSIZE`.

## `sources/base-system/glibc/resolv/ns_name_skip.c`
- **Purpose:** Advance pointer over possibly compressed wire-format name.
- **Important symbols/config:** `___ns_name_skip`, handles normal labels and one compression indirection hop.
- **Dependencies:** nameser compression flags.
- **Integration role:** Shared parser primitive used by RR walkers.
- **Risks / study notes:** Malformed packets are detected via bounds checks and `EMSGSIZE`.

## `sources/base-system/glibc/resolv/ns_name_uncompress.c`
- **Purpose:** Compressed wire name -> presentation string.
- **Important symbols/config:** `___ns_name_uncompress` (`__ns_name_unpack` + `__ns_name_ntop`).
- **Dependencies:** unpack and ntop helpers.
- **Integration role:** Common expansion function used by wrappers and parsers.
- **Risks / study notes:** Two-stage conversion means both unpack and print constraints apply.

## `sources/base-system/glibc/resolv/ns_name_unpack.c`
- **Purpose:** Decompress wire-format name into binary uncompressed label sequence.
- **Important symbols/config:** `___ns_name_unpack`, loop detection via `checked`, pointer-target bounds checks.
- **Dependencies:** nameser compression semantics, memcpy.
- **Integration role:** Core safety gate for parsing compressed DNS names.
- **Risks / study notes:** Critical for packet-hardening; detects compression loops/out-of-range pointers.

## `sources/base-system/glibc/resolv/ns_netint.c`
- **Purpose:** Network integer load/store helpers for DNS fields.
- **Important symbols/config:** `ns_get16`, `ns_get32`, `ns_put16`, `ns_put32`, hidden/alias symbols.
- **Dependencies:** nameser macros `NS_GET*`/`NS_PUT*`.
- **Integration role:** Shared endian-safe primitives across parser/formatter code.
- **Risks / study notes:** Small but foundational; misuse can corrupt protocol fields.

## `sources/base-system/glibc/resolv/ns_parse.c`
- **Purpose:** DNS message parsing into `ns_msg`/`ns_rr` structures.
- **Important symbols/config:** `_ns_flagdata`, `ns_initparse`, `ns_skiprr`, `ns_parserr`, section cursoring.
- **Dependencies:** `dn_skipname`, `__libc_dn_expand`, nameser constants.
- **Integration role:** Main structured packet parser used by resolver tooling.
- **Risks / study notes:** Section count/offset handling must stay strict to avoid overrun on malformed packets.

## `sources/base-system/glibc/resolv/ns_print.c`
- **Purpose:** Convert DNS RRs/messages to textual form.
- **Important symbols/config:** `ns_sprintrr`, `ns_sprintrrf`, large type-switch rendering logic, helpers `addname/addstr/addtab`.
- **Dependencies:** inet conversion helpers, TTL/base64/ns parsing utilities, name comparison/canonicalization helpers.
- **Integration role:** Diagnostic/output path for DNS records.
- **Risks / study notes:** Huge formatter with many RR-specific branches; good fuzz target for bounds/format regressions.

## `sources/base-system/glibc/resolv/ns_rr_cursor_init.c`
- **Purpose:** Initialize lightweight RR cursor over raw DNS response.
- **Important symbols/config:** `__ns_rr_cursor_init`, header/QDCOUNT validation (`==1`), question-skip via `__ns_name_length_uncompressed`.
- **Dependencies:** `ns_rr_cursor` struct and uncompressed-name length helper.
- **Integration role:** Fast-path parser for internal resolver logic not needing full `ns_msg`.
- **Risks / study notes:** Assumes single-question messages and uncompressed question name; stricter than full parser.

## `sources/base-system/glibc/resolv/ns_rr_cursor_next.c`
- **Purpose:** Iterate next RR from cursor without full textual decode.
- **Important symbols/config:** `__ns_rr_cursor_next`, owner `__ns_name_unpack`, packed metadata decode, `rdlength` bounds checks.
- **Dependencies:** cursor state from init, endian conversion.
- **Integration role:** Efficient RR walking primitive.
- **Risks / study notes:** On parse failure it zeroes output struct; callers should treat false as terminal/error.

## `sources/base-system/glibc/resolv/ns_samebinaryname.c`
- **Purpose:** Case-insensitive equality check for two binary uncompressed names.
- **Important symbols/config:** `__ns_samebinaryname`, ASCII-only case fold.
- **Dependencies:** none heavy.
- **Integration role:** Internal comparison helper for DNS name matching.
- **Risks / study notes:** Assumes valid binary label format; no structural validation beyond walk logic.

## `sources/base-system/glibc/resolv/ns_samedomain.c`
- **Purpose:** Domain ancestry checks (`ns_samedomain`, `ns_subdomain`).
- **Important symbols/config:** trailing-dot/escape-aware normalization logic.
- **Dependencies:** `__libc_ns_samename`, string/ctype behavior.
- **Integration role:** Used in RR/name relationship logic.
- **Risks / study notes:** Escaped-dot handling is nuanced; bugs here can cause policy-matching errors.

## `sources/base-system/glibc/resolv/ns_samename.c`
- **Purpose:** Canonicalized domain equality test.
- **Important symbols/config:** `__libc_ns_samename` uses `__libc_ns_makecanon` + `__strcasecmp`.
- **Dependencies:** canonicalizer and case-insensitive compare.
- **Integration role:** Core normalization-based comparator.
- **Risks / study notes:** Returns `-1` on canonicalization error, so callers must not treat non-1 as simple inequality.

## `sources/base-system/glibc/resolv/ns_ttl.c`
- **Purpose:** TTL formatting/parsing helpers.
- **Important symbols/config:** `ns_format_ttl`, `ns_parse_ttl`, unit suffix handling (`W/D/H/M/S`), lowercase normalization for compound values.
- **Dependencies:** stdio/ctype/string.
- **Integration role:** Text presentation and parsing in DNS tools/formatters.
- **Risks / study notes:** Parser allows unit chains; error signaling via `EINVAL` on malformed strings.

## `sources/base-system/glibc/resolv/nsap_addr.c`
- **Purpose:** NSAP textual/binary conversion utilities.
- **Important symbols/config:** `inet_nsap_addr`, `inet_nsap_ntoa`.
- **Dependencies:** ctype/nameser/resolv includes.
- **Integration role:** Legacy protocol support in libresolv.
- **Risks / study notes:** Niche API; strict hex parsing with separators support.

## `sources/base-system/glibc/resolv/nss_dns_functions.c`
- **Purpose:** Expose DNS NSS function table for module loader.
- **Important symbols/config:** `__nss_dns_functions`, fills `nss_module_functions` with `_nss_dns_*_r` pointers.
- **Dependencies:** NSS module ABI headers.
- **Integration role:** Bridge allowing dynamic NSS framework to call DNS backend entrypoints.
- **Risks / study notes:** Function table shape must stay in sync with NSS ABI expectations.

## `sources/base-system/glibc/resolv/res-close.c`
- **Purpose:** Resolver state/socket/resource teardown.
- **Important symbols/config:** `__res_iclose`, `res_nclose`, `__res_thread_freeres`, VC/per-NS sockets and detached config cleanup.
- **Dependencies:** resolver internal state structs, non-cancel close helpers, resolv config/context APIs.
- **Integration role:** Lifecycle cleanup for resolver contexts and per-thread `_res`.
- **Risks / study notes:** Resource leak and thread-exit hygiene hinge on these paths; option/state reset affects reinit semantics.

## `sources/base-system/glibc/resolv/res-name-checking.c`
- **Purpose:** Domain/host syntax validation predicates.
- **Important symbols/config:** `___res_hnok`, `___res_ownok`, `___res_mailok`, `___res_dnok`, binary helpers, printable ASCII gate.
- **Dependencies:** `__ns_name_pton` and nameser label encoding.
- **Integration role:** Input validation for resolver queries and DNS-name policy checks.
- **Risks / study notes:** Deliberately permits underscores for host-like names; behavior is compatibility-relevant and security-sensitive for name filtering.

