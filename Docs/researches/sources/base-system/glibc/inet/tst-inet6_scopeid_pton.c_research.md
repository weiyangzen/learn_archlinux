# Research: sources/base-system/glibc/inet/tst-inet6_scopeid_pton.c

Source group: `group-002343-781e36af68a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/inet/Makefile`
- **Purpose:** Build/install/test orchestration for glibc `inet` subdir.
- **Important symbols/config:** `headers`, `routines`, `tests`, `tests-static`, `tests-internal`, `install-others=$(inst_sysconfdir)/rpc`; conditional flags for thread builds, static NSS, clang test quirks, and locale generation (`en_US.UTF-8`, `en_US.ISO-8859-1`).
- **Dependencies:** glibc top-level `Makeconfig`, `Rules`, `gen-locales.mk`; runtime test env via `LD_LIBRARY_PATH`.
- **Integration role:** Declares exported networking pieces and their tests; installs `etc.rpc` into sysconf.
- **Risks/study notes:** Static/internal test linkage signals hidden/internal API coverage; conditional CFLAGS can hide warnings/aliasing issues if missed on non-default toolchains.

## FILE: `sources/base-system/glibc/inet/Versions`
- **Purpose:** Symbol version script for `libc` inet exports.
- **Important symbols/config:** Version buckets `GLIBC_2.0`..`GLIBC_2.5`, plus `GLIBC_PRIVATE` for internal-only (`__inet6_scopeid_pton`, IDNA helpers).
- **Dependencies:** Linker symbol versioning; ABI policy.
- **Integration role:** Enforces ABI compatibility and historic symbol visibility.
- **Risks/study notes:** Any symbol move/removal is ABI-breaking; `GLIBC_PRIVATE` use outside libc components is fragile.

## FILE: `sources/base-system/glibc/inet/bindresvport.c`
- **Purpose:** Bind socket to privileged reserved port range.
- **Important symbols/config:** Port scan logic across `STARTPORT=600..ENDPORT=IPPORT_RESERVED-1`, fallback to `LOWPORT=512`; global static `port/startport` protected by `__libc_lock`.
- **Dependencies:** `__bind`, `__getpid`, `htons`, libc lock infra.
- **Integration role:** Legacy RPC/r-command helper for reserved-port semantics.
- **Risks/study notes:** Shared static state means global contention; reserved-port behavior is legacy/security-sensitive and environment-dependent.

## FILE: `sources/base-system/glibc/inet/bug-if1.c`
- **Purpose:** Regression test for `if_indextoname(0)` behavior.
- **Important symbols/config:** Expects NULL and `errno==ENXIO` per RFC 3493 invalid index rule.
- **Dependencies:** `net/if.h`, glibc test skeleton.
- **Integration role:** Guards API error contract.
- **Risks/study notes:** Platform stubs returning `ENOSYS` would fail unless test gated by implementation.

## FILE: `sources/base-system/glibc/inet/check_native.c`
- **Purpose:** Generic stub for determining interface “native transport” relation.
- **Important symbols/config:** `__check_native` currently empty.
- **Dependencies:** `ifaddrs.h`, hidden symbol visibility.
- **Integration role:** Architecture/OS override hook; generic fallback does nothing.
- **Risks/study notes:** Callers must tolerate no-op semantics on generic builds.

## FILE: `sources/base-system/glibc/inet/check_pf.c`
- **Purpose:** Generic protocol-family presence detection using interface list.
- **Important symbols/config:** `__check_pf` sets `seen_ipv4/seen_ipv6`; no `in6addrinfo` details (`*in6ai=NULL`).
- **Dependencies:** `__getifaddrs`, `__freeifaddrs`, `PF_INET/PF_INET6`.
- **Integration role:** Resolver/network stack heuristic input.
- **Risks/study notes:** Iterates `runp->ifa_addr->sa_family` without null check on `ifa_addr`; assumes provider never returns null addresses.

