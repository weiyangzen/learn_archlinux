# Research: sources/desktop/qtbase/dist/changes-5.12.3

Source group: `group-013391-761424281da7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/dist/changes-5.1.1`
- Purpose: Qt 5.1.1 patch-release changelog; documents bug fixes while preserving source/binary compatibility with 5.1.0 (and runtime compatibility from 5.0.x to 5.1).
- Important symbols/configuration: `QTBUG-*` references; platform-specific fixes across X11, macOS, Windows, Android, iOS; build/tool updates in `configure`, CMake config files, `qmake`.
- Dependencies: Mentions toolchain/platform dependencies such as Visual Studio 2013 support, fontconfig/XCB paths, and platform plugin behavior.
- Integration role: Baseline “stability delta” for downstream packaging and regression triage when moving from 5.1.0 to 5.1.1.
- Risks: Many fixes are behavioral in event loops/process IO/windowing; downstream code that relied on prior buggy behavior may shift subtly.
- Study notes: Treat as a compatibility-safe hotfix release; for root-cause analysis, map impacted areas by module (`QtCore`, `QtGui`, `QtNetwork`, etc.) plus platform section.

## `sources/desktop/qtbase/dist/changes-5.10.0`
- Purpose: Major-minor release notes for 5.10 over 5.9.x with new APIs, deprecations, and behavior changes.
- Important symbols/configuration: New/changed APIs like `QStringView`, `QThread::create()`, `QProcess::startDetached` overloads; deprecations (`QSignalMapper`, `QFileInfo::created()`); env/config knobs (`QT_FATAL_WARNINGS`, HTTP/2 attributes, OpenSSL 1.1 backend).
- Dependencies: Updated third-party stack (PCRE2 10.30, SQLite 3.20.1, libjpeg-turbo 1.5.2) and stronger platform requirements (mandatory IPv6 build support).
- Integration role: Primary migration reference for 5.9→5.10 API and behavior adaptation across core/gui/network/widgets and tools.
- Risks: “Important behavior changes” (e.g., `QTemporaryFile`, `QFileInfo("")`, role names in SQL models) can break assumptions without compile errors.
- Study notes: Prioritize reading behavior/deprecation sections first, then module-specific deltas relevant to your app surface.

## `sources/desktop/qtbase/dist/changes-5.10.1`
- Purpose: 5.10.1 bug-fix changelog, cumulative with 5.9.4 fixes.
- Important symbols/configuration: Targeted fixes in `QtCore`/`QtGui`; build-system and `qmake` corrections; notable compile/runtime fixes (`qfloat16` with AVX2/F16C, plugin scanning memory use).
- Dependencies: References compiler flags (`-mf16c`, `-march`) and platform path/env behavior (`PATH` fallback logic).
- Integration role: Safe patch-level upgrade guidance for teams already on 5.10.0.
- Risks: Path and executable resolution fixes can expose hidden environment misconfiguration previously masked.
- Study notes: Useful as a shortlist for known regressions introduced by 5.10.0.

## `sources/desktop/qtbase/dist/changes-5.11.0`
- Purpose: Major-minor 5.11 release notes over 5.10.x.
- Important symbols/configuration: Behavior changes in XML output validation and logging env vars (`QT_LOGGING_TO_CONSOLE` deprecation); new APIs (`checkIndex`, `machineUniqueId`, platform-list fallback in `QT_QPA_PLATFORM`/`-platform`).
- Dependencies: Third-party updates (SQLite, HarfBuzz), platform support drops (VS2013, macOS 10.10).
- Integration role: Migration spec for adopting 5.11 features (models, networking, accessibility backend shifts, Flatpak/XCB integration).
- Risks: Significant platform/backend shifts (Windows UI Automation backend, X11 behavior changes, proxy/network semantics).
- Study notes: Separate “behavior/deprecation” review from “new API” review to avoid conflating refactors with bug fixes.

## `sources/desktop/qtbase/dist/changes-5.11.1`
- Purpose: 5.11.1 patch notes focusing on regressions and platform-specific stabilization.
- Important symbols/configuration: `XDG_SESSION_TYPE` handling rollback on GNOME/Wayland; fixes in model/proxy, process, JSON raw-data parsing, watcher behavior, and qmake/Xcode integration.
- Dependencies: Platform-specific interactions with GNOME shell, macOS filesystem watchers, Windows static runtime quirks.
- Integration role: Critical patch if 5.11.0 introduced usability regressions in Linux desktop sessions.
- Risks: Session/plugin-selection behavior differs from 5.11.0 expectations; desktop startup/runtime path may change.
- Study notes: Flag this release when diagnosing “works on 5.11.0 but broken on GNOME Wayland” reports.

