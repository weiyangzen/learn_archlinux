# Research: sources/base-system/openssh-portable/openbsd-compat/libressl-api-compat.c

Source group: `group-004285-6593c08c0e0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/getrrsetbyname.c`
- Purpose: Compatibility implementation of `getrrsetbyname()`/`freerrset()` when system `getrrsetbyname` and `ldns` are unavailable; performs DNS query via resolver APIs and builds `rrsetinfo`.
- Important symbols/config: compile guard `!HAVE_GETRRSETBYNAME && !HAVE_LDNS`; local DNS parse structs (`dns_query`, `dns_rr`, `dns_response`); parser helpers (`parse_dns_*`); result codes `ERRSET_*`; optional DNSSEC AD-bit handling.
- Dependencies: resolver stack (`res_init`, `res_query`, `dn_expand`, `_res`, `h_errno`), nameser types/macros (`HEADER`, `T_RRSIG`, sizes), libc alloc/string.
- Integration role: supplies DNS RR retrieval API used by portability layer; converts wire response into OpenBSD-style `rrsetinfo`.
- Risks: `dns_rr.ttl` is `u_int16_t` but DNS TTL is 32-bit (parsed via `_getlong`) so TTL truncation risk; parser is manual and sensitive to malformed packets; global resolver state/thread assumptions.
- Study notes: follow control flow `getrrsetbyname -> parse_dns_response -> parse sections`; verify memory ownership (`freerrset` vs parser frees) and AD/DNSSEC behavior per platform macros.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/getrrsetbyname.h`
- Purpose: Declares compatibility `getrrsetbyname` API and data structures when libc lacks it.
- Important symbols/config: `rrsetinfo`, `rdatainfo`, flags (`RRSET_VALIDATED`), return codes (`ERRSET_*`), constants fallback (`HFIXEDSZ`, `T_RRSIG`), compile guard `!HAVE_GETRRSETBYNAME`.
- Dependencies: `<arpa/nameser.h>`, `<resolv.h>`, `<netdb.h>`.
- Integration role: shared contract between compat implementation and callers in portable tree.
- Risks: ABI/semantic mismatch vs native platform `getrrsetbyname` possible.
- Study notes: map each field to where set in `.c` (notably `rri_ttl`, `rri_nsigs`).

## FILE: `sources/base-system/openssh-portable/openbsd-compat/glob.c`
- Purpose: Full fallback `glob(3)` implementation with OpenBSD extensions.
- Important symbols/config: enabled when native glob missing/broken (`BROKEN_GLOB`, missing feature macros); flags support (`GLOB_BRACE`, `GLOB_TILDE`, `GLOB_LIMIT`, `GLOB_KEEPSTAT`, etc.); core pipeline `glob -> globexp* -> glob0/1/2/3 -> globextend`; iterative `match()` algorithm avoids pathological backtracking.
- Dependencies: dir/stat APIs, passwd lookup for `~user`, `charclass.h` for `[:class:]`, `reallocarray`.
- Integration role: pathname expansion for shells/scp/sftp-style path handling where libc glob is inadequate.
- Risks: complexity around bounds/recursion; behavior differences from host libc; resource limits may produce `GLOB_NOSPACE`; alternate dirfunc callbacks must be coherent.
- Study notes: focus on `GLOB_LIMIT` accounting and `GLOB_KEEPSTAT` sorted path/stat synchronization.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/glob.h`
- Purpose: Compatibility `glob_t` type, flags, errors, and function declarations.
- Important symbols/config: macro-renames `glob_t/glob/globfree` to `_ssh_compat_*`; exposes extended fields `gl_matchc`, `gl_statv`, alt dir callbacks.
- Dependencies: `<sys/stat.h>`, dirent forward declarations through function pointers.
- Integration role: forces callers to use compat implementation without symbol clash when system glob is insufficient.
- Risks: macro renaming can surprise external code if headers mixed.
- Study notes: verify compile conditions align with `glob.c` guard.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/inet_aton.c`
- Purpose: Fallback `inet_aton()` parser.
- Important symbols/config: supports decimal/octal/hex and 1–4 part legacy forms; active when `!HAVE_INET_ATON`.
- Dependencies: ctype parsing, htonl/network headers.
- Integration role: ensures address parsing API availability on older libc.
- Risks: accepts legacy shorthand formats that may be unexpected in strict parsers.
- Study notes: check caller expectations for permissive parsing.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/inet_ntoa.c`
- Purpose: Fallback `inet_ntoa()` for missing/broken libc.
- Important symbols/config: compile guard `BROKEN_INET_NTOA || !HAVE_INET_NTOA`; static buffer return.
- Dependencies: `snprintf`, inet types.
- Integration role: legacy IPv4 text conversion compatibility.
- Risks: static buffer is non-thread-safe and overwritten on each call.
- Study notes: prefer `inet_ntop` in new call paths.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/inet_ntop.c`
- Purpose: Fallback `inet_ntop()` for IPv4/IPv6.
- Important symbols/config: compile guard `!HAVE_INET_NTOP`; helpers `inet_ntop4`, `inet_ntop6`; IPv6 zero-run compression and v4-mapped formatting.
- Dependencies: socket/inet headers, `snprintf`, `strlcpy`, `errno`.
- Integration role: consistent address-to-string conversion across platforms.
- Risks: careful buffer-size handling; returns `ENOSPC`/`EAFNOSUPPORT`; formatting subtlety for special IPv6 forms.
- Study notes: inspect longest-zero-run logic (`best/cur`) and IPv4-embedded branch.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/kludge-fd_set.c`
- Purpose: glibc fortify workaround wrapper for `FD_SET`/`FD_ISSET`.
- Important symbols/config: only built under glibc >=2.15 with `_FORTIFY_SOURCE`; exports `kludge_FD_SET`, `kludge_FD_ISSET`.
- Dependencies: `<features.h>`, `<sys/socket.h>`.
- Integration role: paired with `openbsd-compat.h` macro remap to bypass fortify checks for dynamically-sized fd_sets.
- Risks: highly platform/compiler-specific; depends on internal fortify macro behavior.
- Study notes: read alongside FD macro redefinitions in `openbsd-compat.h`.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/libressl-api-compat.c`
- Purpose: Implements missing EVP IV getter/setter APIs for LibreSSL/OpenSSL variants.
- Important symbols/config: `WITH_OPENSSL`; guarded by `!HAVE_EVP_CIPHER_CTX_GET_IV` / `SET_IV`; handles zero-length IV safely.
- Dependencies: OpenSSL EVP API, optional accessor macros (`HAVE_EVP_CIPHER_CTX_IV*`).
- Integration role: unifies cipher context IV access for newer SSH code against older libcrypto APIs.
- Risks: direct struct member fallback (`ctx->iv`) is ABI-fragile on some crypto libs.
- Study notes: validate assumptions with `openssl-compat.h` macro mapping.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/md5.c`
- Purpose: Public-domain MD5 implementation used when not linking OpenSSL.
- Important symbols/config: `#ifndef WITH_OPENSSL`; core API `MD5Init/Update/Pad/Final/Transform`; endian helpers/macros.
- Dependencies: `md5.h`, libc memory ops.
- Integration role: provides digest primitive for legacy/internal uses in non-OpenSSL builds.
- Risks: MD5 is cryptographically broken; should only be used for non-security-critical compatibility.
- Study notes: state machine mirrors classic RFC1321 pipeline.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/md5.h`
- Purpose: MD5 context/types/prototypes for non-OpenSSL builds.
- Important symbols/config: lengths/constants; `MD5_CTX`; bounded attributes on APIs.
- Dependencies: basic integer typedefs from project headers.
- Integration role: compile-time contract for `md5.c` and callers.
- Risks: availability tied to `!WITH_OPENSSL`, so dual-path builds must avoid mixed assumptions.
- Study notes: note additional convenience prototypes (`MD5File`, `MD5Data`) likely implemented elsewhere.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/memmem.c`
- Purpose: Fallback `memmem()` with optimized short-needle paths and two-way algorithm for general case.
- Important symbols/config: guard `!HAVE_MEMMEM`; helpers for lengths 2/3/4; `twoway_memmem`.
- Dependencies: `memchr`, `memcmp`, project macros `MAX/MIN` (from defines).
- Integration role: efficient binary substring search where libc lacks `memmem`.
- Risks: algorithm complexity; relies on careful unsigned arithmetic and periodicity logic.
- Study notes: good reference for linear-time substring matching in raw buffers.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/mktemp.c`
- Purpose: secure temp-file/dir compatibility (`mkstemp`, `mkstemps`, `mkdtemp`) plus `_ssh_mkstemp` mode hardening wrapper.
- Important symbols/config: `_ssh_mkstemp` applies temporary umask `0177`; fallback active when `!HAVE_MKDTEMP`; removed unsafe `mktemp`.
- Dependencies: `arc4random_uniform`, file APIs (`open`, `mkdir`, `lstat`), permissions constants.
- Integration role: central temp-object creation portability with safer defaults.
- Risks: race-safe for file/dir creation via `O_EXCL`, but callers must still manage path template lifecycle.
- Study notes: review retry-space (`NUM_CHARS^X * 2`) and `slen` suffix handling.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/openbsd-compat.h`
- Purpose: umbrella portability header exposing replacement prototypes, feature shims, and platform hooks.
- Important symbols/config: massive `#ifndef HAVE_*` declaration set; macro wrap `mkstemp -> _ssh_mkstemp`; includes per-OS ports (`port-aix.h`, `port-linux.h`, etc.); fortify FD_SET remap.
- Dependencies: nearly all compat modules plus system headers.
- Integration role: single include point for portable tree to abstract libc/OS differences.
- Risks: macro-heavy behavior can alter semantics globally; include-order sensitivity.
- Study notes: treat as compatibility map; when tracing a symbol, start here.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/openssl-compat.c`
- Purpose: OpenSSL compatibility/runtime helpers.
- Important symbols/config: `ssh_compatible_openssl()` version policy; `ssh_libcrypto_init()` init flags (+engine support); fallback `EVP_DigestSign`/`EVP_DigestVerify`.
- Dependencies: OpenSSL core/EVP; optional ENGINE APIs.
- Integration role: enforces header-vs-library compatibility and normalizes crypto init/sign APIs.
- Risks: version-mask policy must track upstream versioning; engine path depends on deprecated interfaces in some ecosystems.
- Study notes: compatibility policy is explicitly documented in comments.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/openssl-compat.h`
- Purpose: OpenSSL/LibreSSL/BoringSSL adaptation header.
- Important symbols/config: minimum version checks (OpenSSL >=1.1.0, LibreSSL >=3.1.0); compatibility macros for EC APIs, BN flags, EVP IV API; declarations for fallback wrappers.
- Dependencies: multiple OpenSSL headers.
- Integration role: compile-time normalization of API differences across crypto libraries.
- Risks: aggressive preprocessor rewrites can mask API drift if feature probes are wrong.
- Study notes: inspect this first when crypto build breaks on non-OpenSSL libcrypto.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-aix.c`
- Purpose: AIX-specific authentication/account/session integration.
- Important symbols/config: `_AIX`; optional `WITH_AIXAUTHENTICATE`, `USE_AIX_KRB_NAME`, `AIX_GETNAMEINFO_HACK`, `USE_GETGRSET`; functions include `aix_usrinfo`, `sys_auth_passwd`, login restriction/recording, registry switching.
- Dependencies: AIX userdb/auth APIs (`authenticate`, `loginrestrictions`, `setauthdb`, etc.), SSH internals (`Authctxt`, `sshbuf`, logging).
- Integration role: replaces generic auth/session pieces with native AIX policy behavior.
- Risks: privileged API interactions are complex; misconfiguration of AUTH1/SYSTEM handled specially; error paths can impact auth availability.
- Study notes: track `aix_setauthdb`/`aix_restoreauthdb` pairing and forced password-change path.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-aix.h`
- Purpose: AIX feature declarations/macros and missing prototypes.
- Important symbols/config: `_AIX` gated; declares custom auth hooks via `CUSTOM_SYS_*`; wraps `getnameinfo` hack; enables `USE_GETGRSET`.
- Dependencies: AIX headers and feature macros from configure.
- Integration role: compile-time interface between core code and AIX port layer.
- Risks: macro toggles can silently change auth codepaths.
- Study notes: use to understand why generic auth callbacks are overridden on AIX.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-irix.c`
- Purpose: IRIX user-context setup (projects/jobs/arrays/audit).
- Important symbols/config: built with `WITH_IRIX_PROJECT/JOBS/ARRAY`; function `irix_setusercontext`.
- Dependencies: IRIX-specific libs (`proj.h`, job APIs, sat audit), passwd and logging.
- Integration role: post-auth session initialization for IRIX environments.
- Risks: fatal on setup failures may block login if subsystems misconfigured.
- Study notes: conditional blocks are independent; runtime behavior depends heavily on build flags.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-irix.h`
- Purpose: Declares `irix_setusercontext` when IRIX features enabled.
- Important symbols/config: same compile guards as `.c`.
- Dependencies: `struct passwd` visibility from broader includes.
- Integration role: lightweight hook exposure.
- Risks: none beyond guard mismatch.
- Study notes: minimal header; semantics all in `.c`.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-linux.c`
- Purpose: Linux-specific portability: SELinux context handling, OOM killer adjustment, `mlockall` on-fault, systemd notify.
- Important symbols/config: `WITH_SELINUX`, `LINUX_OOM_ADJUST`, `LINUX_MEMLOCK_ONFAULT`, `SYSTEMD_NOTIFY`; key APIs `ssh_selinux_*`, `oom_adjust_*`, `ssh_systemd_notify_*`.
- Dependencies: selinux/libselabel APIs, `/proc/self/oom_*`, AF_UNIX sockets, SSH logging/misc.
- Integration role: security policy integration and daemon lifecycle behavior on Linux.
- Risks: SELinux operations may fatal in enforcing mode; OOM writes depend on procfs permissions/kernel version; notify socket handling must reject malformed env.
- Study notes: review enforcement-mode branching and `NOTIFY_SOCKET` abstract-path support.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-linux.h`
- Purpose: Linux portability hook declarations.
- Important symbols/config: function prototypes keyed by same feature macros as `.c`.
- Dependencies: none beyond project headers.
- Integration role: exposes optional Linux runtime hooks to core.
- Risks: compile-time mismatch if macros diverge.
- Study notes: convenient map of optional Linux subsystems enabled in build.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-net.c`
- Purpose: portable networking extras for routing domains and tun/tap forwarding.
- Important symbols/config: `SYS_RDOMAIN_LINUX`, `SSH_TUN_LINUX`, `SSH_TUN_FREEBSD`, `SSH_TUN_FILTER`, `SSH_TUN_PREPEND_AF`, `SSH_TUN_COMPAT_AF`; APIs `sys_tun_open`, `sys_get/set/valid_rdomain`, `sys_tun_infilter/outfilter`.
- Dependencies: socket/ioctl/tun headers, SSH channel/sshbuf utilities.
- Integration role: platform abstraction for tunnel channels and VRF/rdomain support.
- Risks: ioctl/device semantics differ by OS; packet AF header translation correctness is critical for tunnel interoperability.
- Study notes: inspect compile matrix to know which codepath a target platform actually builds.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-net.h`
- Purpose: declarations/macros for tun/rdomain portability hooks.
- Important symbols/config: defines `CUSTOM_SYS_TUN_OPEN`, `SSH_TUN_FILTER`, `HAVE_SYS_*_RDOMAIN` based on feature macros.
- Dependencies: `struct ssh`, `struct Channel` forward declarations.
- Integration role: ties platform-specific net hooks into generic code via feature macros.
- Risks: wrong feature define leads to missing runtime capability.
- Study notes: read with configure output to confirm enabled features.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-prngd.c`
- Purpose: entropy seeding from EGD/PRNGD over TCP or Unix socket.
- Important symbols/config: active with `PRNGD_PORT` or `PRNGD_SOCKET`; `seed_from_prngd` tries configured endpoints.
- Dependencies: sockets, `atomicio`, signal wrapper `ssh_signal`, logging.
- Integration role: legacy entropy fallback for systems without strong RNG APIs.
- Risks: external daemon dependency; capped read length (`<=255`); retry-on-EPIPE loops but still fragile.
- Study notes: mostly historical; modern systems should use kernel CSPRNG paths.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-solaris.c`
- Purpose: Solaris-specific process contracts, projects, and privilege-set management.
- Important symbols/config: `USE_SOLARIS_PROCESS_CONTRACTS`, `USE_SOLARIS_PROJECTS`, `USE_SOLARIS_PRIVS`; functions for pre/post-fork contract handling and privilege dropping.
- Dependencies: `libcontract`, project/task APIs, Solaris `priv_*` interfaces.
- Integration role: enforces Solaris-native process/account isolation behavior and least-privilege transitions.
- Risks: privilege logic is subtle; incorrect set operations can over-privilege or break execution paths.
- Study notes: trace each drop function to understand intended daemon lifecycle stage.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-solaris.h`
- Purpose: declarations for Solaris hooks.
- Important symbols/config: exposes contract/project APIs and optional privilege functions.
- Dependencies: `priv.h` when enabled.
- Integration role: header surface for Solaris-specific runtime integration.
- Risks: include guard appears incomplete (`#ifndef _PORT_SOLARIS_H` without define), so repeated includes rely on external behavior.
- Study notes: verify include-guard handling in broader tree.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-uw.c`
- Purpose: UnixWare-specific password authentication (including libIAF/shadow integration and long-password/NIS handling).
- Important symbols/config: `HAVE_LIBIAF && !HAVE_SECUREWARE`; `sys_auth_passwd`; optional `UNIXWARE_LONG_PASSWORDS`; `get_iaf_password`.
- Dependencies: crypt/bigcrypt, passwd/shadow access, SSH auth context.
- Integration role: overrides passwd verification with UnixWare-specific backends.
- Risks: legacy crypto schemes; different codepaths for local vs NIS users; memory handling around fetched shadow strings.
- Study notes: ensure `shadow_pw` implementation aligns with `USE_LIBIAF` branch expectations.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/port-uw.h`
- Purpose: declares UnixWare libIAF password helper.
- Important symbols/config: `USE_LIBIAF` guard.
- Dependencies: `struct passwd`.
- Integration role: small interface point for UnixWare auth support.
- Risks: minimal.
- Study notes: semantics owned by `port-uw.c`.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/pwcache.c`
- Purpose: fallback `user_from_uid` / `group_from_gid` with small fixed hash cache.
- Important symbols/config: 64-entry direct-mapped caches (`NCACHE`, `MASK`), optional `setpassent/setgroupent`.
- Dependencies: pwd/grp databases, strdup/free.
- Integration role: reduces repeated NSS lookups for UID/GID display functions.
- Risks: static cache not thread-safe; direct-map collisions overwrite entries.
- Study notes: behavior on misses controlled by `nouser`/`nogroup` flags.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/readpassphrase.c`
- Purpose: secure terminal passphrase reader fallback.
- Important symbols/config: guard `!HAVE_READPASSPHRASE`; supports flags from header; disables echo, handles signal interruptions, restores tty state.
- Dependencies: termios, signal APIs, `/dev/tty`, unistd.
- Integration role: used for interactive secret input where libc lacks function.
- Risks: signal/tty edge cases; static `signo[]` and restart behavior need careful reasoning.
- Study notes: restoration logic around `SIGTTOU` is key to avoiding broken terminal state.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/readpassphrase.h`
- Purpose: flags and prototype for fallback passphrase reader.
- Important symbols/config: `RPP_*` options and `readpassphrase()` declaration under `!HAVE_READPASSPHRASE`.
- Dependencies: none beyond core includes.
- Integration role: API contract for callers needing portable hidden-input behavior.
- Risks: caller must size/manage destination buffer.
- Study notes: combine `RPP_REQUIRE_TTY` and `RPP_STDIN` semantics carefully.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/reallocarray.c`
- Purpose: overflow-safe `reallocarray` fallback.
- Important symbols/config: `MUL_NO_OVERFLOW` threshold check; sets `errno=ENOMEM` on multiply overflow.
- Dependencies: stdlib/errno/stdint.
- Integration role: safe allocation primitive used across compat code (e.g., glob).
- Risks: caller still responsible for zeroing/old-size handling.
- Study notes: classic OpenBSD pattern for allocation hardening.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/recallocarray.c`
- Purpose: fallback `recallocarray` (resize + zero new bytes + wipe old buffer before free).
- Important symbols/config: overflow checks for old/new sizes; small-shrink optimization; `explicit_bzero` on old memory.
- Dependencies: stdlib/string/unistd.
- Integration role: secure reallocation helper for sensitive buffers.
- Risks: two allocations/copies may be expensive; relies on `explicit_bzero` availability.
- Study notes: distinguishes ENOMEM (new overflow) vs EINVAL (oldsize overflow metadata).

## FILE: `sources/base-system/openssh-portable/openbsd-compat/rresvport.c`
- Purpose: fallback `rresvport_af` (bind socket to reserved port).
- Important symbols/config: active when `!HAVE_RRESVPORT_AF`; supports AF_INET/AF_INET6; uses `bindresvport_sa`.
- Dependencies: socket APIs and reserved-port constants.
- Integration role: compatibility for legacy reserved-port auth mechanisms.
- Risks: privileged operation; semantics vary by OS policy.
- Study notes: first tries requested port, falls back to any reserved port.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/setenv.c`
- Purpose: fallback `setenv`/`unsetenv` (and internal env search helper).
- Important symbols/config: enabled when either API missing; static `__findenv`, `lastenv`; handles duplicate variable instances.
- Dependencies: `environ`, malloc/realloc, errno.
- Integration role: portable environment mutation for platforms with incomplete libc.
- Risks: global environment mutation is process-wide and not thread-safe; some historical comments note writable-entry assumptions.
- Study notes: unset loop removes all duplicates, not just first match.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/setproctitle.c`
- Purpose: fallback process-title support.
- Important symbols/config: modes `SPT_NONE`, `SPT_PSTAT`, `SPT_REUSEARGV`; init function `compat_init_setproctitle`; `setproctitle` sanitizes via `strnvis`.
- Dependencies: platform APIs (`pstat` optionally), global `environ`, varargs.
- Integration role: enables status titles on platforms lacking native `setproctitle`.
- Risks: `SPT_REUSEARGV` depends on contiguous argv/env layout and prior argv copying assumptions.
- Study notes: call `compat_init_setproctitle` early before environment churn.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/sha1.c`
- Purpose: non-OpenSSL SHA-1 implementation.
- Important symbols/config: guard `!WITH_OPENSSL`; APIs `SHA1Init/Update/Pad/Final/Transform`; uses `DEF_WEAK`.
- Dependencies: `explicit_bzero`, endian macros.
- Integration role: digest fallback in non-OpenSSL builds.
- Risks: SHA-1 is weak cryptographically; acceptable only where protocol requires legacy compatibility.
- Study notes: transform loop is fully unrolled classic implementation.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/sha1.h`
- Purpose: SHA-1 context/prototypes for non-OpenSSL path.
- Important symbols/config: sizes/constants, `SHA1_CTX`, host/network digest conversion macros `HTONDIGEST`/`NTOHDIGEST`.
- Dependencies: integer types/network byte-order macros.
- Integration role: compile contract for SHA-1 fallback.
- Risks: same cryptographic deprecation concerns.
- Study notes: bounded attributes document buffer expectations.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/sha2.c`
- Purpose: fallback SHA-256/384/512 (and scaffold for other variants) when system APIs missing.
- Important symbols/config: enabled if any of `HAVE_SHA256UPDATE/HAVE_SHA384UPDATE/HAVE_SHA512UPDATE` missing; optional `SHA2_UNROLL_TRANSFORM`; supports `SHA2_SMALL` tuning.
- Dependencies: `bsd-sha2.h`, endian definitions, `explicit_bzero`.
- Integration role: cryptographic hash backend for non-OpenSSL/non-libc hash API environments.
- Risks: strict compile-time endian requirements; macro-heavy optimized code is hard to audit; feature-gated clones can obscure symbol flow.
- Study notes: understand `SHA2_CTX` dual 32/64-bit state use and padding/count handling (`ADDINC128`).