## FILE: `sources/base-system/glibc/inet/deadline.c`
- **Purpose:** Internal timeout/deadline math (`timeval`↔absolute deadline↔poll ms).
- **Important symbols/config:** `__deadline_current_time`, `__deadline_from_timeval`, `__deadline_to_ms`, infinite sentinel `{tv_sec=-1,tv_nsec=-1}`.
- **Dependencies:** `__clock_gettime64`, `net-internal.h`, overflow-safe arithmetic.
- **Integration role:** Shared utility for robust timeout handling in networking/RPC code.
- **Risks/study notes:** Correctness hinges on overflow guards and rounding-up semantics; extensive test coverage in `tst-deadline.c`.

## FILE: `sources/base-system/glibc/inet/etc.rpc`
- **Purpose:** RPC program-number database file.
- **Important symbols/config:** Name↔program mappings (e.g., `portmapper 100000`).
- **Dependencies:** Installed to `$(inst_sysconfdir)/rpc`.
- **Integration role:** Runtime data for RPC name resolution helpers.
- **Risks/study notes:** Static legacy dataset; stale/unused entries are possible but retained for compatibility.

## FILE: `sources/base-system/glibc/inet/ether_aton.c`
- **Purpose:** Non-reentrant MAC string parser wrapper.
- **Important symbols/config:** Static result buffer; delegates to `ether_aton_r`.
- **Dependencies:** `netinet/ether.h`.
- **Integration role:** Historic API convenience.
- **Risks/study notes:** Not thread-safe/reentrant due to static storage.

## FILE: `sources/base-system/glibc/inet/ether_aton_r.c`
- **Purpose:** Reentrant parser of colon-separated Ethernet addresses.
- **Important symbols/config:** Parses 6 octets, supports 1–2 hex digits per octet.
- **Dependencies:** `<ctype.h>`, `ether_addr` layout.
- **Integration role:** Core implementation used by `ether_aton`.
- **Risks/study notes:** Permissive formatting can accept shortened octets; returns NULL on strict delimiter errors.

## FILE: `sources/base-system/glibc/inet/ether_line.c`
- **Purpose:** Parse `<ether-addr> <hostname>` line.
- **Important symbols/config:** Returns `0` success, `-1` failure; extracts hostname token.
- **Dependencies:** Ctype/string parsing helpers.
- **Integration role:** Supports `/etc/ethers` style parsing.
- **Risks/study notes:** No hostname buffer length parameter; explicit comment notes overflow risk.

## FILE: `sources/base-system/glibc/inet/ether_ntoa.c`
- **Purpose:** Non-reentrant MAC formatter wrapper.
- **Important symbols/config:** Static `char asc[18]`; calls `ether_ntoa_r`.
- **Dependencies:** `netinet/ether.h`.
- **Integration role:** Legacy convenience API.
- **Risks/study notes:** Static buffer makes it thread-unsafe.

## FILE: `sources/base-system/glibc/inet/ether_ntoa_r.c`
- **Purpose:** Reentrant Ethernet address formatter.
- **Important symbols/config:** `sprintf("%x:%x:%x:%x:%x:%x", ...)`.
- **Dependencies:** stdio, `ether_addr`.
- **Integration role:** Core formatter used by `ether_ntoa`.
- **Risks/study notes:** Outputs non-zero-padded hex (e.g., `0:c0:...`), matching historical behavior.

## FILE: `sources/base-system/glibc/inet/getipv4sourcefilter.c`
- **Purpose:** Stub for IPv4 multicast source filter getter.
- **Important symbols/config:** Always `ENOSYS`, `-1`; `stub_warning`.
- **Dependencies:** `netinet/in.h`.
- **Integration role:** ABI presence without implementation on generic platforms.
- **Risks/study notes:** Callers must handle unimplemented feature path.

