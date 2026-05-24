# Research: sources/desktop/qtbase/src/corelib/global/qoperatingsystemversion_darwin.mm

Source group: `group-014198-4aae5a0fbc4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/global/qnumeric.h`
- **Purpose:** Public numeric utility header for floating-point classification, NaN/Inf constants, overflow-safe integer arithmetic, rounding, fuzzy comparisons, and null/abs helpers.
- **Important symbols/config:** `qIsInf/qIsNaN/qIsFinite`, `qFpClassify`, `qAddOverflow/qSubOverflow/qMulOverflow` (runtime + compile-time constant overloads), `qRound/qRound64`, `qFuzzyCompare`, `qFuzzyIsNull`, `Q_NUMERIC_USE_GCC_OVERFLOW_BUILTINS`, `Q_INTRINSIC_MUL_OVERFLOW64`, MSVC carry/mul intrinsics.
- **Dependencies:** `qtypes.h`, `qminmax.h`, `q20type_traits.h`, `<limits>`, compiler/CPU macros from Qt config and processor detection.
- **Integration role:** Foundation for safe arithmetic and FP handling used across QtCore; private helpers in `QtPrivate` back public APIs and constexpr paths.
- **Risks:** Complex overflow logic is architecture/compiler-branch-heavy; correctness depends on two’s complement and intrinsic availability assumptions; fuzzy comparisons can be misused near zero (partly addressed by private `fuzzyCompare`).
- **Study notes:** Follow flow in order: builtins/intrinsics fast paths, then generic fallbacks; pay attention to `qCheckedFPConversionToInteger` assertions and constant-evaluated branches.

## `sources/desktop/qtbase/src/corelib/global/qnumeric_p.h`
- **Purpose:** Private numeric implementation helpers wrapping std math behavior and safe conversion from `double` to integral/FP targets with overflow/underflow signaling.
- **Important symbols/config:** `qnumeric_std_wrapper::*`, `qt_inf/qt_qnan/qt_snan`, `convertDoubleTo<T>`, SSE/AVX512 conversion fast paths, `qt_saturate` (via `q26::saturating_cast`).
- **Dependencies:** `qnumeric.h`, `qsimd.h`, `qglobal_p.h`, `<cmath>`, `<limits>`, platform macros (`Q_OS_QNX`, `__SSE2__`, `__AVX512F__`).
- **Integration role:** Backend utilities for numeric conversion behavior where UB/precision loss must be controlled, likely consumed by parsers/serialization and type-conversion code.
- **Risks:** Conversion edge-cases are subtle (NaN precondition, precision-upgrade policy, float underflow handling); inline asm paths are toolchain-sensitive.
- **Study notes:** Compare signed vs unsigned `convertDoubleTo` logic first, then read SIMD conversion branch comments for rationale.

## `sources/desktop/qtbase/src/corelib/global/qoperatingsystemversion.cpp`
- **Purpose:** Core implementation and docs for `QOperatingSystemVersion`; computes current OS version on non-Darwin/non-Windows and provides name/comparison helpers.
- **Important symbols/config:** `QOperatingSystemVersionBase::current/current_impl/compare/name`, Android RELEASE parsing + SDK fallback table, OHOS JS gateway extraction, static version constants.
- **Dependencies:** `qoperatingsystemversion.h`, platform-private headers (`qjnihelpers_p.h`, `qcore_ohos_p.h`, Darwin/Win split files), `QVersionNumber`.
- **Integration role:** Central OS-version abstraction used for feature gating and runtime platform checks.
- **Risks:** Android API mapping table is finite and can lag new API levels; unknown components represented as `-1` can make comparisons non-intuitive; multiple OS types are intentionally unordered.
- **Study notes:** Understand `compareVersionComponents` behavior (`-1` treated as “don’t decide”); read docs on type-aware comparisons to avoid misuse.

