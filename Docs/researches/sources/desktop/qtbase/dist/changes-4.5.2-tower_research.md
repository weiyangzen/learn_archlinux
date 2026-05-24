# Research: sources/desktop/qtbase/dist/changes-4.5.2-tower

Source group: `group-013390-93e240b81772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/dist/changes-4.5.2`
- **Purpose:** Official Qt 4.5.2 bug-fix release notes; confirms source/binary compatibility with 4.5.1 and binary compatibility with 4.4.x.
- **Important symbols/configuration:** Many module-level fixes; notable behavior change: `QAbstractNetworkCache` now caches only HTTP `GET` by default (not `PUT/POST`).
- **Dependencies:** Heavy references to WebKit trunk backports (security + crash fixes), OpenSSL loading paths, GTK+, FreeType, Fontconfig, X11/Windows/Mac/WinCE platform stacks.
- **Integration role:** Baseline for patch-level stability in Qt 4.5 line; useful for mapping regressions to specific issue IDs and platform backends.
- **Risks:** Large backport surface (QtWebKit + OpenGL engines + style/plugins) increases chance of subtle regressions; behavior shifts in caching, cookie handling, transform/type detection can affect apps.
- **Study notes:** Track issue IDs (Task Tracker) when correlating bug history; DirectFB section is dense and indicates substantial rendering-path churn.

## `sources/desktop/qtbase/dist/changes-4.5.2-tower`
- **Purpose:** S60 “Tower” pre-release delta notes on top of mostly Qt 4.5.2; Symbian/S60-specific only.
- **Important symbols/configuration:** New input-method APIs/events (`RequestSoftwareInputPanel`/selection hints equivalents), Symbian packaging/build flags (`-openssl`, `-stl`, `-graphics-system`, `symbian-sbsv2`, capability patch scripts).
- **Dependencies:** Symbian platform APIs (Avkon/FEP/Open C), S60 style/plugins, binary-only SQLite backend, optional WebKit/Phonon stubs.
- **Integration role:** Documents the Symbian port maturity jump: new modules, extensive style/input/packaging changes, and toolchain integration.
- **Risks:** Many non-public/internal fixes; capability/signing behavior changes and paging/capability defaults can break deployment and binary compatibility expectations.
- **Study notes:** Treat as port-branch release engineering doc, not just API changelog; scripts (`patch_capabilities`, createpackage) are operationally critical.

## `sources/desktop/qtbase/dist/changes-4.5.3`
- **Purpose:** Qt 4.5.3 patch release notes (bug-fix focused), compatible with 4.5.0+ in the 4.5 line.
- **Important symbols/configuration:** Targeted fixes across GUI/network/sql drivers/platform plugins; no major feature additions.
- **Dependencies:** ODBC/Interbase/Postgres/MySQL drivers, Cocoa/X11/WinCE behavior, DirectFB rendering path.
- **Integration role:** Stabilization release after 4.5.2; especially relevant for DB driver behavior corrections and GUI crash fixes.
- **Risks:** Database behavior changes (e.g., mysql prepare behavior, date formatting) can alter app semantics; native dialog behavior flags fixed on Windows may change UI flow.
- **Study notes:** Good reference when investigating 4.5.x DB regressions; includes KDE bug linkage and platform-specific clipboard/window fixes.

## `sources/desktop/qtbase/dist/changes-4.5.4`
- **Purpose:** Skeleton/template for 4.5.4 notes with mostly empty sections.
- **Important symbols/configuration:** Tracker URLs updated (Qt Bug Tracker + Task Tracker + Merge Request), but no substantive entries.
- **Dependencies:** None described beyond structure.
- **Integration role:** Likely placeholder or incomplete export in this tree.
- **Risks:** Cannot be used as authoritative change source for 4.5.4 behavior.
- **Study notes:** Cross-check against external tags/commit history if 4.5.4 specifics are needed.

## `sources/desktop/qtbase/dist/changes-4.6.0`
- **Purpose:** Major-release notes for Qt 4.6 with broad new frameworks and behavior changes.
- **Important symbols/configuration:** Introduces state machine/animation/gestures/multitouch/3D math/effects/DOM APIs; key behavior flags include `QGraphicsItem::ItemSendsGeometryChanges`, `QGraphicsView::IndirectPainting`, stricter `QUrl` parsing, `QGL::setPreferredPaintEngine()`.
- **Dependencies:** Large cross-module impact: QtCore/Gui/Network/OpenGL/Script/Sql/WebKit/SVG + third-party bumps (FreeType/harfbuzz/sqlite/libpng).
- **Integration role:** Architectural transition release; many APIs introduced and rendering/event/network internals reworked.
- **Risks:** Explicit “Important Behavior Changes” can break existing assumptions (Graphics View paint paths, GL painter mixing requirements, URL validation strictness, qmake linker dependency behavior).
- **Study notes:** For migration analysis, prioritize the behavior-change block over feature list.