## FILE: `sources/base-system/glibc/inet/getsourcefilter.c`
- **Purpose:** Stub for protocol-agnostic source filter getter.
- **Important symbols/config:** Always `ENOSYS`, `-1`; `stub_warning`.
- **Dependencies:** socket types and `netinet/in.h`.
- **Integration role:** ABI-compatible placeholder.
- **Risks/study notes:** Same feature-gap caveat as above.

## FILE: `sources/base-system/glibc/inet/herrno-loc.c`
- **Purpose:** Return pointer to resolver error variable.
- **Important symbols/config:** `__h_errno_location` returns `&h_errno`.
- **Dependencies:** TLS support plumbing.
- **Integration role:** Internal/public mechanism for per-thread `h_errno`.
- **Risks/study notes:** Depends on correct TLS aliasing from `herrno.c`.

## FILE: `sources/base-system/glibc/inet/herrno.c`
- **Purpose:** Define thread-local storage backing for `h_errno`.
- **Important symbols/config:** `__thread int __h_errno`; hidden alias `__libc_h_errno`.
- **Dependencies:** TLS model, `<netdb.h>`.
- **Integration role:** Resolver state isolation per thread.
- **Risks/study notes:** ABI-visible TLS symbol behavior must stay stable.

## FILE: `sources/base-system/glibc/inet/htonl.c`
- **Purpose:** Host/network byte-order conversion for 32-bit.
- **Important symbols/config:** Endianness branches; `weak_alias (htonl, ntohl)`.
- **Dependencies:** `BYTE_ORDER`, `__bswap_32`.
- **Integration role:** Fundamental networking primitive.
- **Risks/study notes:** Compile-time endian assumptions must match target ABI.

## FILE: `sources/base-system/glibc/inet/htons.c`
- **Purpose:** Host/network byte-order conversion for 16-bit.
- **Important symbols/config:** Endianness branches; `weak_alias (htons, ntohs)`.
- **Dependencies:** `BYTE_ORDER`, `__bswap_16`.
- **Integration role:** Fundamental networking primitive.
- **Risks/study notes:** Same endian correctness constraints as `htonl.c`.

## FILE: `sources/base-system/glibc/inet/htontest.c`
- **Purpose:** Runtime endian conversion test for hton*/ntoh*.
- **Important symbols/config:** Macro-driven expectations differ for big/little endian.
- **Dependencies:** `<endian.h>`, inet conversion funcs.
- **Integration role:** Ensures API and macro/function invocation variants behave consistently.
- **Risks/study notes:** Good sanity check for macro wrappers and symbol aliases.

## FILE: `sources/base-system/glibc/inet/idna.c`
- **Purpose:** IDNA encode/decode wrappers via dynamically loaded `libidn2`.
- **Important symbols/config:** `LIBIDN2_SONAME`/`LIBIDN2_VERSION`, lazy `allocate_once`, pointer mangling, `__idna_to_dns_encoding`, `__idna_from_dns_encoding`.
- **Dependencies:** `dlopen/dlvsym`, `libidn2` ABI functions, `__idna_name_classify`.
- **Integration role:** Enables IDN processing in resolver stack without hard link-time dependency.
- **Risks/study notes:** Soft-failure design (library absent => encode error or pass-through decode); assumes `idn2_free` compatible with `free`.

## FILE: `sources/base-system/glibc/inet/idna_name_classify.c`
- **Purpose:** Locale-aware domain-name classification for IDNA decision logic.
- **Important symbols/config:** Enum outcomes: ascii/nonascii/backslash/encoding/memory/other error.
- **Dependencies:** `mbrtowc`, locale multibyte decoding, `errno`.
- **Integration role:** Front-end validator for IDNA conversion behavior.
- **Risks/study notes:** Behavior is locale-dependent; tests explicitly cover C, ISO-8859-1, UTF-8.

