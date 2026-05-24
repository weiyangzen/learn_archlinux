# Research: sources/desktop/qtbase/dist/changes-1.39-19980706

Source group: `group-013385-d95154f6259a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/dist/REUSE.toml`
- **Purpose:** Repository-level licensing metadata for `dist/` contents.
- **Important symbols/configuration:** `version = 1`; `[[annotations]]` with `path=["*"]`, `precedence="override"`, SPDX copyright and dual license expression.
- **Dependencies:** REUSE/SPDX tooling that parses `REUSE.toml`.
- **Integration role:** Marks all files in this subtree as documentation-licensed, affecting compliance scanning and redistribution rules.
- **Risks:** Broad wildcard override can mask per-file exceptions if later needed.
- **Study notes:** Treat this as policy input, not build/runtime input.

## FILE: `sources/desktop/qtbase/dist/changes-0.92`
- **Purpose:** API migration notes from Qt 0.91 → 0.92.
- **Important symbols/configuration:** Renames/behavior changes across `QApplication`, `QString`, `QPainter`, `QFileInfo`, `QColor`, integer-width normalization in widgets.
- **Dependencies:** Affects application code using early Qt headers/classes.
- **Integration role:** Porting checklist for source updates and deprecated call replacement.
- **Risks:** Silent semantic changes (e.g., `QString` methods returning new strings) can alter behavior without compile errors.
- **Study notes:** High-value for automated rename maps and obsolete API detection rules.

## FILE: `sources/desktop/qtbase/dist/changes-0.93`
- **Purpose:** Major changes summary for 0.92 → 0.93.
- **Important symbols/configuration:** Cursor stack semantics, `QObject::timerEvent`, `QPainter` shade helper migration to global `qDraw*`, new `QSocketNotifier`.
- **Dependencies:** GUI drawing helpers, event/timer code, async IO usage.
- **Integration role:** Tracks API relocation and new infrastructure classes.
- **Risks:** Behavior drift from cursor handling and obsolete helper usage.
- **Study notes:** Useful to trace when painting utility APIs moved out of class methods.

## FILE: `sources/desktop/qtbase/dist/changes-0.94`
- **Purpose:** 0.93 → 0.94 deltas.
- **Important symbols/configuration:** `eos()` → `eof()` in streams; `QPixmap` transparency/mask support; `QImage` 32-bit scanline alignment.
- **Dependencies:** Stream code, image/pixmap conversion paths.
- **Integration role:** Documents compatibility with iostream idioms and graphics performance changes.
- **Risks:** Pixel-access assumptions break due to alignment changes.
- **Study notes:** Key checkpoint for serialization/text-stream API naming convergence.

## FILE: `sources/desktop/qtbase/dist/changes-0.95`
- **Purpose:** 0.93 → 0.95 summary (includes 0.94-like items).
- **Important symbols/configuration:** Unified transform internals in `QPainter`, button obsolete methods, toggle support in `QPushButton`.
- **Dependencies:** Widget behavior and painter transform callers.
- **Integration role:** Transitional cleanup before 0.96 obsolescence framework.
- **Risks:** Obsolete method usage compiles but may drift toward removal.
- **Study notes:** Pair with 0.96 for full deprecation/removal timeline.

## FILE: `sources/desktop/qtbase/dist/changes-0.96`
- **Purpose:** Major migration guide 0.95 → 0.96 with explicit obsolescence policy.
- **Important symbols/configuration:** `qSuppressObsoleteWarnings()`, `-DTEST_OBSOLETE`; many type-width changes; `QDataStream` int/uint serialization changes; `QImage` 24bpp removal.
- **Dependencies:** Build flags, runtime warning behavior, stream/image consumers.
- **Integration role:** Core source-compatibility bridge and future-removal warning system.
- **Risks:** 64-bit portability issues if old stream types/pixel assumptions persist.
- **Study notes:** Crucial for tooling that flags obsolete APIs and architecture-sensitive code.

## FILE: `sources/desktop/qtbase/dist/changes-0.98`
- **Purpose:** 0.96 → 0.98 release notes with runtime/compile-impact sections.
- **Important symbols/configuration:** `QWidget::closeEvent` default changed to hide; disabled copy ops for non-copyable classes; `QListBox` internals rewritten.
- **Dependencies:** Object lifetime logic, class copy semantics.
- **Integration role:** Marks stronger compiler-enforced safety and widget lifecycle change.
- **Risks:** Code relying on implicit delete-on-close or object copying breaks.
- **Study notes:** Important for ownership-model audits in old codebases.