## `sources/desktop/qtbase/src/corelib/global/qoperatingsystemversion.h`
- **Purpose:** Public API and compatibility layering for OS type/version representation and comparison.
- **Important symbols/config:** `QOperatingSystemVersionBase`, `QOperatingSystemVersion`, `OSType`, `currentType()`, partial ordering (`unordered` across different OS types), many static known-version constants.
- **Dependencies:** `qglobal.h`, `qcompare.h`, `qversionnumber.h`, Qt version feature macros (`QT_VERSION`, `QT_CORE_INLINE_SINCE`, removal guards).
- **Integration role:** Stable ABI/API façade with Qt6→Qt7 transition scaffolding.
- **Risks:** Dual enum/class compatibility paths can confuse maintainers; OS-specific constants must stay synchronized between declarations and docs.
- **Study notes:** Track the preprocessor branches carefully (`QT_VERSION < 7`, `QT_BOOTSTRAPPED`) to understand which symbols exist in each build mode.

## `sources/desktop/qtbase/src/corelib/global/qoperatingsystemversion_darwin.mm`
- **Purpose:** Darwin-specific `current_impl()` that works around macOS compatibility-mode version spoofing.
- **Important symbols/config:** `NSProcessInfo.operatingSystemVersion`, `SYSTEM_VERSION_COMPAT=0`, optional `/usr/sbin/sysctl kern.osproductversion` fallback.
- **Dependencies:** Foundation, Qt mac private utilities (`qcore_mac_p.h`), optionally `QProcess` when not bootstrapped.
- **Integration role:** Ensures Qt returns real macOS major versions (11+) even when host process SDK compatibility masks them as 10.16.
- **Risks:** Fallback depends on spawning `sysctl`; unavailable in bootstrapped/no-process configs.
- **Study notes:** The compatibility comment explains plugin-hosting edge cases; this file is key to correct macOS version gating.

## `sources/desktop/qtbase/src/corelib/global/qoperatingsystemversion_p.h`
- **Purpose:** Private declaration bridge for platform internals of OS version detection.
- **Important symbols/config:** `qWindowsVersionInfo()` declaration under `Q_OS_WIN`.
- **Dependencies:** `qoperatingsystemversion.h`, `qglobal_p.h`, `qt_windows.h` for Windows.
- **Integration role:** Shared private contract between generic and Windows-specific implementation units.
- **Risks:** Private header stability is not guaranteed; consumers outside Qt internals should not depend on it.
- **Study notes:** Minimal but important for separating public API from platform plumbing.

## `sources/desktop/qtbase/src/corelib/global/qoperatingsystemversion_win.cpp`
- **Purpose:** Windows-specific retrieval of actual OS version/build via `RtlGetVersion`.
- **Important symbols/config:** `determineWinOsVersion()`, dynamic load of `ntdll!RtlGetVersion`, `qWindowsVersionInfo()`, debug-only `QT_WINVER_OVERRIDE`.
- **Dependencies:** `qt_windows.h`, `qoperatingsystemversion_win_p.h`, environment helpers.
- **Integration role:** Supplies trustworthy Windows version/build (avoids `GetVersionEx` shimming issues).
- **Risks:** Dynamic API lookup can fail (returns zeroed struct); debug override path has dead-code smell (`result` edits not returned), worth auditing.
- **Study notes:** Read with Microsoft versioning context: Qt intentionally bypasses manifest-sensitive APIs.

## `sources/desktop/qtbase/src/corelib/global/qoperatingsystemversion_win_p.h`
- **Purpose:** Windows-private header for OS version helper declaration.
- **Important symbols/config:** `OSVERSIONINFOEX qWindowsVersionInfo();`.
- **Dependencies:** `qglobal_p.h`, `qt_windows.h`.
- **Integration role:** Internal interface consumed by Windows implementation and possibly nearby platform code.
- **Risks:** None beyond private-API volatility.
- **Study notes:** Companion to `_win.cpp`; keep signatures synchronized.