## FILE: `sources/base-system/glibc/inet/if_index.c`
- **Purpose:** Generic stubs for interface index/name APIs.
- **Important symbols/config:** `if_nametoindex`, `if_indextoname`, `if_nameindex` return `ENOSYS`; `if_freenameindex` no-op.
- **Dependencies:** weak aliases + `stub_warning`.
- **Integration role:** ABI placeholders overridden on supported sysdeps.
- **Risks/study notes:** Upstack code/tests must handle ENOSYS gracefully.

## FILE: `sources/base-system/glibc/inet/ifaddrs.c`
- **Purpose:** Generic `getifaddrs/freeifaddrs` stub implementation.
- **Important symbols/config:** `__getifaddrs` => `ENOSYS`; `__freeifaddrs` aborts on non-NULL pointer.
- **Dependencies:** weak/hidden aliases.
- **Integration role:** Placeholder until platform-specific implementation supplies real list allocation/free.
- **Risks/study notes:** `freeifaddrs` abort behavior is intentional guard against mismatched allocator path.

## FILE: `sources/base-system/glibc/inet/ifaddrs.h`
- **Purpose:** Public API/type definitions for interface address enumeration.
- **Important symbols/config:** `struct ifaddrs`, `ifa_broadaddr`/`ifa_dstaddr` union macros, `getifaddrs/freeifaddrs` prototypes.
- **Dependencies:** `<sys/socket.h>`, glibc feature macros.
- **Integration role:** Contract used by libc internals and applications.
- **Risks/study notes:** ABI-sensitive struct layout; field semantics depend on `ifa_flags`.

## FILE: `sources/base-system/glibc/inet/ifreq.c`
- **Purpose:** Stub helper to collect `ifreq` list.
- **Important symbols/config:** `__ifreq` sets zero interfaces and NULL list.
- **Dependencies:** local `"ifreq.h"`.
- **Integration role:** Generic fallback hook for code paths expecting helper function.
- **Risks/study notes:** Consumers must check `num_ifs` and tolerate empty result.

## FILE: `sources/base-system/glibc/inet/in6_addr.c`
- **Purpose:** Define global IPv6 constants.
- **Important symbols/config:** `__in6addr_any`, `__in6addr_loopback` with weak public aliases.
- **Dependencies:** `netinet/in.h`, symbol visibility macros.
- **Integration role:** Supplies canonical `in6addr_any`/`in6addr_loopback`.
- **Risks/study notes:** Data symbol ABI/stability critical for apps taking addresses of these objects.

## FILE: `sources/base-system/glibc/inet/inet6_opt.c`
- **Purpose:** RFC 3542 IPv6 extension-option construction/parsing APIs.
- **Important symbols/config:** `inet6_opt_init/append/finish/set_val/next/find/get_val`; explicit pad handling (`PAD1`/`PADN`), alignment checks.
- **Dependencies:** `netinet/ip6.h` structures.
- **Integration role:** Modern API for hop-by-hop/destination option manipulation.
- **Risks/study notes:** Caller-managed buffer sizing/offset discipline is required; parser defends against overrun with offset checks.

## FILE: `sources/base-system/glibc/inet/inet6_option.c`
- **Purpose:** Obsolete RFC 2292 ancillary-data option API implementation.
- **Important symbols/config:** `inet6_option_space/init/append/alloc/next/find`; `link_warning` marks obsolescence.
- **Dependencies:** `cmsghdr`/`CMSG_*`, IPv6 extension header structs.
- **Integration role:** Backward compatibility for legacy code.
- **Risks/study notes:** Complex padding/length bookkeeping; keep only for compatibility, prefer RFC 3542 APIs.

## FILE: `sources/base-system/glibc/inet/inet6_rth.c`
- **Purpose:** RFC 3542 routing header (type 0) helpers.
- **Important symbols/config:** `inet6_rth_space/init/add/reverse/segments/getaddr`; supports `IPV6_RTHDR_TYPE_0`.
- **Dependencies:** `netinet/ip6.h`, `in6_addr`.
- **Integration role:** Legacy IPv6 routing-header construction/parsing.
- **Risks/study notes:** Type 0 routing header is deprecated operationally; API retained for compatibility and parsing/manipulation.

