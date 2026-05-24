# Research: sources/security/openssl/README-PROVIDERS.md

Source group: `group-026778-1041ba57876f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/INSTALL.md`
- **Purpose:** Primary build/install reference across Unix/Linux/macOS, Windows, OpenVMS, NonStop; defines configure/build/test/install flow and option surface.
- **Important symbols/configuration:** `./Configure`, `--prefix`, `--openssldir`, `--libdir`, `--api`, `no-deprecated`, `--cross-compile-prefix`, `enable-fips`, `enable-asan`, `no-shared`, `threads`, `--with-rand-seed`, `install_fips`, `DESTDIR`, `TESTS`, `reconf/reconfigure`.
- **Dependencies:** Perl 5 + `Text::Template`, C99 compiler, make tool, POSIX-ish libc (or compatibility), platform-specific toolchains (`nmake`, `mms`, etc.), optional zlib/brotli/zstd/jitter libs.
- **Integration role:** Hub document that links all platform notes (`NOTES-*`), testing docs, config metadata (`configdata.pm`), and packaging behavior.
- **Risks:** Overwriting system OpenSSL; unsafe feature toggles (`no-fips-post`, `enable-sslkeylog`, `no-threads`); cross-compile path/target mistakes; mixed compiler families; runtime linker path misconfiguration.
- **Study notes:** Treat this as canonical for build semantics; pair with relevant `NOTES-*` before changing build flags, especially FIPS/cross-platform builds.

## `sources/security/openssl/LICENSE.txt`
- **Purpose:** Apache License 2.0 terms governing use, redistribution, contribution, patent grant/termination, warranty disclaimer.
- **Important symbols/configuration:** Sections 2–4 (copyright/patent/redistribution), Section 6 (trademarks), Section 7–8 (warranty/liability), Section 9 (optional paid support).
- **Dependencies:** Legal dependency for downstream redistribution and NOTICE handling.
- **Integration role:** Compliance anchor for packaging/distribution and contribution policy assumptions.
- **Risks:** Missing NOTICE/license propagation in derivatives; patent-termination trigger if initiating patent litigation.
- **Study notes:** For release engineering, verify license copy + attribution retention in source/object distributions.

## `sources/security/openssl/NEWS.md`
- **Purpose:** High-level release chronology and major/security changes across OpenSSL lines.
- **Important symbols/configuration:** Version sections (notably 4.0.0 dated **14 Apr 2026**, 3.6.x security CVEs, “under development” markers for 4.1/3.3.3/3.2.2), links to `CHANGES.md` and CVE references.
- **Dependencies:** Depends on vulnerability index links and release-note conventions.
- **Integration role:** Upgrade-impact map for API/behavior changes and security patch tracking.
- **Risks:** Mixing “under development” entries with shipped behavior; missing breaking changes (e.g., engine removal, SSLv3 removal, defaults shifts).
- **Study notes:** Use this for triage and migration planning; use `CHANGES.md` for implementation detail.

## `sources/security/openssl/NOTES-ANDROID.md`
- **Purpose:** Android cross-compilation specifics.
- **Important symbols/configuration:** Targets (`android-arm64`, `android-x86_64`, `android-riscv64`, etc.), `ANDROID_NDK_ROOT`, `-D__ANDROID_API__=N`, avoid `--cross-compile-prefix`, optional `CROSS_SYSROOT` migration caveat.
- **Dependencies:** Android NDK toolchains, proper PATH, clang/gcc by NDK version, optional qemu for test experiments.
- **Integration role:** Platform override to generic `INSTALL.md` behavior.
- **Risks:** Conflicting `CROSS_SYSROOT` vs `__ANDROID_API__`; wrong toolchain on PATH; unsupported MIPS with new NDK.
- **Study notes:** Configure is not auto-detect here; explicit target + API discipline is key.

## `sources/security/openssl/NOTES-C99.md`
- **Purpose:** C99 adoption policy and explicit prohibitions.
- **Important symbols/configuration:** Disallow `//` comments, `<complex.h>`, variable-length arrays.
- **Dependencies:** Compiler support matrix concerns (especially MSVC gaps).
- **Integration role:** Coding-style/portability guardrail for contributors.
- **Risks:** Introducing banned constructs breaks portability or policy compliance.
- **Study notes:** “Allow C99 except blacklist” is the operational rule from 3.6 onward.