## FILE: `sources/desktop/qtbase/dist/changes-0.99`
- **Purpose:** 0.98 → 0.99 user-visible updates.
- **Important symbols/configuration:** `QVector` const conversion operator removal; `QWidget::sizeHint`, `setFixedSize`, `clearFocus` additions.
- **Dependencies:** Container conversions and widget layout/focus behavior.
- **Integration role:** Final pre-1.0 stabilization and API tightening.
- **Risks:** Compile breaks for implicit pointer conversions.
- **Study notes:** Useful marker for move toward explicitness in container APIs.

## FILE: `sources/desktop/qtbase/dist/changes-1.0`
- **Purpose:** 0.99 → 1.0 transition notes.
- **Important symbols/configuration:** Removal of all pre-1.0 obsoleted functions; `QDialog` now inherits `QWidget`; file-loading constructors for `QBitmap`/`QPixmap`.
- **Dependencies:** Legacy compatibility layers, dialog inheritance assumptions.
- **Integration role:** Hard boundary where compatibility shims were dropped.
- **Risks:** Large compile failures for projects not migrated off obsolete APIs.
- **Study notes:** Treat as cleanup cutoff point in migration scripts.

## FILE: `sources/desktop/qtbase/dist/changes-1.1`
- **Purpose:** 1.0 → 1.1 changes with new class introductions.
- **Important symbols/configuration:** Focus policy overhaul; `Q_DECLARE` rename; added `QTabDialog`, `QMultiLineEditor`, layout classes, `QToolTip`.
- **Dependencies:** Keyboard navigation, layout subsystem.
- **Integration role:** Expands core widget/layout architecture.
- **Risks:** Runtime UX shifts from new focus defaults and font matching tweaks.
- **Study notes:** Key origin point for modern layout-based composition in Qt.

## FILE: `sources/desktop/qtbase/dist/changes-1.2`
- **Purpose:** 1.1 → 1.2 updates and deprecations.
- **Important symbols/configuration:** Alignment bug fix in `QGridLayout`; deferred move/resize events; `setColorSpec` replacing `setColorMode`; OpenGL classes (`QGLWidget` etc.).
- **Dependencies:** Layout alignment behavior, OpenGL extension build (`qgl`).
- **Integration role:** Adds graphics extension and tightens event guarantees.
- **Risks:** Existing layout workarounds become wrong after fix.
- **Study notes:** Good checkpoint for event-order assumptions.

## FILE: `sources/desktop/qtbase/dist/changes-1.30`
- **Purpose:** 1.2 → 1.30 major feature expansion.
- **Important symbols/configuration:** New classes (`QProgressBar`, `QMovie`, validators/layout helpers), extension directories (`nsplugin`, `imageio`, OpenGL move), large list of new methods.
- **Dependencies:** Extension build/layout, widget APIs, style/accelerator handling.
- **Integration role:** Broad platform and UX capability uplift.
- **Risks:** Behavior shifts in keyboard traversal/accelerators and color/light calculations.
- **Study notes:** Dense API-growth file; useful for capability timeline mapping.