## `sources/desktop/qtbase/dist/changes-4.6.1`
- **Purpose:** 4.6.1 maintenance release notes for 4.6.0.
- **Important symbols/configuration:** Patch-level fixes plus one explicit behavior change: Phonon include style now officially lowercase `<phonon/...>`.
- **Dependencies:** Touch/event handling, OpenGL compressed texture support paths, D-Bus marshalling, HTTP stack, platform backend fixes.
- **Integration role:** Stabilizes early 4.6 regressions (especially Graphics View/OpenGL/network).
- **Risks:** Header include path behavior in Phonon can break builds; plugin compatibility checks changed (patch-level buildkey ignored).
- **Study notes:** Good companion to 4.6.0 for identifying initial regressions and API/header migration tasks.

## `sources/desktop/qtbase/dist/changes-4.6.2`
- **Purpose:** 4.6.2 bug-fix release notes.
- **Important symbols/configuration:** Important behavior changes for `QNetworkAccessManager` cache semantics and `QUrl` hostnames ending in dot.
- **Dependencies:** Core file engine pathing (`realpath` usage), network/SSL stack, OpenGL/OpenVG fixes, Symbian build/deployment tooling.
- **Integration role:** Refines 4.6 branch behavior consistency with docs (cache modes), and addresses platform-specific reliability.
- **Risks:** Cache behavior shift may surface latent assumptions in offline/network preference logic; Symbian DEF-handling toggle explicitly warns about binary compatibility.
- **Study notes:** Useful when diagnosing cache mismatches between expected/documented and observed runtime behavior.

## `sources/desktop/qtbase/dist/changes-4.6.3`
- **Purpose:** 4.6.3 patch notes with selective but important fixes.
- **Important symbols/configuration:** Includes SSL certificate blacklist entry (`QTBUG-18338`), extensive Symbian build-key/config tooling updates.
- **Dependencies:** QtNetwork SSL trust handling; Symbian mkspec/configure/qmake pipeline.
- **Integration role:** Security + Symbian stability release.
- **Risks:** Symbian build-key change explicitly breaks plugin compatibility with <=4.6.2-built Symbian plugins.
- **Study notes:** Short file but high-impact for security and Symbian ABI/toolchain continuity.

## `sources/desktop/qtbase/dist/changes-4.6.4`
- **Purpose:** Placeholder/template-like 4.6.4 notes with mostly `foo/bar` content.
- **Important symbols/configuration:** Only concrete items are a few `QGLShaderProgram` bug IDs.
- **Dependencies:** Insufficiently documented.
- **Integration role:** Not reliable as canonical release note artifact.
- **Risks:** High risk of misinformation if treated as complete.
- **Study notes:** Verify against actual release tag/changelog before using for migration decisions.

## `sources/desktop/qtbase/dist/changes-4.7.0`
- **Purpose:** Major-release notes for Qt 4.7 over 4.6.x, including new networking/QML-era groundwork.
- **Important symbols/configuration:** Adds bearer management APIs (`QNetworkSession`...), `QStaticText`; many performance/security fixes; GL geometry shader support in `QGLShaderProgram`.
- **Dependencies:** Updated libpng/jpeg/tiff; extensive QtDeclarative, Network/SSL, Graphics/painting subsystems.
- **Integration role:** Feature + performance release with substantial QML/Declarative maturation.
- **Risks:** Some regressions fixed from 4.6 carryover; typo/quality noise in file suggests careful reading needed for exact API names.
- **Study notes:** For 4.6→4.7 migration, emphasize network bearer/SSL and QML engine behavior changes.

## `sources/desktop/qtbase/dist/changes-4.7.1`
- **Purpose:** 4.7.1 maintenance release.
- **Important symbols/configuration:** Performance optimizations (benchmark timing, SSSE3 alpha blending), plus broad QtDeclarative/QML correctness fixes.
- **Dependencies:** Declarative runtime, multimedia, networking, platform event systems.
- **Integration role:** Stabilizes early 4.7, especially QML behavior and gesture/pinch semantics.
- **Risks:** QPinchGesture scale semantics changed (now initialized/multiplied from 1.0), which can alter gesture-driven zoom logic.
- **Study notes:** High value for teams using QML 1.x heavily on Symbian/Maemo-era targets.

## `sources/desktop/qtbase/dist/changes-4.7.2`
- **Purpose:** 4.7.2 bug-fix release notes.
- **Important symbols/configuration:** Fixes in threading (`QMutex`, `QThread`), painting/OpenGL/OpenVG, QtQuick, and Symbian packaging/paging policy.
- **Dependencies:** Cross-cutting: OpenVG/GL paint engines, ScriptCore, Sql, Symbian qmake/mkspec tooling.
- **Integration role:** Correctness-focused patch with many crash/deadlock fixes and Symbian deployment policy updates.
- **Risks:** Symbian paging/package changes may affect signing and deployment pipelines.
- **Study notes:** Useful for debugging QtQuick early-runtime crashes and Symbian build system behaviors.