## FILE: `sources/base-system/glibc/inet/inet6_scopeid_pton.c`
- **Purpose:** Parse textual IPv6 scope ID to numeric form.
- **Important symbols/config:** Interface-name resolution for link-local scopes via `__if_nametoindex`; numeric parse via locale-fixed `strtoull` path.
- **Dependencies:** `net/if.h`, `IN6_IS_ADDR_*` classification macros.
- **Integration role:** Used by address parsing (`getaddrinfo` scope handling).
- **Risks/study notes:** Name-based scopes intentionally restricted to link/node-local multicast contexts; others require numeric scope.

## FILE: `sources/base-system/glibc/inet/inet_lnaof.c`
- **Purpose:** Extract local host part from classful IPv4 address.
- **Important symbols/config:** `IN_CLASSA/B/C_*` masks after `ntohl`.
- **Dependencies:** classful macros in inet headers.
- **Integration role:** Legacy BSD API compatibility.
- **Risks/study notes:** Semantics are classful/obsolete for CIDR-era networking.

## FILE: `sources/base-system/glibc/inet/inet_mkadr.c`
- **Purpose:** Build classful IPv4 address from network+host parts.
- **Important symbols/config:** `__inet_makeaddr` with weak alias `inet_makeaddr`; classful shift/mask logic.
- **Dependencies:** `htonl`, class macros.
- **Integration role:** Legacy API support.
- **Risks/study notes:** Classful construction is historical and can be misleading in modern subnetting contexts.

## FILE: `sources/base-system/glibc/inet/inet_net.c`
- **Purpose:** Parse network-number strings (legacy `inet_network` semantics).
- **Important symbols/config:** Supports dotted byte components, octal/hex prefixes, strict per-part byte bounds.
- **Dependencies:** ctype parsing and INADDR constants.
- **Integration role:** Compatibility parser used by historical applications/tests.
- **Risks/study notes:** Nonstandard permissive numeric forms (octal/hex) can surprise callers.

## FILE: `sources/base-system/glibc/inet/inet_netof.c`
- **Purpose:** Extract classful network number from IPv4 address.
- **Important symbols/config:** class A/B/C network mask/shift logic.
- **Dependencies:** `ntohl`, class macros.
- **Integration role:** BSD legacy API.
- **Risks/study notes:** Obsolete classful interpretation.

## FILE: `sources/base-system/glibc/inet/inet_ntoa.c`
- **Purpose:** Convert IPv4 address to dotted string.
- **Important symbols/config:** Thread-local static buffer (`__thread char buffer[...]`), delegates to `__inet_ntop`.
- **Dependencies:** `arpa/inet.h`.
- **Integration role:** Legacy API maintained with improved per-thread safety.
- **Risks/study notes:** Still returns pointer to internal buffer (overwritten on subsequent calls in same thread).

## FILE: `sources/base-system/glibc/inet/net-internal.h`
- **Purpose:** Internal networking helper declarations/types (IDNA, scope parsing, deadlines).
- **Important symbols/config:** `__inet6_scopeid_pton`, IDNA enums/APIs, deadline structs/inlines (`__deadline_is_infinite`, `__deadline_elapsed`, `__deadline_first`, timeval validation).
- **Dependencies:** internal libc headers (`struct___timespec64`, diagnostics macros).
- **Integration role:** Shared internal contract across inet/resolver/RPC code.
- **Risks/study notes:** Inline helpers are correctness-critical and ABI-internal; comments document compiler-warning workaround history.