## `sources/security/openssl/NOTES-DJGPP.md`
- **Purpose:** Build/run notes for DOS + DJGPP port.
- **Important symbols/configuration:** `./Configure no-threads --prefix=/dev/env/DJDIR DJGPP`, `WATT_ROOT`, `/dev/urandom$` via third-party driver (`NOISE.SYS`).
- **Dependencies:** Full DJGPP stack, Perl + `Text::Template`, WATT-32 networking package.
- **Integration role:** Legacy platform supplement to main install docs.
- **Risks:** 8.3 filename incompatibilities; DOS selector exhaustion; weak entropy setup if randomness driver absent.
- **Study notes:** Mostly maintenance/historical path; expect manual environment tuning.

## `sources/security/openssl/NOTES-NONSTOP.md`
- **Purpose:** HPE NonStop platform build guidance (TNS/X, TNS/E), threading, entropy, cross-compile notes.
- **Important symbols/configuration:** Targets like `nonstop-nsx_64`, `nonstop-nsx_64_put`; `--with-rand-seed=rdcpu|egd`; `no-secure-memory`; `no-fips` for TNS/E; `_RLD_LIB_PATH`; `COMP_ROOT`.
- **Dependencies:** C99 compiler, NonStop toolchains/Cygwin for Windows-hosted cross builds.
- **Integration role:** Critical platform policy layer (threading model constraints, directory separation).
- **Risks:** PUT incompatible with QUIC; TNS/E limited support and no FIPS builds; mixed install prefixes causing runtime instability.
- **Study notes:** Keep build variants isolated by prefix/openssldir and model naming.

## `sources/security/openssl/NOTES-PERL.md`
- **Purpose:** Perl runtime/module requirements for configure/build/test workflows.
- **Important symbols/configuration:** Minimum Perl 5.10.0; required `Text::Template` (build), `Test::More >= 0.96` (tests); platform-specific Perl recommendations.
- **Dependencies:** Distribution-specific Perl packaging (`perl-core` on RPM families, etc.), CPAN or system packages.
- **Integration role:** Explains why configure/test failures may be Perl-environment issues, not C toolchain issues.
- **Risks:** Wrong Perl flavor for Windows build environment; missing core modules in minimal packages.
- **Study notes:** Match Perl to shell/toolchain context (Cygwin Perl for Cygwin, etc.).

## `sources/security/openssl/NOTES-POSIX.md`
- **Purpose:** POSIX baseline expectations and feature-test macros.
- **Important symbols/configuration:** Requires POSIX.1-2008-ish functionality; `_POSIX_C_SOURCE=200809L`, `_XOPEN_SOURCE=1`.
- **Dependencies:** libc behavior and compiler mode (`-ansi` can hide APIs).
- **Integration role:** Minimal ABI/API contract for portability.
- **Risks:** Missing typedefs/functions (e.g., Windows `ssize_t` differences) leading to compile issues.
- **Study notes:** Check feature-test macros early when debugging portability regressions.

## `sources/security/openssl/NOTES-UNIX.md`
- **Purpose:** Unix linker/runtime-path behavior and shared-library deployment caveats.
- **Important symbols/configuration:** Linker flag forms (`-Wl,-rpath`, `-R`, `+b`, etc.), `LIBRPATH`, `DT_RPATH` vs `DT_RUNPATH`, `LD_LIBRARY_PATH`.
- **Dependencies:** Compiler-linker coupling, platform-specific loader semantics.
- **Integration role:** Complements install docs for non-default prefix deployments and downstream app linking.
- **Risks:** Runtime load failures due to absent rpath/runpath; accidental wrong lib selection; static-vs-shared linker ambiguity.
- **Study notes:** Prefer portable rpath setup using `$(LIBRPATH)` and platform-appropriate dtags.

## `sources/security/openssl/NOTES-VALGRIND.md`
- **Purpose:** How to run OpenSSL tests under Valgrind/memcheck effectively.
- **Important symbols/configuration:** `EXE_SHELL` wrapper usage, `OPENSSL_ia32cap=":0"` for instruction gating, suppression file `util/valgrind.suppression`.
- **Dependencies:** Valgrind-supported platform, compiled OpenSSL test binaries.
- **Integration role:** Memory-diagnostics workflow doc, including post-4.0 cleanup semantics.
- **Risks:** Misreading “still reachable” as true leaks because `OPENSSL_cleanup()` is no longer auto-armed; false positives without suppressions.
- **Study notes:** Prefer suppression-based handling over forcing cleanup calls in multi-dependency processes.