## `sources/desktop/qtbase/src/corelib/global/qoverload.h`
- **Purpose:** Overload-resolution helpers for function pointers, especially Qt signal/slot connections.
- **Important symbols/config:** `QOverload`, `QConstOverload`, `QNonConstOverload`, inline variables `qOverload/qConstOverload/qNonConstOverload`; macro set for overloaded macro dispatch (`QT_OVERLOADED_MACRO`).
- **Dependencies:** `qtconfigmacros.h`, template type deduction.
- **Integration role:** Ergonomic compile-time selector for ambiguous overloads in user and Qt code.
- **Risks:** Misuse with wrong signature yields template errors that can be hard to read.
- **Study notes:** `operator()` and `of()` are equivalent selectors; qdoc branch shows intended API surface.

## `sources/desktop/qtbase/src/corelib/global/qoverload.qdoc`
- **Purpose:** Documentation for overload helper functions.
- **Important symbols/config:** Describes `qOverload`, `qConstOverload`, `qNonConstOverload` usage with snippets.
- **Dependencies:** QDoc system and referenced snippets.
- **Integration role:** User-facing guidance for modern typed signal/slot connection patterns.
- **Risks:** If snippets drift from implementation, docs become misleading.
- **Study notes:** Pairs directly with `qoverload.h`; no runtime logic.

## `sources/desktop/qtbase/src/corelib/global/qprocessordetection.h`
- **Purpose:** Compile-time processor/endianness/pointer-size detection macros.
- **Important symbols/config:** `Q_PROCESSOR_*`, `Q_BYTE_ORDER`, `Q_BIG_ENDIAN/Q_LITTLE_ENDIAN`, `QT_POINTER_SIZE`, `Q_PROCESSOR_WORDSIZE`; large architecture dispatch.
- **Dependencies:** Compiler predefined macros for all supported architectures.
- **Integration role:** Core preprocessor foundation used by SIMD, numerics, platform abstractions, and build configuration.
- **Risks:** Incorrect macro detection causes widespread miscompilation; architecture additions must update related configure tests.
- **Study notes:** Treat as critical infrastructure; understand fallback byte-order and pointer-size detection branches.

## `sources/desktop/qtbase/src/corelib/global/qprocessordetection.qdoc`
- **Purpose:** Documentation for processor detection macros and endian constants.
- **Important symbols/config:** Descriptions of `Q_PROCESSOR_*`, `Q_BYTE_ORDER`, `QT_POINTER_SIZE`.
- **Dependencies:** QDoc and snippet references.
- **Integration role:** Canonical user docs for architecture-conditional code in Qt apps/libraries.
- **Risks:** Doc lag when new macros/architectures are introduced.
- **Study notes:** Use alongside header to validate documented vs actual macro set.

## `sources/desktop/qtbase/src/corelib/global/qrandom.cpp`
- **Purpose:** Implementation of system RNG access, fallback RNG, global/system generator lifecycle, thread-safety, and initial random seed path.
- **Important symbols/config:** `QRandomGenerator::SystemGenerator`, OS-specific `fillBuffer` (`getentropy`, `/dev/urandom`, `SystemFunction036`), fallback mechanisms (`rand_s`, `arc4random_buf`, seed-seq entropy mix), `qt_randomdevice_control`, global double-checked init and mutex.
- **Dependencies:** `qrandom.h/qrandom_p.h`, `qsimd`, OS APIs (`getauxval`, entropy syscalls, Windows crypto API), atomics/mutex.
- **Integration role:** Security-sensitive randomness backbone for QtCore (`QRandomGenerator::system/global/securelySeeded`).
- **Risks:** Fallback quality varies by platform/path; non-cryptographic fallback on some systems; complexity around early init and debug/test control flags.
- **Study notes:** Follow generation pipeline: control flags -> system RNG -> fallback fill; read comments on entropy assumptions and thread-safe global initialization.