## `sources/desktop/qtbase/dist/changes-5.11.2`
- Purpose: 5.11.2 patch release notes plus licensing clarification.
- Important symbols/configuration: Licensing text change (`Qt License Agreement 4.0` in git checkout), file/URL/property correctness fixes, toolchain fixes (`-sysroot`, variable parsing, VS/Xcode fixes).
- Dependencies: Third-party bumps (SQLite 3.24.0, PCRE2 10.31), Android/Linux edge behavior.
- Integration role: Compliance + stability checkpoint for 5.11 branch consumers.
- Risks: File-copy/map semantics and plugin scanning fixes alter failure modes in edge cases.
- Study notes: Keep this file bookmarked for legal/commercial-use clarification in source checkouts.

## `sources/desktop/qtbase/dist/changes-5.11.3`
- Purpose: 5.11.3 bug-fix changelog with targeted core/network/platform compatibility fixes.
- Important symbols/configuration: Public suffix list update, `QUrl::matches` correctness fix, OpenSSL >=1.0 requirement for Qt SSL build, kernel syscall compatibility notes.
- Dependencies: Third-party updates (libpng, PCRE2), libc/glibc syscall header availability.
- Integration role: Hardening release for URL handling, plugin parsing, and Linux ABI compatibility.
- Risks: Build/runtime behavior may differ on older libc/kernel combinations due to syscall gating.
- Study notes: Useful for triaging URL comparison/security and distro compatibility defects.

## `sources/desktop/qtbase/dist/changes-5.12.0`
- Purpose: LTS-line major-minor release notes (5.12 over 5.11.x) with broad API additions and behavior updates.
- Important symbols/configuration: CBOR stack (`QCbor*` classes), regex/wildcard migration (`QRegularExpression`), `QDataStream` version bump to 18, many deprecations and new macros/tools (`rcc --list-mapping`).
- Dependencies: Large third-party refresh set (xcb, CLDR, libjpeg-turbo, SQLite, PCRE2, FreeType path changes).
- Integration role: Primary migration doc for 5.11→5.12, including core API expansion and platform/toolchain policy shifts.
- Risks: Behavior shifts in wildcard/regex matching, serialization version changes, SSL backend changes can break compatibility assumptions.
- Study notes: Track serialization/resource/regex changes as high-impact areas for cross-version data and file handling.

## `sources/desktop/qtbase/dist/changes-5.12.1`
- Purpose: 5.12.1 patch notes, mostly regression and correctness fixes.
- Important symbols/configuration: WinRT qmake include/lib handling changes; numeric conversion behavior docs/semantics (`toDouble`, `toFloat`); security hardening in password line control.
- Dependencies: Bundled dependency policy shift (remove bundled xkbcommon; require system >=0.5.0).
- Integration role: Patch-level refinement for 5.12 adopters, especially Windows/WinRT and text/input security concerns.
- Risks: Build environments relying on bundled xkbcommon or preset env vars can break.
- Study notes: Distinguish true runtime behavior changes from documentation corrections in numeric conversion items.

## `sources/desktop/qtbase/dist/changes-5.12.2`
- Purpose: 5.12.2 bug-fix release focusing on warnings/races/platform fixes.
- Important symbols/configuration: QtTest blacklist handling for XPASS/XFAIL; locale/system ID race fixes; Android packaging/version vars in qmake; `cmdline` qmake feature.
- Dependencies: Third-party updates (`libpng 1.6.36`, FreeType 2.9.1).
- Integration role: Stabilization for CI/test semantics and Android deployment metadata workflows.
- Risks: Test-result interpretation changes can alter CI pass/fail outcomes without code changes.
- Study notes: Important for teams that gate merges on QtTest expected-failure behavior.

## `sources/desktop/qtbase/dist/changes-5.12.3`
- Purpose: 5.12.3 patch notes with event loop, logging, timezone, and platform fixes.
- Important symbols/configuration: Event-loop race fix on Windows; `statx()` fallback strategy on Linux; Android predictive-text workaround env var.
- Dependencies: Cross-compilation SQL config lookup policy tightened for `pg_config`/`mysql_config`.
- Integration role: Operational stability release; relevant for input behavior, time-zone correctness, and build reproducibility.
- Risks: Cross-compiling builds may lose autodetection and require explicit config paths.
- Study notes: Good reference for “minor update changed build flags/autodetection behavior” incidents.

## `sources/desktop/qtbase/dist/changes-5.12.4`
- Purpose: 5.12.4 bug-fix release with targeted core/gui/widgets updates.
- Important symbols/configuration: `QT_XCB_TABLET_LEGACY_COORDINATES` fallback env var; `QT_NO_FLOAT16_OPERATORS`; `QFile::copy()` sync-call behavior.
- Dependencies: Third-party updates (libpng 1.6.37, CLDR 35.1, SQLite 3.28.0).
- Integration role: Precision/input and data-safety patch in the 5.12 line.
- Risks: Tablet coordinate source change can affect drawing/input calibration in X11 apps.
- Study notes: Note interaction between copy durability improvements and recommendation to prefer `QSaveFile` for robust save workflows.

