# Research: sources/security/openssl/Configurations/00-base-templates.conf

Source group: `group-026786-04534b537316`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [00-base-templates.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/00-base-templates.conf)
- Purpose: defines foundational template targets (`DEFAULTS`, `BASE_common`, `BASE_unix`, `BASE_Windows`, `BASE_VMS`) that most concrete platforms inherit.
- Important symbols/configuration: dynamic `defines/includes/lflags/ex_libs` closures keyed by `%disabled` and `%withargs`; default tool commands (`CC`, `AR`, `RANLIB`, `RC`); PIE behavior via `bin_cflags/bin_lflags`.
- Dependencies: relies on Configure-time globals/functions (`%disabled`, `%withargs`, `%config`, `which`, `add`, `quotify`).
- Integration role: provides shared defaults so higher-level target files only override platform-specific deltas.
- Risks: dynamic/static toggle logic (`*-dynamic`) is easy to misread; implicit Unix defaults and legacy comments (“will disappear”) can cause stale assumptions.
- Study notes: trace inheritance first (`inherit_from`) before reading leaf targets; evaluate closures with actual `Configure` options to understand final flags.

### [10-main.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/10-main.conf)
- Purpose: primary platform matrix for OpenSSL builds across Unix, Windows, VMS, BSD, Linux, AIX, Solaris, etc.
- Important symbols/configuration: helper probes (`vc_win64a_info`, `vc_win32_info`, `vc_wince_info`, `vms_info`), extensive `inherit_from` chains, per-target `bn_ops`, `asm_arch`, `perlasm_scheme`, `shared_target`, thread/dso schemes.
- Dependencies: consumes base templates from `00-base-templates.conf`, shell/tool availability (`nasm`, `cl`, `ias`), and environment variables for WinCE/VMS cases.
- Integration role: central source of target-specific compiler/linker/ABI behavior used by `Configure` to emit `configdata.pm` and build templates.
- Risks: tool auto-detection failures can hard-stop configure; deep inheritance can hide effective flag sources; legacy targets/comments may not be actively tested.
- Study notes: inspect family templates first (`linux-generic*`, `VC-*common`, `darwin-common`, `vms-generic`), then architecture leaf targets.

### [15-android.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/15-android.conf)
- Purpose: Android-specific target logic with NDK discovery and per-ABI settings.
- Important symbols/configuration: `android_ndk()` computes sysroot/API/toolchain flags; `%triplet` arch mapping; target set (`android-arm`, `android-arm64`, `android-x86*`, `android-riscv64`, compatibility aliases).
- Dependencies: requires `ANDROID_NDK_ROOT`/`ANDROID_NDK`, optional `CROSS_SYSROOT`, tool presence (`clang`, `llvm-ar`, `gcc`), NDK metadata files.
- Integration role: injects Android-aware `cflags/cppflags/bn_ops` into `linux-generic32`-derived templates and enforces PIE for binaries.
- Risks: brittle parsing across old/new NDK layouts; deprecated arches (mips/mips64) are historical; API inference can fail if metadata differs.
- Study notes: verify actual NDK version/path first, then inspect resolved `CC`, `--sysroot`, and `__ANDROID_API__` in configured output.

### [15-ios.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/15-ios.conf)
- Purpose: iOS and iOS Simulator target definitions, favoring modern `xcrun` workflows with legacy cross fallbacks.
- Important symbols/configuration: `ios-common` disables `async`; `*-xcrun` targets set `CC` via SDK selectors; per-arch `cflags`, `bn_ops`, `asm_arch`, `perlasm_scheme`.
- Dependencies: needs usable Xcode toolchain (`xcrun`), or legacy `CROSS_TOP/CROSS_SDK/CROSS_COMPILE` env vars.
- Integration role: reuses `darwin-common` while specializing SDK/arch behavior for Apple mobile platforms.
- Risks: legacy cross targets are env-sensitive; old simulator arch (`i386`) is retained for compatibility and may be obsolete in modern toolchains.
- Study notes: treat `*-xcrun` as canonical path; use cross variants only when SDK resolution is unavailable.

### [50-cppbuilder.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-cppbuilder.conf)
- Purpose: Embarcadero C++Builder Windows targets (`BC-32`, `BC-64`).
- Important symbols/configuration: toolchain commands (`bcc32c/bcc64`, `ilink32/64`, `tlib`, `brcc32`), custom dep-generation (`cpp32/cpp64 -Sx -Hp`), win shared settings.
- Dependencies: requires BDS toolchain layout (`$(BDS)` include/lib paths), `BASE_Windows` inheritance, optional sockets.
- Integration role: alternative non-MSVC Windows build path with explicit linker/archive semantics.
- Risks: high toolchain specificity and path assumptions; split runtime libs by shared/thread mode are easy to misconfigure.
- Study notes: validate `$(BDS)` paths and chosen runtime library tuple before build.

