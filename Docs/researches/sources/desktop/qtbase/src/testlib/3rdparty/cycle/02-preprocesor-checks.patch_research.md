# Research: sources/desktop/qtbase/src/testlib/3rdparty/cycle/02-preprocesor-checks.patch

Source group: `group-014703-eb30ee7d00b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/00-include-guard.patch`
- **Purpose:** Adds a conventional include guard to `cycle_p.h` (`QBENCHLIB_CYCLE_H`).
- **Important symbols/config:** Introduces `#ifndef/#define QBENCHLIB_CYCLE_H` at top and matching `#endif` at end.
- **Dependencies:** None beyond C preprocessor behavior.
- **Integration role:** Makes vendored `cycle_p.h` safe against multiple inclusion in Qt’s testlib build graph.
- **Risks:** Low; mainly prevents ODR/redefinition errors.
- **Study notes:** This patch is foundational; later patches assume stable header boundaries.

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/01-rename-ticks.patch`
- **Purpose:** Avoids global type-name collisions by remapping `ticks` to `CycleCounterTicks`.
- **Important symbols/config:** `#define ticks CycleCounterTicks` near top; `#undef ticks` before header end.
- **Dependencies:** Relies on preprocessor macro substitution across all architecture blocks in `cycle_p.h`.
- **Integration role:** Isolates upstream generic identifier from Qt/internal namespace pressure.
- **Risks:** Macro-based renaming can surprise debuggers or external includes if header discipline is broken.
- **Study notes:** Works best paired with strict include wrapper usage (`cycle_include_p.h`).

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/02-preprocesor-checks.patch`
- **Purpose:** Wraps MSVC-specific counter blocks with explicit `_MSC_VER` guards.
- **Important symbols/config:** Adds outer `#ifdef _MSC_VER` around `_M_IX86` and `_M_AMD64/_M_X64` checks.
- **Dependencies:** Prevents non-MSVC compilers from evaluating MSVC-only macros/includes (`windows.h`, `intrin.h`).
- **Integration role:** Improves cross-toolchain portability and warning cleanliness in mixed compiler environments.
- **Risks:** Very low; logic equivalent on MSVC, safer elsewhere.
- **Study notes:** Defensive preprocessing is important in heavily architecture-conditional headers.

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/03-parisc-compile.patch`
- **Purpose:** Fixes PA-RISC branch so `HAVE_TICK_COUNTER` is only set for compiling GNU path.
- **Important symbols/config:** Moves `INLINE_ELAPSED` + `HAVE_TICK_COUNTER` into `__GNUC__` branch; disables alternate branch with `#elif 0 // Doesn't compile`.
- **Dependencies:** Affects `__hppa__`/`__hppa` logic and fallback `<machine/inline.h>` path.
- **Integration role:** Prevents false-positive capability definition when non-working PA-RISC branch is selected.
- **Risks:** On non-GNU PA-RISC, counter support is intentionally unavailable rather than broken.
- **Study notes:** This is a correctness-over-coverage portability patch.

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/LICENSE.txt`
- **Purpose:** Provides MIT license text for bundled Cycle code.
- **Important symbols/config:** Standard MIT permission + warranty disclaimer.
- **Dependencies:** Legal metadata consumed by compliance/release workflows.
- **Integration role:** Establishes redistribution terms for third-party source in Qt testlib.
- **Risks:** None technical; compliance risk if not shipped with binaries/sources where required.
- **Study notes:** Matches attribution metadata in `qt_attribution.json` and `REUSE.toml`.

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/REUSE.toml`
- **Purpose:** REUSE/SPDX annotations for licensing automation.
- **Important symbols/config:** `cycle_p.h` marked MIT; `*.patch` marked CC0-1.0 with copyright “None”.
- **Dependencies:** REUSE tooling and SPDX-aware scanners.
- **Integration role:** Enables machine-readable, per-file license compliance in Qt source tree.
- **Risks:** Misannotation could create license-reporting inaccuracies.
- **Study notes:** Separation of upstream code license vs local patch license is explicit and clean.

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/cycle_include_p.h`
- **Purpose:** Qt-local wrapper for safe inclusion of `cycle_p.h` with warning suppression.
- **Important symbols/config:** `QBENCHLIB_INCLUDING_CYCLE_P`, `QT_WARNING_PUSH/POP`, disables `-Wundef` for Clang/GCC, include guard `QBENCHLIB_CYCLE_INCLUDE_H`.
- **Dependencies:** `QtCore/qcompilerdetection.h` and Qt warning macros.
- **Integration role:** Canonical include entrypoint; enforces integration contract and limits warning noise from vendored code.
- **Risks:** If consumers include `cycle_p.h` directly, wrapper protections are bypassed and compile may fail by design.
- **Study notes:** Added in 2025 (KDAB author) as a maintenance shim around upstream-style C header.

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/cycle_p.h`
- **Purpose:** Architecture/OS-specific high-resolution tick counter abstraction for benchmarking (`getticks`, `elapsed`).
- **Important symbols/config:** `ticks` macro aliasing, `INLINE_ELAPSED`, `HAVE_TICK_COUNTER`, optional `TIME_MIN`; many feature macros (`HAVE_GETHRTIME`, `HAVE_CLOCK_GETTIME`, ARM/IA64/x86 defines, etc.); hard error unless included via wrapper.
- **Dependencies:** Platform headers/intrinsics/asm (`sys/time.h`, `mach/mach_time.h`, `windows.h`, `intrin.h`, etc.); build-system feature detection macros (historically autoconf-style).
- **Integration role:** Low-level timing backend used by Qt Test benchmarking paths to obtain cheap, comparable timing deltas.
- **Risks:** High portability complexity; counter semantics differ by CPU/OS; some counters not invariant/stable (noted by `TIME_MIN` comments); privileged/unsupported instructions can break on niche targets.
- **Study notes:** Qt carries targeted patches to keep this upstream-derived file buildable and namespace-safe; wrapper + patches are part of the supported contract.

### FILE: `sources/desktop/qtbase/src/testlib/3rdparty/cycle/qt_attribution.json`
- **Purpose:** Qt third-party attribution manifest for Cycle component.
- **Important symbols/config:** Upstream source (`fftw3` `kernel/cycle.h`), version `3.3.10`, listed local patches, license metadata, module usage (`qttestlib`), PURL.
- **Dependencies:** Qt’s attribution/compliance tooling pipeline.
- **Integration role:** Documents provenance, patch set, and legal metadata for release and auditing.
- **Risks:** Drift risk if vendored code or patch list changes without manifest updates.
- **Study notes:** “Prepare” step notes whitespace cleanup before patching; useful when rebasing to newer FFTW versions.