## `sources/desktop/qtbase/dist/changes-4.7.3`
- **Purpose:** Very small 4.7.3 patch note artifact.
- **Important symbols/configuration:** SSL certificate blacklist update plus Symbian-specific regressions/fixes.
- **Dependencies:** QtNetwork SSL trust + Symbian graphics/widgets/declarative paths.
- **Integration role:** Security micro-release with Symbian maintenance.
- **Risks:** Sparse content may omit broader fixes; don’t assume completeness.
- **Study notes:** Treat as delta snapshot; pair with commits for full scope.

## `sources/desktop/qtbase/dist/changes-4.7.4`
- **Purpose:** Empty/skeleton 4.7.4 release note.
- **Important symbols/configuration:** None present.
- **Dependencies:** None documented.
- **Integration role:** Placeholder only.
- **Risks:** Non-actionable as release documentation.
- **Study notes:** Must source details elsewhere.

## `sources/desktop/qtbase/dist/changes-4.8.0`
- **Purpose:** 4.8 major-release note draft with mixed real and placeholder entries.
- **Important symbols/configuration:** Real themes include QtCore threading/container/API updates, QtNetwork SSL/TLS/SNI/cache improvements, `QGLFunctions`, text/hinting changes; but contains placeholders (`x.y.z`, blanks) and typos.
- **Dependencies:** libpng/jpeg/tiff/sqlite updates; platform-specific text/rendering behavior (GNOME hinting, DirectWrite, raster default on Mac).
- **Integration role:** Transitional release before Qt 5 with performance and modern API prep.
- **Risks:** Document quality issues (placeholders/typos) reduce reliability of exact wording.
- **Study notes:** Use as high-level signal only; verify exact API/behavior changes against headers/commits.

## `sources/desktop/qtbase/dist/changes-5.0.0`
- **Purpose:** Major Qt 5.0 migration/change log with extensive source-incompatible and behavioral changes.
- **Important symbols/configuration:** Massive API removals/renames/deprecations (`QHttp` removal, style internals, event filter APIs, meta-type changes, OpenGL/QPA transitions, qmake/configure overhauls, plugin macro move to `Q_PLUGIN_METADATA`).
- **Dependencies:** Shift to QPA plugin architecture; module split; stronger C++11/toolchain/build-system expectations.
- **Integration role:** Primary migration contract from Qt 4.x to Qt 5.0.
- **Risks:** Very high migration risk across ABI/API, behavior, build tooling, deployment (platform plugins now mandatory).
- **Study notes:** For porting, classify items into API compile breaks, runtime behavior changes, and build/deploy system changes; this file is foundational.

## `sources/desktop/qtbase/dist/changes-5.0.1`
- **Purpose:** Qt 5.0.1 bug-fix notes.
- **Important symbols/configuration:** Security update for mis-issued TurkTrust certs; behavior change in `QSharedMemory` permissions on Unix (user-only).
- **Dependencies:** QPA backends (XCB/Windows/Cocoa/QNX), OpenGL fixes, build toolchain fixes.
- **Integration role:** Early stabilization of Qt 5.0 rollout.
- **Risks:** Shared-memory permission tightening can affect multi-user/process assumptions; platform plugin fixes can alter event/geometry behavior.
- **Study notes:** Security + deployment-relevant patch; review if app uses inter-user shared memory.

## `sources/desktop/qtbase/dist/changes-5.0.2`
- **Purpose:** Qt 5.0.2 bug-fix release notes.
- **Important symbols/configuration:** Adds `configure -skip <module>` option; many static-build and qmake/MSVC/Xcode fixes; module enumeration moved expectations (`QT_MODULES` vs `QT_CONFIG` note).
- **Dependencies:** Build system/CMake/pkg-config/qmake heavily affected; platform fixes on Windows/X11/Mac.
- **Integration role:** Build/release engineering stabilization release.
- **Risks:** Build-script assumptions may break due to qmake behavior tweaks and config generation fixes.
- **Study notes:** Key reference for CI/tooling maintainers targeting early Qt 5.x.

## `sources/desktop/qtbase/dist/changes-5.1.0`
- **Purpose:** Qt 5.1 feature+bugfix release notes over 5.0.x.
- **Important symbols/configuration:** `Q_PROPERTY MEMBER` support; new `QMessageAuthenticationCode`; `QOffscreenSurface`; networking TLS/cert improvements; behavior note: QDateTime serialization reverted to pre-Qt5 semantics (`QDataStream` version 14).
- **Dependencies:** Core/property system, OpenGL offscreen rendering, network TLS/session handling.
- **Integration role:** Incremental API enhancement and compatibility correction release.
- **Risks:** Serialization behavior reversion can impact cross-version data interchange assumptions.
- **Study notes:** QtSql section explicitly missing; file itself directs readers to `changes-5.2.0` for 5.1 QtSql details.