### [50-djgpp.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-djgpp.conf)
- Purpose: DOS/DJGPP community-supported target.
- Important symbols/configuration: `WATT_ROOT` include/lib usage, `sys_id => MSDOS`, `perlasm_scheme => a.out`, `bn_ops => BN_LLONG`.
- Dependencies: GCC + Watt-32 networking stack (`-lwatt`).
- Integration role: narrow legacy platform support entry.
- Risks: explicitly non-committed support; likely low CI coverage.
- Study notes: confirm Watt-32 environment before troubleshooting OpenSSL-specific issues.

### [50-haiku.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-haiku.conf)
- Purpose: Haiku OS targets (`haiku-common`, `haiku-x86`, `haiku-x86_64`).
- Important symbols/configuration: includes Haiku compatibility header (`os-dep/haiku.h`), pthread and network linkage, GNU shared model.
- Dependencies: `BASE`-style Unix tools (`cc`, `ar`), Haiku networking library (`-lnetwork`).
- Integration role: Haiku-specific adaptation on top of Unix-like build behavior.
- Risks: forced include file can mask portability issues; likely limited test surface.
- Study notes: watch compile effects of injected `-include .../haiku.h`.

### [50-masm.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-masm.conf)
- Purpose: experimental Win64 MASM variant (`VC-WIN64A-masm`) as alternative to NASM.
- Important symbols/configuration: overrides assembler tool/flags to `ml64`, keeps `VC-WIN64-common` inheritance.
- Dependencies: Visual Studio MASM availability and compatible perlasm output.
- Integration role: niche override target for users constrained to MASM.
- Risks: maintainers explicitly warn about version-fragility; production recommendation is NASM-based targets.
- Study notes: treat as fallback/debug path, not default deployment target.

### [50-nonstop.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-nonstop.conf)
- Purpose: HPE NonStop target family composed from many orthogonal templates (arch/env, data model, float mode, threading model).
- Important symbols/configuration: `nonstop-common` baseline plus combinators like `nonstop-archenv-*`, `nonstop-ilp32/lp64-*`, `nonstop-*-float-*`, model variants (`put`, `klt`), final assembled targets (`nonstop-nsx*`, `nonstop-nse*`).
- Dependencies: NonStop `c99` driver and linker-flavor-specific flags (`-Wld/-Weld/-Wxld`), runtime libs (`-lrld`, optional `-lput/-lklt`).
- Integration role: demonstrates heavy multi-template composition to represent platform matrix without duplicating full target entries.
- Risks: combinatorial complexity; correctness depends on merge order and linker-flag compatibility; snippet appears partial, so full file context matters.
- Study notes: map each final target to its inherited component templates to understand effective flags.

### [50-os390.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-os390.conf)
- Purpose: minimal OS/390 Unix target for EBCDIC environment.
- Important symbols/configuration: `CHARSET_EBCDIC`, `B_ENDIAN`, `bn_ops => THIRTY_TWO_BIT RC4_CHAR`.
- Dependencies: base Unix-like toolchain (`cc`) and `BASE_unix` inheritance.
- Integration role: legacy mainframe compatibility profile.
- Risks: thread scheme unknown; likely sparse validation in modern pipelines.
- Study notes: EBCDIC assumptions are the key behavioral difference to keep in mind.

### [50-vms-x86_64.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-vms-x86_64.conf)
- Purpose: OpenVMS cross target to produce x86_64 binaries from IA64 host context.
- Important symbols/configuration: `vms-x86_64-cross-ia64`, `CC => XCC`, setup hook `@SYS$MANAGER:X86_XTOOLS$SYLOGIN.COM`.
- Dependencies: `vms-generic` base and external VMS cross-tool environment initialization.
- Integration role: specialized cross-compilation entry that does not follow typical Unix cross conventions.
- Risks: build depends on external system script/toolchain readiness; hard to reproduce outside VMS setups.
- Study notes: verify `setup_commands` side effects before diagnosing compile/link failures.

### [50-win-clang-cl.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-win-clang-cl.conf)
- Purpose: Windows-on-Arm64 targets using `clang-cl` and clang-based asm flow.
- Important symbols/configuration: targets `VC-WIN64-CLANGASM-ARM` and `VC-CLANG-WIN64-CLANGASM-ARM`, `--target=arm64-pc-windows-msvc`, `perlasm_scheme => win64`.
- Dependencies: `VC-noCE-common`, `clang-cl.exe`, Arm64 MSVC-compatible toolchain.
- Integration role: bridges OpenSSL Windows configs to clang-cl Arm64 builds while preserving Windows ABI.
- Risks: subtle differences between cl and clang-cl diagnostics/flags; duplicate similar targets can confuse selection.
- Study notes: choose target based on desired C compiler (`cl`-style inherited vs explicit `CC=clang-cl`).