## FILE: `sources/base-system/glibc/inet/rcmd.c`
- **Purpose:** Legacy remote command and rhosts authorization stack (`rcmd`, `rresvport`, `ruserok`, `iruserok`).
- **Important symbols/config:** Reserved-port connection setup, dual-channel stderr socket, `.rhosts`/`hosts.equiv` parsing, netgroup checks, strict file ownership/mode checks, compatibility symbol `__ivaliduser`.
- **Dependencies:** sockets/DNS (`getaddrinfo`, `getnameinfo`), passwd DB, file stat APIs, signals, localization.
- **Integration role:** Provides historical BSD r-utilities support and associated auth checks.
- **Risks/study notes:** Security-sensitive and legacy-trust-model-heavy; many subtle edge cases in host/user matching and privilege switching (`seteuid`).

## FILE: `sources/base-system/glibc/inet/rexec.c`
- **Purpose:** Legacy remote exec client (`rexec`/`rexec_af`) with optional secondary fd channel.
- **Important symbols/config:** Canonical host resolution, retry on `ECONNREFUSED`, `.netrc` credentials via `ruserpass`.
- **Dependencies:** socket/DNS APIs, I/O vectors, freeres pointer hook.
- **Integration role:** Historical compatibility API for rexecd-style services.
- **Risks/study notes:** Transmits password plainly at protocol layer (comment even notes missing encryption); legacy insecure protocol expectations.

## FILE: `sources/base-system/glibc/inet/ruserpass.c`
- **Purpose:** Parse `~/.netrc` for machine login/password.
- **Important symbols/config:** Tokenizer with keywords (`machine`, `login`, `password`, etc.), default entries, strict permission check on password usage.
- **Dependencies:** env (`HOME`), stdio unlocked APIs, stat checks, localization.
- **Integration role:** Credential source for `rexec` and related legacy clients.
- **Risks/study notes:** Token buffer fixed-size (`tokval[100]`); parser is legacy and sensitive to malformed inputs/permissions.

## FILE: `sources/base-system/glibc/inet/setipv4sourcefilter.c`
- **Purpose:** Stub for IPv4 source filter setter.
- **Important symbols/config:** Always `ENOSYS`; `stub_warning`.
- **Dependencies:** multicast-related inet types.
- **Integration role:** ABI placeholder.
- **Risks/study notes:** Feature unavailable on generic implementation paths.

## FILE: `sources/base-system/glibc/inet/setsourcefilter.c`
- **Purpose:** Stub for generic source filter setter.
- **Important symbols/config:** Always `ENOSYS`; `stub_warning`.
- **Dependencies:** socket storage types.
- **Integration role:** ABI placeholder.
- **Risks/study notes:** Same as above.

## FILE: `sources/base-system/glibc/inet/test-hnto-types.c`
- **Purpose:** Compile-time type correctness test for hton*/ntoh* macros/functions.
- **Important symbols/config:** `__typeof` checks enforce `uint16_t/uint32_t` return types.
- **Dependencies:** compiler type system; test-driver.
- **Integration role:** Prevents type regressions from macro changes.
- **Risks/study notes:** No runtime behavior tested, purely compile contract.

## FILE: `sources/base-system/glibc/inet/test-ifaddrs.c`
- **Purpose:** Runtime test for interface address enumeration and printable families.
- **Important symbols/config:** Accepts `ENOSYS` as valid unimplemented case; prints interface table.
- **Dependencies:** `getifaddrs/freeifaddrs`, `inet_ntop`.
- **Integration role:** Functional smoke test of `ifaddrs` implementation.
- **Risks/study notes:** Family handling includes platform ifdefs (`AF_LINK`, `AF_PACKET`).

## FILE: `sources/base-system/glibc/inet/test-inet6_opt.c`
- **Purpose:** End-to-end encode/decode test for RFC 3542 option APIs.
- **Important symbols/config:** Uses canary bytes to detect overwrite; validates alignment, lengths, sequence, and payload values.
- **Dependencies:** `inet6_opt_*` API set.
- **Integration role:** Core regression test for buffer math and parser correctness.
- **Risks/study notes:** Strong sentinel-based memory safety check for option construction path.