## FILE: `sources/base-system/openssh-portable/openbsd-compat/sigact.c`
- Purpose: emulates POSIX signal set APIs via `sigvec` on very old systems.
- Important symbols/config: active when `!HAVE_SIGACTION && HAVE_SIGVEC`; implements `sigaction`, `sigprocmask`, `sigemptyset`, etc.
- Dependencies: legacy BSD signal interfaces.
- Integration role: keeps code using POSIX signal APIs buildable on pre-POSIX targets.
- Risks: semantic differences from true POSIX signal behavior.
- Study notes: paired tightly with `sigact.h` typedef/macro shims.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/sigact.h`
- Purpose: declarations/macros for signal emulation layer.
- Important symbols/config: defines `sigaction` wrapper struct over `sigvec`, `sigset_t` typedef, `SIG_BLOCK/UNBLOCK/SETMASK` constants when missing.
- Dependencies: optional `<bsd/signal.h>`.
- Integration role: compatibility facade enabling POSIX-style calls in codebase.
- Risks: possible clashes with partially-POSIX system headers.
- Study notes: included only under strict feature guards.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/strcasestr.c`
- Purpose: fallback case-insensitive substring search.
- Important symbols/config: guard `!HAVE_STRCASESTR`; simple linear scan + `strncasecmp`; `DEF_WEAK`.
- Dependencies: ctype/string functions.
- Integration role: portability utility for case-insensitive matching.
- Risks: locale-insensitive ASCII-style behavior via `tolower`.
- Study notes: efficient enough for short strings; not multibyte-aware.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/strlcat.c`
- Purpose: fallback `strlcat`.
- Important symbols/config: guard `!HAVE_STRLCAT`; returns full-length semantics for truncation detection.
- Dependencies: string.h.
- Integration role: safer string concatenation primitive across codebase.
- Risks: caller must still check return value for truncation.
- Study notes: canonical OpenBSD implementation.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/strlcpy.c`
- Purpose: fallback `strlcpy`.
- Important symbols/config: guard `!HAVE_STRLCPY`; always NUL-terminates when size>0.
- Dependencies: string.h.
- Integration role: safer copy primitive used widely by compat and core code.
- Risks: truncation if destination too small; caller must inspect return.
- Study notes: standard reference implementation.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/strmode.c`
- Purpose: fallback `strmode` (file mode to `ls -l` style string).
- Important symbols/config: guard `!HAVE_STRMODE`; handles file type bits, rwx, suid/sgid/sticky.
- Dependencies: stat mode constants.
- Integration role: textual permission rendering for diagnostics/tools.
- Risks: output format fixed; ACL indicator hardcoded as space.
- Study notes: straightforward mapping table logic.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/strndup.c`
- Purpose: fallback/broken-libc replacement for `strndup`.
- Important symbols/config: guard `!HAVE_STRNDUP || BROKEN_STRNDUP`; uses `strnlen` + malloc + memcpy; weak symbol.
- Dependencies: stdlib/string.
- Integration role: bounded string duplication utility.
- Risks: memory allocation failure must be handled by callers.
- Study notes: null-termination guaranteed.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/strnlen.c`
- Purpose: fallback/broken-libc replacement for `strnlen`.
- Important symbols/config: guard `!HAVE_STRNLEN || BROKEN_STRNLEN`; simple bounded scan.
- Dependencies: none substantial.
- Integration role: foundational utility used by other fallbacks.
- Risks: none significant.
- Study notes: minimal, deterministic behavior.

## FILE: `sources/base-system/openssh-portable/openbsd-compat/strptime.c`
- Purpose: fallback `strptime` parser (partial feature set).
- Important symbols/config: guard `!HAVE_STRPTIME`; internal `_strptime` recursion for composite formats; `_conv_num` numeric parser; supports many numeric directives but omits several locale-dependent branches (`#if 0`).
- Dependencies: ctype/locale/time/string.
- Integration role: date/time parsing portability for platforms lacking libc `strptime`.
- Risks: intentionally incomplete locale support; directive compatibility may differ from modern libc.
- Study notes: century/relyear post-processing is central for `%C` + `%y` handling.