### [50-win-hybridcrt.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-win-hybridcrt.conf)
- Purpose: defines HybridCRT variants for Win32/Win64A that statically link runtime/STL but dynamically link UCRT.
- Important symbols/configuration: helper `remove_from_flags()`, targets `VC-WIN32-HYBRIDCRT` and `VC-WIN64A-HYBRIDCRT`, `/NODEFAULTLIB:libucrt*.lib /DEFAULTLIB:ucrt*.lib`.
- Dependencies: inherits `VC-WIN32` / `VC-WIN64A`; depends on MSVC linker library selection behavior.
- Integration role: policy override for CRT linkage footprint/compatibility tradeoff.
- Risks: regex flag stripping can be brittle if upstream flag formatting changes; CRT mismatch errors can be non-obvious.
- Study notes: inspect final `cflags`/`lflags` in `configdata.pm` to confirm expected `/MT*` and UCRT import usage.

### [50-win-onecore.conf](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/50-win-onecore.conf)
- Purpose: Windows OneCore and UWP target set, including ARM variants.
- Important symbols/configuration: `UWP_info()` probes installed Windows SDK version via PowerShell; OneCore targets add `OPENSSL_SYS_WIN_CORE`, drop `kernel32.lib`; UWP targets add `/APPCONTAINER` and disable console/stdio/async/uplink (+ possible asm disable).
- Dependencies: MSVC environment, Windows SDK registry availability, onecore/WindowsApp import libs.
- Integration role: constrains OpenSSL features/linkage to OneCore/UWP API contracts.
- Risks: registry parsing and SDK version assumptions may fail in nonstandard environments; feature disables can surprise downstream apps.
- Study notes: check computed `disable` list for UWP first when features appear missing.

### [INTERNALS.Configure](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/INTERNALS.Configure)
- Purpose: internal design notes for Configure’s conditional parsing of `build.info`.
- Important symbols/configuration: skip-stack state model (`-2,-1,0,1,2`) with worked IF/ELSIF/ELSE/ENDIF transitions.
- Dependencies: conceptual dependency on `Configure` parser implementation.
- Integration role: debugging aid for contributors modifying condition-handling logic.
- Risks: doc can drift from code if parser changes; examples are illustrative, not executable tests.
- Study notes: use this as mental model when a `build.info` conditional seems ignored/skipped unexpectedly.

### [README-design.md](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/README-design.md)
- Purpose: architecture doc for the unified build data flow from `build.info` to `%unified_info` to template-generated build rules.
- Important symbols/configuration: canonical variable families (`PROGRAMS/LIBS/MODULES/SOURCE/DEPEND/INCLUDE/GENERATE`), `%unified_info` schema, rule-generator function contracts (`src2obj`, `obj2lib`, `obj2shlib`, etc.).
- Dependencies: relies on Configure digestion and `Configurations/common.tmpl` orchestration.
- Integration role: core reference for extending build metadata and templates safely.
- Risks: examples are simplified; real tree has more conditional/target-specific complexity.
- Study notes: best starting point before touching `build.info` semantics or template APIs.

### [README.md](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/README.md)
- Purpose: top-level reference for configuration targets, unified build system, and helper scripts in `Configurations/`.
- Important symbols/configuration: comprehensive target key glossary (`inherit_from`, flags, `thread_scheme`, `dso_scheme`, `shared_target`, `bn_ops`, etc.), inheritance behavior, build.info language, template function requirements.
- Dependencies: cross-references Configure, build templates, and checker scripts.
- Integration role: normative documentation for how platform `.conf` data is interpreted and merged.
- Risks: breadth can hide subtle caveats; some noted fields are “future use / not implemented yet.”
- Study notes: treat as spec baseline, then verify edge behavior in actual Configure code when uncertain.

### [common0.tmpl](/home/sansha/Github/learn_archlinux/sources/security/openssl/Configurations/common0.tmpl)
- Purpose: shared template snippet that computes `@generated` file list for the active build.
- Important symbols/configuration: builds `%generatables` from `sources`, `shared_sources` (if shared enabled), and `depends`; filters by presence in `unified_info{generate}`; appends script outputs.
- Dependencies: consumes `%unified_info` and `%disabled` prepared by Configure/template context.
- Integration role: avoids generating irrelevant files by deriving a target-specific generated-source set before emitting build rules.
- Risks: logic is intentionally heuristic (“usually generated”); incorrect dependency metadata can over/under-generate.
- Study notes: when generation rules seem missing, inspect `depends/sources/shared_sources/generate` membership path that feeds `@generated`.