## FILE: `sources/base-system/glibc/inet/test_ifindex.c`
- **Purpose:** Round-trip test for interface index/name mapping APIs.
- **Important symbols/config:** Iterates `if_nameindex`; verifies `if_nametoindex` and `if_indextoname`.
- **Dependencies:** interface index APIs; test skeleton.
- **Integration role:** Validates mapping consistency and alias behavior.
- **Risks/study notes:** Accepts `ENOSYS` early exit on unsupported platforms.

## FILE: `sources/base-system/glibc/inet/tst-checks-posix.c`
- **Purpose:** Run IPv6 macro tests under POSIX feature mode.
- **Important symbols/config:** Undefines `_GNU_SOURCE`, defines `_POSIX_C_SOURCE 200112L`, then includes `tst-checks.c`.
- **Dependencies:** preprocessor feature-test behavior.
- **Integration role:** Ensures macros remain available/correct under strict POSIX visibility.
- **Risks/study notes:** Guards against feature-macro regressions, not runtime stack behavior.

## FILE: `sources/base-system/glibc/inet/tst-checks.c`
- **Purpose:** Validate IPv6 address classification macros.
- **Important symbols/config:** Tests `IN6_IS_ADDR_*` positive/negative paths across byte perturbations.
- **Dependencies:** `<netinet/in.h>`.
- **Integration role:** Macro correctness regression suite.
- **Risks/study notes:** Byte-level mutation catches accidental mask/prefix regressions.

## FILE: `sources/base-system/glibc/inet/tst-deadline.c`
- **Purpose:** Extensive tests for deadline/time conversion helpers.
- **Important symbols/config:** Verifies overflow to infinite deadline, ms rounding/carry, elapsed behavior, and `__deadline_first`.
- **Dependencies:** `inet/net-internal.h`, support check framework.
- **Integration role:** Safety net for timeout logic used across networking internals.
- **Risks/study notes:** High-value test because timeout bugs can cause hangs/spins/early timeouts.

## FILE: `sources/base-system/glibc/inet/tst-ether_aton.c`
- **Purpose:** Functional tests for `ether_aton`, `ether_line`, `ether_ntoa_r`.
- **Important symbols/config:** Checks normal parse and invalid-format failures.
- **Dependencies:** ether conversion APIs.
- **Integration role:** Regression tests for parsing/formatting expectations.
- **Risks/study notes:** Covers permissive formatting and expected reject cases.

## FILE: `sources/base-system/glibc/inet/tst-ether_line.c`
- **Purpose:** Focused test for `ether_line` parse correctness.
- **Important symbols/config:** Confirms octets and hostname extraction.
- **Dependencies:** `netinet/ether.h`.
- **Integration role:** Additional validation for text parsing path.
- **Risks/study notes:** Uses large hostname buffer, so does not expose overflow hazard noted in implementation.

## FILE: `sources/base-system/glibc/inet/tst-getni1.c`
- **Purpose:** `getnameinfo` behavior test for IPv4 with `NI_NAMEREQD`.
- **Important symbols/config:** Expects success without `NI_NAMEREQD`, `EAI_NONAME` with it.
- **Dependencies:** name service APIs.
- **Integration role:** Contract regression test for numeric-host/service query flags.
- **Risks/study notes:** Assumes loopback numeric translation path availability.

## FILE: `sources/base-system/glibc/inet/tst-getni2.c`
- **Purpose:** `getnameinfo` behavior test for IPv6 any-address with `NI_NAMEREQD`.
- **Important symbols/config:** Similar expectation pattern as `tst-getni1`.
- **Dependencies:** IPv6 sockaddr handling.
- **Integration role:** Ensures consistent semantics across address families.
- **Risks/study notes:** Useful for regressions in IPv6 name-resolution fallback behavior.