## `sources/security/openssl/NOTES-VMS.md`
- **Purpose:** OpenVMS-specific build constraints and troubleshooting.
- **Important symbols/configuration:** ODS-5 requirement, DEC/VSI C >= 7.1, directory rename workaround for Perl `canonpath()`, MMS/DCL length limitations, assembler auto-detection behavior.
- **Dependencies:** Perl on VMS, compatible C compiler, optional IA64 assembler setup.
- **Integration role:** Platform adaptation layer for build reliability.
- **Risks:** Path naming quirks breaking configure/build; debug-image flags disrupting tests; incomplete source transfer from foreign filesystems.
- **Study notes:** Validate distribution integrity (`configuration^.h.in`) before deep debugging.

## `sources/security/openssl/NOTES-WINDOWS.md`
- **Purpose:** Full Windows build matrix: MSVC, Embarcadero, MinGW, Cygwin, WSL, and linking/runtime guidance.
- **Important symbols/configuration:** `VC-*` targets, `enable-static-vcruntime`, `OSSL_WINCTX` registry-based dirs, required libs for static linking (`WS2_32`, `ADVAPI32`, etc.), UWP constraints.
- **Dependencies:** Matching Perl to environment, NASM for assembly, Visual Studio tools or MinGW/MSYS2 toolchains.
- **Integration role:** Primary Windows platform playbook and runtime-location model.
- **Risks:** PATH contamination (wrong gcc/perl), missing registry keys when `OSSL_WINCTX` defined, CRLF/NTFS issues in WSL `/mnt/c`.
- **Study notes:** Distinguish native vs hosted outputs; deployment behavior differs significantly.

## `sources/security/openssl/README-FIPS.md`
- **Purpose:** FIPS provider compliance model, installation flow, and validated-version mixing strategy.
- **Important symbols/configuration:** `enable-fips`, `install_fips`, `openssl fipsinstall`, `fipsmodule.cnf`, module artifact (`fips.so`/`fips.dll`), `enable-fips-jitter`.
- **Dependencies:** CMVP certificates/security policy constraints; sometimes dual-source builds (validated provider + newer core).
- **Integration role:** Compliance-critical overlay for provider architecture and release operations.
- **Risks:** Building FIPS provider from non-validated source for compliance use; copying machine-specific `fipsmodule.cnf` where prohibited (notably 3.1.2 install-status handling).
- **Study notes:** Separate “technically works” from “compliant deployment”; security policy is authoritative.

## `sources/security/openssl/README-PROVIDERS.md`
- **Purpose:** Conceptual model for provider-based algorithm dispatch and standard providers.
- **Important symbols/configuration:** Providers: `default`, `legacy`, `fips`, `base`, `null`; API `OSSL_PROVIDER_load/unload`; config-driven activation via `config(5)`.
- **Dependencies:** `libcrypto` provider framework, OpenSSL config system.
- **Integration role:** Core architecture explainer for post-3.0 algorithm selection behavior.
- **Risks:** Loading non-default providers without explicitly loading `default` can unexpectedly hide algorithms; legacy provider use can re-enable weak crypto.
- **Study notes:** Always reason about provider set per library context, not just per process.

## `sources/security/openssl/README-QUIC.md`
- **Purpose:** Entry guide for OpenSSL QUIC usage, resources, and FAQ.
- **Important symbols/configuration:** QUIC support timeline (client from 3.2, server from 3.5), `openssl s_client -quic -alpn ...`, demo paths (`demos/http3`, `demos/quic/server`), `openssl-quic(7)`.
- **Dependencies:** UDP/ALPN-capable peer, optional external HTTP/3 library (e.g., nghttp3 demos).
- **Integration role:** Orientation doc linking API/manpage/design demos for QUIC adoption.
- **Risks:** Expecting `openssl s_server` to support QUIC (it does not); assuming OpenSSL directly implements HTTP/3 semantics.
- **Study notes:** Start from guide + demos, then move to `openssl-quic(7)` for API deltas vs TLS.