## FILE: `sources/desktop/qtbase/dist/changes-1.31`
- **Purpose:** Bug-fix-only release notes for 1.30 → 1.31.
- **Important symbols/configuration:** Fixes in button fonts/toggling, popup/menu activation, focus movement, keyboard layout edge cases.
- **Dependencies:** Widget internals and platform compiler compatibility.
- **Integration role:** Stabilization pass after 1.30 feature growth.
- **Risks:** Low API risk; mostly runtime correctness shifts.
- **Study notes:** Good for pinpointing regressions introduced in 1.30.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980327`
- **Purpose:** Detailed commit-style changelog snapshot for Qt 1.39 era.
- **Important symbols/configuration:** Large set of per-file deltas; new classes (`QSplitter`, `QMainWindow`, `QToolBar`, `QIconSet`, etc.); printing, painter, GIF/image IO, makefile system changes.
- **Dependencies:** Nearly all core modules (`kernel`, `widgets`, `dialogs`, `tools`, extensions).
- **Integration role:** Fine-grained provenance for feature emergence and bug fixes.
- **Risks:** Historical notes include acknowledged hacks/known inefficiencies; behavior may be transitional.
- **Study notes:** Use for archaeology-level tracing, not normative API documentation.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980406`
- **Purpose:** Follow-up commit log snapshot (late Mar–early Apr 1998).
- **Important symbols/configuration:** `QRegion` new APIs (`boundingRect`, rect extraction), `QPrinter` color mode work, `QScrollView` child/focus model evolution, `drawTiledPixmap` introduction.
- **Dependencies:** Painter/region/scrollview internals and platform backends.
- **Integration role:** Captures rapid API maturation before 1.40.
- **Risks:** Mixed partial implementations (e.g., platform-specific completeness).
- **Study notes:** Valuable for sequencing when capabilities were first added vs stabilized.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980414`
- **Purpose:** Additional incremental 1.39-era fixes.
- **Important symbols/configuration:** File dialog static initializer behavior, PostScript encoding overhaul, palette inheritance behavior change, region implementation refactor.
- **Dependencies:** Dialog, printing, widget palette propagation, region backend.
- **Integration role:** Bridges bugfixes and behavior changes entering 1.40.
- **Risks:** Explicit “CHANGED BEHAVIOUR” on palette inheritance can alter app theming.
- **Study notes:** Watch for behavior-affecting fixes hidden inside mostly-bugfix streams.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980506`
- **Purpose:** Large mixed changelog across docs, dialogs, DnD, printing, region, and portability.
- **Important symbols/configuration:** DnD APIs iterating quickly; `QSignalMapper` introduction; `QDir::drives`; repeated region serialization/implementation changes.
- **Dependencies:** Drag/drop stack, platform backends, qdoc/moc/toolchain.
- **Integration role:** Heavy pre-1.40 consolidation.
- **Risks:** Binary/API churn in rapidly changing subsystems (DnD, file dialog internals).
- **Study notes:** Cross-check duplicates/reverts in nearby snapshots before drawing conclusions.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980529`
- **Purpose:** Late 1.39 cycle fixes with major DnD/event and layout adjustments.
- **Important symbols/configuration:** Public `QAsyncImageIO` classes, new show/hide events, region serialization format transition prep for Qt 2.x, removal of layout helper widgets from library.
- **Dependencies:** Event loop/post events, serialization compatibility, widgets/layout modules.
- **Integration role:** Prepares 1.40/2.0 boundaries and subsystem cleanup.
- **Risks:** Serialized region format compatibility caveat between 1.3x and 2.x.
- **Study notes:** Critical file for persistence/interchange compatibility planning.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980611`
- **Purpose:** Mixed updates including docs, printer discovery, propagation defaults, and many renames.
- **Important symbols/configuration:** `QWidgetStack` propagation defaults; printer config parsing; “Big Renaming of ’98” (short names to long canonical names).
- **Dependencies:** Build/include paths, compatibility headers, docs/tooling.
- **Integration role:** Major naming/compatibility transition before 1.40 release.
- **Risks:** Include-name churn and compatibility-header movement can break builds.
- **Study notes:** Essential for mapping legacy header aliases to canonical names.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980616`
- **Purpose:** Continuation of broad rename/cleanup and compatibility wrapper movement.
- **Important symbols/configuration:** Massive one-line rename edits across sources/examples; creation of `qapplication.*`, `qwidget.*`, etc.; old compatibility headers relocated.
- **Dependencies:** Entire codebase include graph and project files.
- **Integration role:** Structural normalization of filenames/APIs for upcoming versions.
- **Risks:** Merge conflicts and fragile downstream patches due to sweeping mechanical changes.
- **Study notes:** Treat as mechanical migration wave; pair with scripts for bulk include rewrites.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980623`
- **Purpose:** DnD and file dialog refinement snapshot plus example additions.
- **Important symbols/configuration:** New dragdrop example, `QDragObject` API evolution, `QFocusData` publicization, file dialog multi-column behavior fixes.
- **Dependencies:** DnD managers/events, widget focus internals, examples build.
- **Integration role:** Stabilizes public drag/drop model and developer guidance.
- **Risks:** DnD API still moving; behavior differences across X11/Windows.
- **Study notes:** Useful for understanding rationale behind later `QDropSite`/multi-format drag APIs.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980625`
- **Purpose:** Short incremental log focused on DnD and splitter/example polishing.
- **Important symbols/configuration:** `QDropSite` initial check-in, reworked DnD, `QSplitter` API/behavior tweaks.
- **Dependencies:** Kernel DnD stack, widget APIs, examples.
- **Integration role:** Near-final hardening before 1.40.
- **Risks:** Explicit “WILL BREAK OLD CODE” around splitter changes.
- **Study notes:** Good pinpoint for when drop-site abstraction became first-class.

## FILE: `sources/desktop/qtbase/dist/changes-1.39-19980706`
- **Purpose:** Final pre-1.40 stabilization/docs and DnD/API cleanup.
- **Important symbols/configuration:** QCache docs completion, DnD renaming for copy/move semantics, moc preprocessor improvements, version bump to 1.40.
- **Dependencies:** Documentation tooling, moc, DnD subsystems, build metadata.
- **Integration role:** Release-candidate polish and semantic naming cleanup.
- **Risks:** Late-stage API renames can invalidate near-final client code.
- **Study notes:** Signals transition from churn to release readiness.

## FILE: `sources/desktop/qtbase/dist/changes-1.40`
- **Purpose:** Official 1.40 feature summary from 1.33.
- **Important symbols/configuration:** New widgets/support/drag-and-drop/asynchronous IO classes; deprecated `QPixmap` optimization APIs and replacements.
- **Dependencies:** Core widgets, DnD stack, async IO, extension docs integration.
- **Integration role:** Milestone release defining large new surface area.
- **Risks:** Migration needed for deprecated pixmap APIs and expanded event model.
- **Study notes:** Canonical high-level reference for 1.40 capabilities.

## FILE: `sources/desktop/qtbase/dist/changes-1.41`
- **Purpose:** 1.40 → 1.41 user-visible changes.
- **Important symbols/configuration:** Windows DLL availability; improved DnD; masked widget APIs (`setMask/clearMask`); large-range scrollbars.
- **Dependencies:** Platform packaging (DLL), widget/event handling.
- **Integration role:** Incremental feature + portability/UX improvements.
- **Risks:** Mostly low; behavior shifts in DnD and large-range controls.
- **Study notes:** Note for deploy/runtime model change on Windows.

## FILE: `sources/desktop/qtbase/dist/changes-1.42`
- **Purpose:** 1.41 → 1.42 bugfix and behavior note.
- **Important symbols/configuration:** `QKeyEvent::isAccepted()` default now consistently true; guidance to call `e->ignore()` where needed.
- **Dependencies:** Key event handlers, dialog key processing.
- **Integration role:** Correctness fix with possible app-level input regressions.
- **Risks:** Enter/Return handling may break in apps depending on prior bug.
- **Study notes:** Key file for debugging unexpected key handling after upgrade.

## FILE: `sources/desktop/qtbase/dist/changes-2.0.1`
- **Purpose:** Qt 2.0.1 bugfix release notes.
- **Important symbols/configuration:** Cross-platform and platform-specific fixes; runtime-affecting fixes marked with `*`.
- **Dependencies:** Broad (layout, codecs, painter, mime, widget, font, DnD).
- **Integration role:** Maintenance stabilization while preserving 2.0 API compatibility.
- **Risks:** Runtime behavior changes despite API compatibility.
- **Study notes:** `*` markers are priority for regression test selection.

## FILE: `sources/desktop/qtbase/dist/changes-2.00`
- **Purpose:** High-level overview of Qt 2.0 vs 1.x.
- **Important symbols/configuration:** Unicode `QString` (old string becomes `QCString`), rich text stack, new containers, style/session/layout changes, removed classes list.
- **Dependencies:** Entire framework and porting docs/tools.
- **Integration role:** Major-version migration guide and conceptual architecture shift.
- **Risks:** Not binary compatible with 1.x; partial source compatibility only.
- **Study notes:** Pair with “Porting from Qt 1.x to Qt 2.0” for concrete migrations.

## FILE: `sources/desktop/qtbase/dist/changes-2.00beta1`
- **Purpose:** Early Qt 2 beta summary.
- **Important symbols/configuration:** Initial listing of major 2.0 feature pillars (Unicode, styles, rich text, new containers/dialogs/layout/session mgmt).
- **Dependencies:** Same foundational systems as final 2.0.
- **Integration role:** Baseline for beta-era change tracking.
- **Risks:** Beta-level instability and later incompatibility.
- **Study notes:** Useful for timeline, not for strict API guarantees.

## FILE: `sources/desktop/qtbase/dist/changes-2.00beta2`
- **Purpose:** Beta2-specific fixes plus repeated major-change summary.
- **Important symbols/configuration:** `configure` fixes, platform fixes, `QWidget` flag `WStyle_Dialog`, printer/file dialog fixes.
- **Dependencies:** Build system and key UI modules.
- **Integration role:** Tracks stabilization from beta1.
- **Risks:** Explicitly not binary compatible with beta1.
- **Study notes:** Distinguish beta-to-beta compatibility from 1.x-to-2.x migration.

## FILE: `sources/desktop/qtbase/dist/changes-2.00beta3`
- **Purpose:** Beta3 delta list.
- **Important symbols/configuration:** Custom layout API change (`removeCurrent`→`takeCurrent`), `QLabel` margin rename (`setIndent`/`indent`), accelerator and rich text improvements.
- **Dependencies:** Layout subclasses and label consumers.
- **Integration role:** Late API shaping before 2.0 final.
- **Risks:** Binary incompatibility with beta2; source updates required.
- **Study notes:** Good example of pre-release API churn in extension points.

## FILE: `sources/desktop/qtbase/dist/changes-2.1.0`
- **Purpose:** Major 2.1 overview since 2.0.2.
- **Important symbols/configuration:** Property system (`Q_PROPERTY` + moc update), `QWorkspace` MDI, `QIconView`, network-aware `QFileDialog`, many class enhancements, runtime behavior caveats (stream format version 3, painter/palette/font changes).
- **Dependencies:** moc, layout system, rich text, networking extensions, serialization.
- **Integration role:** Major functional expansion while preserving 2.0 binary compatibility.
- **Risks:** Behavior and serialization format changes can affect interoperability.
- **Study notes:** Prioritize `QDataStream::setVersion()` implications for mixed-version data exchange.

## FILE: `sources/desktop/qtbase/dist/changes-2.1.1`
- **Purpose:** 2.1.1 maintenance release notes.
- **Important symbols/configuration:** Platform/compiler fixes, OpenGL extension update notice, targeted widget/layout/codec fixes.
- **Dependencies:** Toolchains, X11/MS-Windows specifics, extension modules.
- **Integration role:** Compatibility-preserving bugfix release.
- **Risks:** Minor layout behavior change noted for sublayouts/subwidgets.
- **Study notes:** Includes Qt/Embedded-specific deltas; separate if desktop-only research.

## FILE: `sources/desktop/qtbase/dist/changes-2.2.0`
- **Purpose:** Major 2.2 overview since 2.1.
- **Important symbols/configuration:** Qt Designer emphasis, modularized Qt distribution, multithreading classes (`QThread`, `QMutex`, `QCondition`), new modules (Network/Canvas/Table/XML), new action system (`QAction`, `QActionGroup`).
- **Dependencies:** Build/module selection, thread primitives, designer integration.
- **Integration role:** Platform for larger app architectures and tooling workflows.
- **Risks:** Module split changes packaging/build expectations.
- **Study notes:** Strong inflection point from monolithic to modular Qt structure.

## FILE: `sources/desktop/qtbase/dist/changes-2.2.1`
- **Purpose:** 2.2.1 maintenance and compatibility correction.
- **Important symbols/configuration:** Fixes 2.2.0 binary compatibility issue (`QRect::contains` signature problem), thread/platform fixes, designer and library bugfixes.
- **Dependencies:** ABI compatibility across 2.1/2.2, widgets/layout/font/codec subsystems.
- **Integration role:** Critical patch for safe 2.2 adoption.
- **Risks:** Running on 2.2.0 specifically may break binaries from other versions.
- **Study notes:** Upgrade urgency is explicitly called out; noteworthy for release engineering.

## FILE: `sources/desktop/qtbase/dist/changes-2.2.2`
- **Purpose:** 2.2.2 bugfix release notes.
- **Important symbols/configuration:** Fixes across OpenGL detection, designer/uic, many widgets, printing, codecs, X11/Windows specifics; adds `RC2UI` tool mention.
- **Dependencies:** Broad library and toolchain components.
- **Integration role:** Stability/performance hardening while maintaining 2.2.1 compatibility.
- **Risks:** Mostly low API risk; runtime behavior and rendering differences possible.
- **Study notes:** Dense bugfix list is valuable for triaging legacy platform issues.

## FILE: `sources/desktop/qtbase/dist/changes-3.0.0`
- **Purpose:** Major Qt 3.0 release overview and post-beta detailed notes.
- **Important symbols/configuration:** New SQL module, plugin architecture (`QLibrary`, plugin classes), enhanced Unicode/BiDi/Arabic shaping, rich text editor evolution, dock windows, `QSettings`, `QProcess`, XML DOM2/namespaces, SVG, qmake, Qt Linguist/Assistant.
- **Dependencies:** Multiple new modules/tools, platform support including first native Mac OS X port.
- **Integration role:** Fundamental platform evolution from Qt 2.x to 3.x; source-compatible intent but mandatory recompile.
- **Risks:** Not binary compatible with 2.x; broad behavioral/internal redesign impacts.
- **Study notes:** Treat as strategic migration anchor; combine with beta notes for full API change chronology.