## FILE: `sources/base-system/glibc/inet/tst-idna_name_classify.c`
- **Purpose:** Locale-sensitive regression test for IDNA classification.
- **Important symbols/config:** Validates expected enum outputs in C, ISO-8859-1, UTF-8 locales.
- **Dependencies:** locale availability generated in Makefile.
- **Integration role:** Verifies classifier correctness across multibyte decoding contexts.
- **Risks/study notes:** Locale setup failures are hard-fail; highlights coupling to test locale generation.

## FILE: `sources/base-system/glibc/inet/tst-if_index-long.c`
- **Purpose:** Regression for FD leak with long interface names (CVE-2018-19591).
- **Important symbols/config:** Boundary-length name (`IFNAMSIZ`), descriptor snapshot/check before/after `if_nametoindex` and `getaddrinfo`.
- **Dependencies:** support descriptor utilities; ifindex APIs.
- **Integration role:** Security/stability regression test.
- **Risks/study notes:** Strongly targeted test for resource leak class.

## FILE: `sources/base-system/glibc/inet/tst-if_nameindex.c`
- **Purpose:** Broad correctness tests for `if_nameindex` family.
- **Important symbols/config:** Valid interface round-trips, invalid index/name error checks (`ENXIO`, `ENODEV`).
- **Dependencies:** interface APIs, support test framework.
- **Integration role:** Contract-level validation of normal and error behavior.
- **Risks/study notes:** Includes negative inputs like control characters and empty string for robustness.

## FILE: `sources/base-system/glibc/inet/tst-inet6_rth.c`
- **Purpose:** Functional tests for `inet6_rth_*` APIs.
- **Important symbols/config:** Checks init/add/segments/reverse/getaddr for various segment counts and in-place reverse.
- **Dependencies:** routing header structs, IPv6 conversion helpers.
- **Integration role:** Regression suite for legacy routing-header API implementation details.
- **Risks/study notes:** Validates overlapping memory behavior in reverse path.

## FILE: `sources/base-system/glibc/inet/tst-inet6_scopeid_pton.c`
- **Purpose:** Tests internal scope parser and `getaddrinfo` scope parsing integration.
- **Important symbols/config:** `expect_success/expect_failure` matrix across address classes, numeric scopes, interface-name scopes.
- **Dependencies:** `if_nameindex`, `__inet6_scopeid_pton`, `getaddrinfo`, support framework.
- **Integration role:** Confirms consistency between low-level parser and public resolver behavior.
- **Risks/study notes:** Behavior varies if no interfaces exist; test is designed to adapt.

## FILE: `sources/base-system/glibc/inet/tst-network.c`
- **Purpose:** Regression tests for `inet_network` parsing results.
- **Important symbols/config:** Valid and invalid vectors, including bug reference (`"1 bar"`).
- **Dependencies:** `inet_network`, INADDR constants.
- **Integration role:** Ensures legacy parser remains backward-compatible.
- **Risks/study notes:** Tests odd numeric forms, reinforcing non-modern parser semantics.

## FILE: `sources/base-system/glibc/inet/tst-ntoa.c`
- **Purpose:** Basic correctness tests for `inet_ntoa`.
- **Important symbols/config:** Known constants (`LOOPBACK`, `BROADCAST`, `ANY`, custom address).
- **Dependencies:** `htonl`, `inet_ntoa`.
- **Integration role:** Sanity checks for dotted-decimal conversion.
- **Risks/study notes:** Does not test thread-local overwrite behavior.

## FILE: `sources/base-system/glibc/inet/tst-sockaddr.c`
- **Purpose:** ABI/layout tests for `sockaddr_storage` compatibility and copy semantics.
- **Important symbols/config:** Compares old/new size/alignment/offset assumptions; validates POSIX compatibility with `sockaddr_un`; checks aggregate copy bit-pattern preservation.
- **Dependencies:** socket struct definitions and compile-time layout macros.
- **Integration role:** Guards against ABI drift in foundational socket address types.
- **Risks/study notes:** High ABI significance; failures imply broad binary compatibility risk.