## `sources/desktop/qtbase/src/corelib/global/qrandom.h`
- **Purpose:** Public API for deterministic and system-seeded random generation (`QRandomGenerator`, `QRandomGenerator64`).
- **Important symbols/config:** `generate/generate64/generateDouble`, bounded overloads, `fillRange`, seed/discard, `system/global/securelySeeded`, MT engine typedef and storage union.
- **Dependencies:** STL `<random>`, Qt algorithms/bit helpers (`qCountLeadingZeroBits`), implementation in `qrandom.cpp`.
- **Integration role:** Main random interface used by Qt and applications for both PRNG and OS-backed RNG.
- **Risks:** Bounded methods assume valid ranges (`Q_ASSERT` only in debug); copying `global/system` has special semantics that can surprise users.
- **Study notes:** `bounded(quint64)` rejection-sampling loop is important for unbiased ranges.

## `sources/desktop/qtbase/src/corelib/global/qrandom_p.h`
- **Purpose:** Private controls and internal enums for random subsystem behavior.
- **Important symbols/config:** `QRandomGeneratorControl` flags (`UseSystemRNG`, `SkipSystemRNG`, `SetRandomData`), `RNGType`, `qt_randomdevice_control`, `qt_initial_random_value()`.
- **Dependencies:** `qglobal_p.h`, `qsimd_p.h`, `qrandom.h`.
- **Integration role:** Internal test/control channel and shared constants for `qrandom.cpp`.
- **Risks:** Misuse of control flags can degrade randomness guarantees (intended for internal/testing).
- **Study notes:** External code should not depend on this private interface.

## `sources/desktop/qtbase/src/corelib/global/qsimd.cpp`
- **Purpose:** Runtime CPU feature detection and initialization across ARM/MIPS/LoongArch/x86, including OS/ABI checks and feature gating.
- **Important symbols/config:** `detectProcessorFeatures()` variants, x86 CPUID/XGETBV paths, `qt_cpu_features`, `qDetectCpuFeatures`, `qCpuHasFeature` infrastructure, `QT_NO_CPU_FEATURE` env filtering.
- **Dependencies:** `qsimd_p.h`, architecture-specific intrinsics/asm, OS APIs (`getauxval`, `sysctl`, Windows processor feature queries), generated x86 tables.
- **Integration role:** Central runtime SIMD capability source used by optimized code paths across Qt.
- **Risks:** Early-init low-level code is brittle; incorrect feature/XSave checks can cause illegal instructions; environment override can mask features.
- **Study notes:** For x86, understand CPUID leaf mapping + XCR0 state filtering; for ARM, distinguish compile-time vs runtime detection fallbacks.

## `sources/desktop/qtbase/src/corelib/global/qsimd.h`
- **Purpose:** Public compile-time SIMD capability header and intrinsic includes.
- **Important symbols/config:** `QT_COMPILER_USES(feature)` and `QT_COMPILER_USES_*` defines for neon/sve/mips/lsx/lasx/sse/avx families; MSVC macro normalization.
- **Dependencies:** `qglobal.h`, processor/compiler macros, intrinsic headers.
- **Integration role:** Lets code conditionally compile SIMD-specific code when compiler already targets those ISAs.
- **Risks:** Compile-time “uses” does not equal runtime availability on all deployment targets; misuse can produce unsupported instructions.
- **Study notes:** Pair with `qsimd_p.h` when runtime dispatch is needed.

## `sources/desktop/qtbase/src/corelib/global/qsimd_p.h`
- **Purpose:** Private SIMD runtime-dispatch infrastructure and feature macros.
- **Important symbols/config:** `QT_COMPILER_SUPPORTS`, `QT_COMPILER_SUPPORTS_HERE`, `QT_FUNCTION_TARGET`, `qCpuFeatures()`, `qCpuHasFeature(feature)`, alignment helper macros, feature enums for non-x86.
- **Dependencies:** `qglobal_p.h`, `qsimd.h`, generated x86 private header, atomics.
- **Integration role:** Internal contract for writing portable SIMD-dispatched implementations in Qt.
- **Risks:** Complex compiler-specific macro logic; accidental intrinsic use outside targeted functions can break builds/runtime.
- **Study notes:** Read the long strategy comment (TU split vs function-target dispatch); it is the design guide for SIMD call-site patterns.

