# Research: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/16-actions-font-disable.png

Source group: `group-012572-ebe2b27fe76b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/16-actions-addfont.png
- Purpose: 16x16 action icon for “add/install font” UI affordances.
- Important symbols/configuration: PNG with alpha; Inkscape metadata (`Software=www.inkscape.org`).
- Dependencies: Installed into hicolor theme via `ecm_install_icons`; resolved through `QIcon::fromTheme`.
- Integration role: Used by toolbar/menu actions in the KCM where small icons are needed.
- Risks: Asset-only file; risk is visual inconsistency with theme updates.
- Study notes: Pair with 22x22 variant to keep icon semantics consistent across sizes.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/16-actions-font-disable.png
- Purpose: 16x16 action icon for disabling fonts.
- Important symbols/configuration: PNG RGBA, Inkscape-generated metadata.
- Dependencies: Icon theme packaging through CMake icon install step.
- Integration role: Used in group/font context menus and buttons where disable action is exposed.
- Risks: Name must stay stable (`font-disable`) to match `QIcon::fromTheme` lookups.
- Study notes: Verify visual distinction vs enable icon at small size.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/16-actions-font-enable.png
- Purpose: 16x16 action icon for enabling fonts.
- Important symbols/configuration: PNG asset with hicolor install path.
- Dependencies: Theme lookup by symbolic icon name in UI code.
- Integration role: Used for enable operations in list/group controls.
- Risks: Theme fallback behavior can mask missing install-time issues.
- Study notes: Keep naming aligned with actions in `FontListView`/`GroupListView`.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/16-actions-fontstatus.png
- Purpose: 16x16 status icon representing font/group status.
- Important symbols/configuration: Static PNG in icon set.
- Dependencies: Installed by CMake and consumed via theme lookup.
- Integration role: Appears in places where status indicators are shown (directly or as fallback imagery).
- Risks: Status semantics rely more on `dialog-ok`/`dialog-cancel` at runtime; this asset may be underused.
- Study notes: Check runtime icon name usage if pruning legacy assets.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/22-actions-addfont.png
- Purpose: 22x22 “add font” icon for medium-size UI controls.
- Important symbols/configuration: PNG with alpha channel; Inkscape metadata.
- Dependencies: Installed to hicolor via `ecm_install_icons`.
- Integration role: Higher-DPI/medium toolbar contexts.
- Risks: If only one size is themed, scaling artifacts can occur.
- Study notes: Keep 16/22 sets visually matched for action recognizability.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/22-actions-font-disable.png
- Purpose: 22x22 “disable font” icon.
- Important symbols/configuration: Raster icon asset.
- Dependencies: KDE icon install and lookup pipeline.
- Integration role: Medium-size disable actions.
- Risks: Mismatch with `font-enable` icon language can cause UX ambiguity.
- Study notes: Validate legibility against light/dark palettes.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/22-actions-font-enable.png
- Purpose: 22x22 “enable font” icon.
- Important symbols/configuration: PNG theme asset.
- Dependencies: Installed in hicolor icon theme directory.
- Integration role: Medium-size enable action presentation.
- Risks: If missing at runtime, fallback icon may hide packaging regressions.
- Study notes: Test icon presence with `QIcon::fromTheme` lookup diagnostics.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/22-actions-fontstatus.png
- Purpose: 22x22 status icon for font/group status contexts.
- Important symbols/configuration: Raster icon asset.
- Dependencies: CMake icon installation.
- Integration role: Complements 16x16 status icon for larger UI slots.
- Risks: May be legacy if status rendering now primarily uses generic dialog icons.
- Study notes: Track actual theme key usage before modifying/removing.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/ActionLabel.cpp
- Purpose: Animated spinner-like label for long-running actions (scan/install/update).
- Important symbols/configuration: `CActionLabel`, `constNumIcons=8`, static `theIcons[]`, rotation helpers (`rotateMatrix`).
- Dependencies: Qt Widgets (`QLabel`, `QTimer`, `QTransform`), KDE `KIconLoader`.
- Integration role: Shared progress affordance in dialogs (`DuplicatesDialog`, `JobRunner`).
- Risks: Static global cache (`theUsageCount`, `theIcons`) is not thread-safe; assumes UI-thread-only usage.
- Study notes: Rotation uses precomputed pixmaps to reduce per-frame cost.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/ActionLabel.h
- Purpose: Declaration for animated action label widget.
- Important symbols/configuration: `startAnimation()`, `stopAnimation()`, private slot `rotateIcon()`.
- Dependencies: Qt object system (`Q_OBJECT`), `QTimer`.
- Integration role: Simple reusable UI component for busy state feedback.
- Risks: `m_count` relies on explicit reset paths; misuse could desync icon frame state.
- Study notes: Good candidate for replacement with standard busy indicator if modernizing UI.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/CMakeLists.txt
- Purpose: Builds and installs the `kcm_fontinst` plugin and related icons/knsrc file.
- Important symbols/configuration: `kcoreaddons_add_plugin`, `target_link_libraries`, `ecm_install_icons`.
- Dependencies: KF6 modules (`KCMUtils`, `KIO*`, `IconThemes`, etc.), X11, internal `kfontinst*` libs.
- Integration role: Defines build graph and deployment paths for System Settings KCM.
- Risks: `16-actions-addfont.png` appears twice in icon list; likely harmless but noisy/duplicative.
- Study notes: Sources list pulls in shared SRCS vars (`libkfontinstview_SRCS`, etc.) from parent scope.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/DuplicatesDialog.cpp
- Purpose: Duplicate-font scan UI and deletion workflow.
- Important symbols/configuration: `CDuplicatesDialog`, `CFontFileList` (worker thread), `CFontFileListView` (mark/delete UI), column enums.
- Dependencies: `CFontList`, `CJobRunner`, `CFcEngine`, Qt Widgets, KMessageBox/KPropertiesDialog.
- Integration role: Invoked from main KCM to identify duplicate files and remove selected ones.
- Risks: Custom thread termination flag (`m_terminated`) has no synchronization; logic depends on cooperative checks.
- Study notes: Handles case-sensitive duplicate filenames in same folder (`a.ttf` vs `a.TTF`) via `TFile` + custom equality/hash.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/DuplicatesDialog.h
- Purpose: Declarations for duplicate scan dialog, worker thread, and result tree view.
- Important symbols/configuration: `CFontFileList::TFontMap`, nested `TFile` link-back structure, signals `haveDeletions`, `finished`.
- Dependencies: `JobRunner.h`, `Misc.h`, Qt `QDialog/QThread/QTreeWidget`.
- Integration role: Encapsulates scan+selection+execution logic separate from main module.
- Risks: `CFontFileList::terminate()` name can be confused with `QThread::terminate()` semantics.
- Study notes: `TFile` stores iterator into `TFontMap`; safe only while map iterator validity is preserved.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FcQuery.cpp
- Purpose: Asynchronously runs `fc-match -v` and parses matched font/file metadata.
- Important symbols/configuration: `CFcQuery::run`, `procExited`, helper `getInt`, fields `m_file/m_font`.
- Dependencies: `QProcess`, Fontconfig output format, `FC::createName`.
- Integration role: Powers “FontConfig Match” filter mode in proxy model.
- Risks: Parser is format-sensitive to `fc-match -v` textual output tokens (`"(i)(s)"`, `"\"(s)"`).
- Study notes: Reuses one process object; kills previous query before starting a new one.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FcQuery.h
- Purpose: Interface for fontconfig query helper object.
- Important symbols/configuration: `run(query)`, accessors `font()/file()`, `finished()` signal.
- Dependencies: Qt `QObject`, `QProcess` forward decl.
- Integration role: Async boundary between UI filtering and external `fc-match`.
- Risks: No stderr handling; silent parse failures become empty result.
- Study notes: Lightweight wrapper, intentionally stateful for last query result.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontFilter.cpp
- Purpose: Filter bar UI (text + criteria menu) for font list filtering.
- Important symbols/configuration: criteria enum usage (`CRIT_*`), dynamic foundry/filetype/writing-system menus, `criteriaChanged/queryChanged` emits.
- Dependencies: Qt Widgets, KDE actions (`KSelectAction`, `KToggleAction`), `QMimeDatabase`, `CFontList::fontMimeTypes`.
- Integration role: Front-end control feeding `CFontListSortFilterProxy`.
- Risks: Uses proxy-style workaround; behavior depends on parent style internals and menu action state transitions.
- Study notes: File type criteria stores extensions derived from MIME glob patterns.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontFilter.h
- Purpose: Public API and state for filter control widget.
- Important symbols/configuration: `ECriteria`, `setFoundries`, signals with criteria/writing-system/file-type payload.
- Dependencies: Qt UI types and icon/action structures.
- Integration role: Contract between filter UI and font list view/proxy.
- Risks: Manual synchronization of `m_currentCriteria`, `m_currentWs`, `m_currentFileTypes` can drift if new criteria added.
- Study notes: `NUM_CRIT`-indexed arrays require enum/order discipline.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontFilterProxyStyle.cpp
- Purpose: Pass-through style proxy to tweak specific style behavior without full stylesheet usage.
- Important symbols/configuration: Nearly all `QStyle` virtuals forward to parent widget’s style.
- Dependencies: Qt `QStyle`, parent widget hierarchy.
- Integration role: Used by `CFontFilterStyle` to adjust line-edit content rect overlap.
- Risks: `style()` assumes `parent->parentWidget()` exists; hierarchy changes could break.
- Study notes: Legacy compatibility shim for Qt stylesheet/font issues.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontFilterProxyStyle.h
- Purpose: Declaration of forwarding proxy style class.
- Important symbols/configuration: Full set of overridden `QStyle` methods.
- Dependencies: Qt style API.
- Integration role: Extension point enabling narrow style overrides with default behavior passthrough.
- Risks: Large override surface increases maintenance burden on Qt API changes.
- Study notes: Minimal logic by design; mostly delegation.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontInstInterface.h
- Purpose: Thin typed DBus interface wrapper for fontinst service.
- Important symbols/configuration: `FontInstInterface : OrgKdeFontinstInterface` constructed with interface name/path/session bus.
- Dependencies: Generated DBus interface (`FontinstIface.h`), constants from `FontInst.h`.
- Integration role: Central DBus access object for job/model operations.
- Risks: Hard-coded interface/path coupling to backend contract.
- Study notes: Instantiated globally in `JobRunner.cpp` via `Q_GLOBAL_STATIC`.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontList.cpp
- Purpose: Core model/view logic for fonts, filtering, sorting, drag-drop, and context actions.
- Important symbols/configuration: `CFontList`, `CFamilyItem`, `CFontItem`, `CFontListSortFilterProxy`, `CFontListView`, `fontMimeTypes`.
- Dependencies: DBus backend (`OrgKdeFontinstInterface`), `CJobRunner`, `CFcQuery`, `CGroupListItem`, Qt model/view, KIO/KDE UI.
- Integration role: Primary data backbone of the KCM; all major actions route through this layer.
- Risks: High complexity; manual `beginInsertRows/removeRows` bookkeeping is error-prone; heavy use of pointer-based `internalPointer` casting.
- Study notes: Filter pipeline supports family/style/foundry/fontconfig/file/path/type/writing-system and group scoping with debounce timers.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontList.h
- Purpose: Type declarations for font model hierarchy, proxy, and view.
- Important symbols/configuration: `EColumns`, model APIs, nested item types, signals (`listingPercent`, `itemsSelected`, etc.).
- Dependencies: Internal font/family/style/file/job/filter headers + Qt model/view types.
- Integration role: Defines contracts consumed by KCM UI and group/filter components.
- Risks: Broad header coupling increases rebuild and change impact.
- Study notes: `KFI_FONT_DRAG_MIME` defines drag payload contract shared with group view.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontsPackage.cpp
- Purpose: Extracts bundled font package archives into temp directory for install.
- Important symbols/configuration: `FontsPackage::extract`, hidden-font unhide rename, `KFI_TMP_DIR_PREFIX`.
- Dependencies: `KZip`, `QTemporaryDir`, filesystem utilities from `Misc`.
- Integration role: Pre-install normalization path for `.fontspackage`-like inputs.
- Risks: Uses C `::rename` without explicit error handling; partial extraction failure handling is minimal.
- Study notes: `tempDir` is caller-owned pointer-to-pointer to allow lazy creation and reuse.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/FontsPackage.h
- Purpose: Declaration for package extraction helper.
- Important symbols/configuration: `QSet<QUrl> extract(const QString&, QTemporaryDir**)`.
- Dependencies: Qt URL/container types.
- Integration role: Called by KCM add-font flow before dispatching install jobs.
- Risks: API communicates ownership implicitly; caller must manage `QTemporaryDir*` lifecycle.
- Study notes: Narrow, single-function utility namespace.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/GroupList.cpp
- Purpose: Model/view and persistence for font groups (standard + custom).
- Important symbols/configuration: `CGroupListItem` types (`ALL/PERSONAL/SYSTEM/UNCLASSIFIED/CUSTOM`), XML tags (`groups/group/family`), DnD behavior.
- Dependencies: `FontList` item types, `Misc`, Qt model/view + XML, KDE UI messaging/icons.
- Integration role: Drives left-pane grouping and group-based bulk operations.
- Risks: Uses mutable in-memory group state with delayed save; external file edits rely on timestamp-based rescan.
- Study notes: Drop semantics are context-sensitive (add/remove/move between personal/system) and emit higher-level signals.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/GroupList.h
- Purpose: Public declarations for group data model and group tree view.
- Important symbols/configuration: group item union `Data`, model methods (`createGroup/removeGroup/merge`), view signals (`moveFonts`, `addFamilies`, `removeFamilies`).
- Dependencies: `FontList.h`, Qt model/view.
- Integration role: API surface used by `CKCmFontInst` to coordinate grouping workflows.
- Risks: Union field meaning depends on `EType`; misuse can create subtle bugs.
- Study notes: Includes internal friend access for view/item coordination.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/JobRunner.cpp
- Purpose: Modal operation runner for install/remove/enable/disable/move/update workflows via DBus backend.
- Important symbols/configuration: `CJobRunner::exec`, command enum handling, page state machine (`PAGE_PROGRESS/SKIP/ERROR/CANCEL/COMPLETE`), error mapping.
- Dependencies: `FontInstInterface` DBus, KIO jobs, `ActionLabel`, Qt dialogs/widgets, fontconfig/X11.
- Integration role: Central execution orchestrator used by KCM and duplicate cleanup flows.
- Risks: Typo `contineuToNext` indicates legacy code quality; complex state transitions around cancel/autoskip are fragile.
- Study notes: Handles remote URLs by localizing/copying before install and supports Type1 AFM/PFM companion logic.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/JobRunner.h
- Purpose: Declaration for operation runner dialog and sortable job items.
- Important symbols/configuration: `Item` subtype (`TYPE1_*`), `ECommand`, static DBus helpers, `configuring` signal.
- Dependencies: `FontInstInterface.h`, Qt dialog primitives.
- Integration role: Shared command execution contract across module features.
- Risks: `Item` inherits `QUrl`, which can blur identity vs payload fields (`fileName`, `isDisabled`).
- Study notes: `encode(family, style, system)` defines URL-based command payload schema.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/KCmFontInst.cpp
- Purpose: Main KDE Control Module implementation and UI composition.
- Important symbols/configuration: `CKCmFontInst`, splitter/layout setup, button actions, preview modes, command dispatch (`doCmd`), status bar logic.
- Dependencies: Nearly all local components (`FontList`, `GroupList`, `JobRunner`, `PreviewList`, `DuplicatesDialog`, `FontsPackage`) + KDE frameworks.
- Integration role: Top-level coordinator for user interactions and state synchronization.
- Risks: Large monolithic controller with many responsibilities; high coupling and signal wiring density.
- Study notes: Uses slow-update mode around backend operations to batch model churn and then refresh status/groups.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/KCmFontInst.h
- Purpose: Declarations for main KCM class slots/helpers/member state.
- Important symbols/configuration: slot-rich interface for all UI actions; private helpers for toggling/printing/group selection.
- Dependencies: group/job/config/UI types.
- Integration role: Public slot surface bound to menus/buttons/signals created in constructor.
- Risks: Many mutable UI pointers and cross-component state flags increase lifecycle complexity.
- Study notes: Tracks deleted families for post-operation group cleanup.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/PreviewList.cpp
- Purpose: Multi-font preview list model and delegate rendering.
- Important symbols/configuration: `CPreviewList`, `CPreviewListView`, delegate with pixmap caching (`QPixmapCache`) and `CFcEngine::drawPreview`.
- Dependencies: `CFcEngine`, font model item types, Qt painting/view classes, X11 DPI helper.
- Integration role: Activated when multiple fonts are selected; complements single-font preview widget.
- Risks: Global static `theFcEngine` and large cached pixmaps may affect memory behavior.
- Study notes: Cache key includes font name/style and text color; refresh clears global pixmap cache.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/PreviewList.h
- Purpose: Type declarations for preview list item/model/view.
- Important symbols/configuration: `CPreviewListItem` payload (`name/style/file/index`), `showFonts`, `refreshPreviews`.
- Dependencies: Qt model/view.
- Integration role: Interface used by `CKCmFontInst` for list-style preview mode.
- Risks: Minimal; mostly straightforward container model.
- Study notes: Model is read-only (`ItemIsEnabled` only), focused on display rendering.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/PrintDialog.cpp
- Purpose: Small modal dialog to choose print sample size preset.
- Important symbols/configuration: `CPrintDialog`, combo entries (`Waterfall`, `12pt` … `48pt`), OK/Cancel button box.
- Dependencies: Qt widgets, i18n.
- Integration role: Pre-step before spawning external font printer helper.
- Risks: Preset index contract must match consumer mapping (`constSizes` in `KCmFontInst.cpp`).
- Study notes: Keyboard shortcut Ctrl+Enter assigned to accept.

## FILE: sources/desktop/plasma-workspace/kcms/kfontinst/kcmfontinst/PrintDialog.h
- Purpose: Declaration for print-size selection dialog.
- Important symbols/configuration: `exec(int size)` returns accepted-state bool, `chosenSize()` index accessor.
- Dependencies: `QDialog`, `QComboBox`.
- Integration role: Lightweight UI contract for print workflow.
- Risks: API communicates size by index, not explicit enum; brittle if option order changes.
- Study notes: Simple and isolated; easy to modernize with enum-backed mapping.