## `sources/desktop/qtbase/dist/changes-5.12.5`
- Purpose: 5.12.5 patch notes focused on correctness/crash fixes.
- Important symbols/configuration: Fixes for `QBitArray::fromBits`, `QCryptographicHash` large input, font cache growth, thread-safety in `QPixmapCache`.
- Dependencies: Android NDK r20 and 64-bit menu fixes; Windows network error emission.
- Integration role: Reliability patch for memory/threading edge cases in long-running GUI/network apps.
- Risks: Multithreaded image/cache usage that previously “seemed fine” may now surface warnings/ignored paths.
- Study notes: High value for teams handling large payload hashing or mixed-thread GUI misuse.

## `sources/desktop/qtbase/dist/changes-5.13.0`
- Purpose: 5.13 major-minor release notes with API, tooling, and behavior shifts.
- Important symbols/configuration: Source-incompatibility in moc include behavior (`<memory>`); RCC Zstd default (later reverted); deprecation warnings enabled by default; `QDataStream` version bump to 19.
- Dependencies: Dependency refreshes (SQLite/libjpeg/libpng/public suffix); platform minimum Android API 21.
- Integration role: Migration guide for 5.12→5.13 with emphasis on build system, resources, and deprecation policy.
- Risks: Namespace-included moc outputs may fail compile; resource compression compatibility/tooling assumptions may break.
- Study notes: Separate “compiler/build impacts” from runtime API changes to simplify upgrade planning.

## `sources/desktop/qtbase/dist/changes-5.13.1`
- Purpose: 5.13.1 patch release, notably reverting RCC default compression choice.
- Important symbols/configuration: Default resource compression returns to Zlib; opt-in Zstd via `--compress-algo=zstd` or `compression-algorithm="zstd"`.
- Dependencies: Repeats several 5.12.5-era fixes into 5.13 line; qmake `CONFIG += c++latest`.
- Integration role: Compatibility correction release for resource pipelines after 5.13.0.
- Risks: Resource size/perf expectations from 5.13.0 may change after patch upgrade.
- Study notes: Important for deterministic build/artifact comparisons across 5.13.0 vs 5.13.1.

## `sources/desktop/qtbase/dist/changes-5.13.2`
- Purpose: 5.13.2 bug-fix release for core, text, sqlite, and platform patches.
- Important symbols/configuration: `qErrnoWarning` fix, repeated core stability fixes (`QBitArray`, hash, QObject race), Linux console-state env var `QT_QPA_PRESERVE_CONSOLE_STATE`.
- Dependencies: SQLite update to 3.29.0.
- Integration role: Consolidation patch for correctness and operational polish in 5.13 series.
- Risks: Console/TTY handling behavior may differ on embedded/linuxfb workflows.
- Study notes: Use as “known-good” patch baseline for 5.13 production deployments.

## `sources/desktop/qtbase/dist/changes-5.14.0`
- Purpose: 5.14 major-minor changelog with significant QtCore/QtGui/QtWidgets expansion and deprecations.
- Important symbols/configuration: New `QCalendar`, `QRecursiveMutex`, `Q_NAMESPACE_EXPORT`, range constructors; source-compat notes (`qstringlist.h` no longer includes `qregexp.h`); behavioral changes in `operator[]` detach semantics.
- Dependencies: New color-space/markdown and platform features; broader build/tool changes.
- Integration role: Migration reference for 5.13→5.14 including API modernization and prep for Qt 6.
- Risks: Implicit include removals and container/string behavior shifts can cause compile/runtime surprises.
- Study notes: Prioritize deprecation/source-incompatible items before feature adoption.

## `sources/desktop/qtbase/dist/changes-5.14.1`
- Purpose: 5.14.1 patch notes with focused regressions and tooling fixes.
- Important symbols/configuration: MinGW default build-mode change; stricter ISO8601 parsing in `QDateTime`; High-DPI scaling regression fix.
- Dependencies: macOS/iOS system font behavior corrections.
- Integration role: Stabilization step for teams bitten by 5.14.0 DPI/date parsing changes.
- Risks: Date parsing may reject previously tolerated malformed formats.
- Study notes: Include this in test matrices for locale/date input and UI scaling validation.