## `sources/desktop/qtbase/src/corelib/global/qsimd_x86.cpp`
- **Purpose:** Generated x86 feature metadata/tables used by `qsimd.cpp`.
- **Important symbols/config:** Feature name strings/indices, CPUID locator table, architecture feature aggregates, XSave requirement mappings.
- **Dependencies:** `qsimd_x86_p.h`; consumed by runtime detector.
- **Integration role:** Data-driven mapping from CPUID bits to Qt feature bitset and architecture labels.
- **Risks:** Generated content must stay synced with detector logic and compiler macro expectations.
- **Study notes:** Not hand-edited; regenerate via `util/x86simdgen` when feature sets change.

## `sources/desktop/qtbase/src/corelib/global/qsimd_x86_p.h`
- **Purpose:** Generated x86 private definitions: feature bits, architecture masks, target strings, compile-time detected feature mask.
- **Important symbols/config:** `cpu_feature_*` bit macros, `cpu_*` architecture composites, `QT_FUNCTION_TARGET_STRING_*`, `_compilerCpuFeatures`, C++ enums.
- **Dependencies:** Standard integer types; included by x86 SIMD internals.
- **Integration role:** Canonical x86 feature vocabulary shared by runtime detection and function-targeting macros.
- **Risks:** Any mismatch with compiler-supported target strings or CPUID interpretation affects dispatch correctness.
- **Study notes:** Treat as generated ABI-like metadata; edits should happen in generator inputs, not here.

## `sources/desktop/qtbase/src/corelib/global/qstdlibdetection.h`
- **Purpose:** Detect active C++ standard library implementation at compile time.
- **Important symbols/config:** `Q_STL_LIBCPP`, `Q_STL_LIBSTDCPP`, `Q_STL_MSSTL`, `Q_STL_DINKUMWARE`, etc.; hard error on unknown STL.
- **Dependencies:** `qtconfiginclude.h`, `<version>`/`<utility>`, compiler/STL predefined macros.
- **Integration role:** Enables STL-implementation-specific compatibility workarounds elsewhere in Qt.
- **Risks:** New/changed STL macro conventions can trigger “Unknown std library” build failures.
- **Study notes:** Priority order is explicitly “most to least authoritative”; preserve ordering when extending.

## `sources/desktop/qtbase/src/corelib/global/qswap.h`
- **Purpose:** Qt generic swap helper mirroring ADL-friendly `std::swap` pattern, plus internal pointer-swap micro-optimization.
- **Important symbols/config:** `qSwap(T&,T&)` with `noexcept(std::is_nothrow_swappable_v<T>)`, `qt_ptr_swap`.
- **Dependencies:** `<type_traits>`, `<utility>`, Qt config macros.
- **Integration role:** Utility used in template/generic Qt code where ADL swap behavior is desired.
- **Risks:** Minimal; behavior intentionally delegates to ADL/`std::swap`.
- **Study notes:** `qt_ptr_swap` is private optimization and intentionally undocumented.

## `sources/desktop/qtbase/src/corelib/global/qswap.qdoc`
- **Purpose:** Documentation for `qSwap` usage and rationale.
- **Important symbols/config:** Explains ADL swap idiom, when to prefer member swap vs `std::swap`.
- **Dependencies:** QDoc.
- **Integration role:** User guidance for writing generic, swap-correct Qt/C++ code.
- **Risks:** None in code; only doc drift risk.
- **Study notes:** Good quick reference for swap best-practice ordering in Qt context.

