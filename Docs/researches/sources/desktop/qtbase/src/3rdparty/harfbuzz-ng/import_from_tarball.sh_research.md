# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/import_from_tarball.sh

Source group: `group-013957-0bc4c0b7f93d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/AUTHORS`
- Purpose: Upstream contributor attribution list for bundled HarfBuzz.
- Important symbols/configuration: None (plain names only).
- Dependencies: None.
- Integration role: Compliance and provenance metadata for Qt’s vendored 3rdparty copy.
- Risks: Attribution can become stale if tarball import is partial or manual.
- Study notes: Cross-check with `THANKS`, `COPYING`, and `REUSE.toml` during version bumps.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/CMakeLists.txt`
- Purpose: Defines Qt’s bundled static HarfBuzz target (`BundledHarfbuzz`) and build-time feature wiring.
- Important symbols/configuration: `qt_internal_add_3rdparty_library`, large `SOURCES` list, key defines (`HAVE_CONFIG_H`, `HB_NDEBUG`, `HB_NO_UNICODE_FUNCS`, platform defines like `HAVE_PTHREAD`, `HB_NO_WIN1256`), `HAVE_OT`, conditional `HAVE_FALLBACK`, hidden symbol visibility.
- Dependencies: Qt internal CMake APIs, Qt Core include directories, platform conditions (`UNIX`, `WIN32`, `INTEGRITY`).
- Integration role: Central contract mapping vendored HarfBuzz source set into Qt build; controls which shaping/subsetting/OpenType pieces are compiled.
- Risks: Missing new upstream files in `SOURCES` causes silent feature/ABI drift; macro choices (`HB_NO_UNICODE_FUNCS`) can change behavior versus upstream defaults.
- Study notes: When upgrading HarfBuzz, diff upstream file inventory against this manifest first; verify conditionals for shaper coverage and platform behavior.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/COPYING`
- Purpose: Primary license text (Old MIT wording) and copyright holder list.
- Important symbols/configuration: License grant + warranty disclaimer; references per-subdirectory `COPYING` for exceptions.
- Dependencies: None.
- Integration role: Legal basis for redistribution inside Qt and downstream binary/source distributions.
- Risks: Drift versus `REUSE.toml`/`qt_attribution.json` may create compliance inconsistencies.
- Study notes: Treat as canonical license text for this bundled directory unless file-level overrides exist.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/README.md`
- Purpose: Upstream project overview, capabilities, tooling, stability promises, docs/links.
- Important symbols/configuration: Component split (`libharfbuzz`, `libharfbuzz-subset`, auxiliary/experimental libs), API/ABI stability statement, references to build/config/testing docs.
- Dependencies: Documentation links to GitHub, docs site, playground/demo resources.
- Integration role: High-level orientation for maintainers; explains why Qt vendors HarfBuzz and what feature domains exist.
- Risks: README may describe upstream components not enabled in Qt’s bundled build config.
- Study notes: Use as architectural map, then confirm actual enabled scope via Qt `CMakeLists.txt` defines/sources.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/REUSE.toml`
- Purpose: REUSE/SPDX machine-readable licensing metadata for the vendored tree.
- Important symbols/configuration: `version = 1`, global `[[annotations]]` on `"**"`, `SPDX-License-Identifier = "MIT"`, explicit copyright list.
- Dependencies: REUSE tooling conventions.
- Integration role: Automates license scanning/compliance in CI/release processes.
- Risks: Broad glob annotation may mask file-specific license exceptions if not overridden with closer annotations.
- Study notes: Keep synchronized with `COPYING` and `qt_attribution.json` on upgrades.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/THANKS`
- Purpose: Acknowledges additional contributors/supporters not in core AUTHORS list.
- Important symbols/configuration: None.
- Dependencies: None.
- Integration role: Attribution completeness for upstream import.
- Risks: Informational only; low runtime risk, minor compliance/provenance risk if omitted.
- Study notes: Update from upstream tarball with AUTHORS during import.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/config.h`
- Purpose: Qt-specific HarfBuzz config shim, mainly atomic/memory-barrier adaptation.
- Important symbols/configuration: `QHARFBUZZ_CONFIG_H` guard, `QT_USE_NAMESPACE`, `makeAtomicPointer`, `_hb_memory_barrier`, typedef `hb_atomic_int_impl_t`, macros `HB_ATOMIC_INT_IMPL_INIT`, `hb_atomic_int_impl_add`, `hb_atomic_ptr_impl_get`, `hb_atomic_ptr_impl_cmpexch`.
- Dependencies: QtCore `qatomic.h`, HarfBuzz expecting specific atomic macro hooks.
- Integration role: Bridges HarfBuzz atomic primitives to Qt atomics for thread-safe internals under Qt build.
- Risks: `reinterpret_cast`-based adapter is layout/ABI-sensitive; atomic semantic mismatches can cause subtle concurrency bugs.
- Study notes: Validate against current HarfBuzz atomic contract when upgrading either Qt atomics or HarfBuzz core.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/hb-dummy.cc`
- Purpose: Build workaround to force linkage of `hb-static.cc` alongside `hb-common.cc`.
- Important symbols/configuration: Includes `src/hb-common.cc` and `src/hb-static.cc` in one TU; comment explains qmake source-detection issue.
- Dependencies: HarfBuzz source files and historical qmake behavior.
- Integration role: Prevents missing symbols in builds where conditional include logic confuses build-system source tracking.
- Risks: Non-standard compilation unit composition can complicate debugging and duplicate-symbol expectations if build rules change.
- Study notes: If qmake-specific issue is retired, this file is a candidate for cleanup/removal.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/import_from_tarball.sh`
- Purpose: Helper script to refresh vendored HarfBuzz files from an upstream tarball.
- Important symbols/configuration: Arg validation, `copy_file_or_dir` helper, copied top-level files (`AUTHORS`, `COPYING`, `README.md`, `THANKS`), full `src` directory copy.
- Dependencies: POSIX shell tools (`mkdir`, `cp`, `dirname`), writable target tree.
- Integration role: Operational maintenance tool for 3rdparty sync workflow.
- Risks: Shebang is `/bin/sh` but uses Bash array syntax (`FILES=(...)`), reducing shell portability; final `cp -R $HB_DIR/src $TARGET_DIR` is unquoted.
- Study notes: Run with `bash` or make script POSIX-compliant; always re-verify `CMakeLists.txt` source list after import.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/qt_attribution.json`
- Purpose: Qt attribution manifest for bundled HarfBuzz metadata and licensing.
- Important symbols/configuration: `Id`, `Version` (`14.2.0`), `SecurityCritical: true`, `QtUsage` flags (`-system-harfbuzz`/`-qt-harfbuzz`), `LicenseId`, `PURL`, `CPE`.
- Dependencies: Qt tooling that consumes attribution JSON for docs/compliance/security processes.
- Integration role: Connects vendored package to Qt’s third-party disclosure and vulnerability tracking pipeline.
- Risks: Stale version/download/CPE/PURL fields can break SBOM and security reporting accuracy.
- Study notes: Update in lockstep with source import and license metadata files; `SecurityCritical` implies higher scrutiny during upgrades.