## `sources/desktop/qtbase/dist/changes-5.14.2`
- Purpose: 5.14.2 patch release for collation/locale, markdown importer, sqlite/CVE, build fixes.
- Important symbols/configuration: `QCollator` regression fix; markdown UTF-8 assumptions and oss-fuzz fix; qmake/MSVC notes (`DEFINES_RELEASE -= NDEBUG`).
- Dependencies: md4c 0.4.3 and SQLite 3.31.1 with CVE fix.
- Integration role: Security and correctness maintenance release in 5.14 line.
- Risks: Markdown parsing behavior changes can alter rendering/tooltip semantics.
- Study notes: Important for apps importing untrusted markdown or relying on locale edge behavior.

## `sources/desktop/qtbase/dist/changes-5.15.0`
- Purpose: 5.15 major-minor release notes (final Qt5 feature line) with broad deprecations and Qt6 transition prep.
- Important symbols/configuration: Deprecation wave (`QLinkedList`, network config APIs, XML SAX, legacy SSL signals); OpenSSL minimum 1.1.1; new APIs like `QFile::moveToTrash`, `QResource::uncompressedData`, `QXmlStreamReader::setEntityExpansionLimit`.
- Dependencies: Requires newer SSL/X11 stacks; removes/changes old configure switches and bundled XCB policy.
- Integration role: Strategic bridge release for Qt5→Qt6 migration planning while staying binary-compatible within Qt5.
- Risks: Deprecation warnings and removed legacy assumptions can break strict builds or CI policies.
- Study notes: Build a deprecation burn-down list from this file; it is effectively a Qt6 readiness checklist.

## `sources/desktop/qtbase/dist/changes-5.2.0`
- Purpose: 5.2 major-minor release notes over 5.1.x with large foundational changes.
- Important symbols/configuration: `qreal` now `double` everywhere (binary break on ARM vs 5.1); major `QUrl` behavior changes; new classes (`QCollator`, `QCommandLineParser`, `QLoggingCategory`, `QTimeZone`).
- Dependencies: Platform/compiler deprecation notice for legacy atomics backends; Android deployment model shift (`androiddeployqt`).
- Integration role: Historical pivot release introducing many APIs later central to Qt5 workflows.
- Risks: URL parsing/encoding and floating-point ABI on ARM can cause severe compatibility issues.
- Study notes: When investigating old Qt5 migrations, this file explains many “Qt4/5.1 vs newer Qt5” behavioral gaps.

## `sources/desktop/qtbase/dist/changes-5.2.1`
- Purpose: 5.2.1 patch notes for post-5.2 regressions/fixes.
- Important symbols/configuration: ISO date parsing stricter separators; locale minus-sign handling; watcher/thread/printing fixes.
- Dependencies: Platform fixes across Android/OS X/X11/Windows plus build-system/qmake corrections.
- Integration role: Patch-level stabilization for 5.2.0 adopters.
- Risks: Parser strictness changes may reject legacy date inputs.
- Study notes: Useful for narrowing regressions between early 5.2 builds and production 5.2.1.

## `sources/desktop/qtbase/dist/changes-5.3.0`
- Purpose: 5.3 major-minor release notes over 5.2.x with performance/security/platform policy updates.
- Important symbols/configuration: SIMD policy changes (no runtime Neon/SSE2 checks), setuid app restriction unless `QCoreApplication::setSetuidAllowed(true)`, UTF-8 decoder behavior refinement.
- Dependencies: Platform support removals and deprecations; new logging config behavior and OpenGL dynamic loading options.
- Integration role: Marks a tooling/platform modernization point and introduces several now-standard Qt5 behaviors.
- Risks: CPU feature assumptions can break on older hardware if distro packaging is not split appropriately.
- Study notes: Essential for understanding historical security posture changes and CPU-optimization deployment strategy.

## `sources/desktop/qtbase/dist/changes-5.3.1`
- Purpose: 5.3.1 patch release with focused module/platform fixes.
- Important symbols/configuration: Proxy model sibling behavior alignment with Qt4 semantics; text/font and SQL fixes; accessibility reliability in menus.
- Dependencies: Build/config adjustments including ICU/static and PDB/install behavior.
- Integration role: Regression cleanup after 5.3.0.
- Risks: Proxy-model semantics changes can affect custom model/view assumptions.
- Study notes: Relevant when model/view behavior differs between 5.2 and early 5.3.

## `sources/desktop/qtbase/dist/changes-5.3.2`
- Purpose: 5.3.2 bug-fix release continuing 5.3 stabilization.
- Important symbols/configuration: QObject connect/disconnect edge fix, text/font regression fixes, NTLM proxy auth and network CPU usage fixes.
- Dependencies: Platform fixes for Android/EGLFS/Windows/XCB tablet handling.
- Integration role: Final hardening pass for 5.3 line before later branches.
- Risks: Input/text rendering behavior may shift in multilingual or tablet-heavy workflows.
- Study notes: Good reference for legacy Android/XCB input regressions and network authentication issues in 5.3-era deployments.

