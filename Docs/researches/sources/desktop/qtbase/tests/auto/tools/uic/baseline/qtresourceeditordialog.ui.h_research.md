# Research: sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtresourceeditordialog.ui.h

Source group: `group-016658-2ae3a0e24968`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/previewwidget.ui`
- **Purpose:** Qt Designer XML for `qdesigner_internal::PreviewWidget`, a mixed-control preview form.
- **Important symbols/config:** `QGridLayout` root; grouped radios/checkboxes; explicit horizontal orientations; fixed `listWidget` max height.
- **Dependencies:** Standard Qt Widgets only.
- **Integration role:** Baseline input for `uic` auto-tests (paired with generated header).
- **Risks/study notes:** Uses old-style `margin` properties; layout behavior may vary by platform style.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/previewwidget.ui.h`
- **Purpose:** Generated `Ui_PreviewWidget` C++ from `previewwidget.ui`.
- **Important symbols/config:** `setupUi()`, `retranslateUi()`, `QMetaObject::connectSlotsByName`; `Q_OS_MACOS` guards around spacing/margins.
- **Dependencies:** `<QtWidgets/...>` includes only.
- **Integration role:** Golden output to verify deterministic `uic` codegen.
- **Risks/study notes:** Regenerated file warning; object name normalized (`qdesigner_internal__PreviewWidget`).

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/proxy.ui`
- **Purpose:** Proxy auth dialog UI (`ProxyDialog`) with username/password and OK/Cancel.
- **Important symbols/config:** `QDialogButtonBox`; password `echoMode=Password`; explicit `<connections>` accepted/rejected to dialog slots.
- **Dependencies:** Standard widgets.
- **Integration role:** Tests signal/slot connection parsing in `.ui`.
- **Risks/study notes:** Connection hints are designer metadata only.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/proxy.ui.h`
- **Purpose:** Generated `Ui_ProxyDialog`.
- **Important symbols/config:** Typed connects via `qOverload<>(&QDialog::accept/reject)`.
- **Dependencies:** Qt Widgets; `QAbstractButton` include pulled by button box patterns.
- **Integration role:** Baseline for modern connect syntax emission by `uic`.
- **Risks/study notes:** Any signature formatting change in `uic` will break baseline diff.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qfiledialog.ui`
- **Purpose:** Complex file dialog form using internal/private Qt file dialog widgets.
- **Important symbols/config:** Custom widgets (`QFileDialogTreeView/ListView/LineEdit/ComboBox`, `QSidebar`), tab order, vertical button box, stacked list/tree pages.
- **Dependencies:** Private headers `qfiledialog_p.h`, `qsidebar_p.h` declared in `<customwidgets>`.
- **Integration role:** Exercises `uic` support for custom widgets, tabstops, and rich layouts.
- **Risks/study notes:** Private-widget coupling means portability outside Qt internals is low.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qfiledialog.ui.h`
- **Purpose:** Generated `Ui_QFileDialog`.
- **Important symbols/config:** Includes private headers; `QT_CONFIG(tooltip)` guards; `QWidget::setTabOrder(...)` chain.
- **Dependencies:** Qt Widgets + private dialog/sidebar classes.
- **Integration role:** Golden reference for custom include emission and guarded translation code.
- **Risks/study notes:** Sensitive to feature-guard generation changes and private API naming.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qoverload.ui`
- **Purpose:** MainWindow form validating overloaded slot connections.
- **Important symbols/config:** Connections: `QSlider::valueChanged(int)->QLabel::setNum(int)`, `QLabel::linkActivated(QString)->QLCDNumber::display(QString)`.
- **Dependencies:** Standard widgets.
- **Integration role:** Input fixture for overload-resolution codegen.
- **Risks/study notes:** Intentional use of overloaded targets to test disambiguation logic.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qoverload.ui.h`
- **Purpose:** Generated `Ui_MainWindow` for overload test.
- **Important symbols/config:** Uses `qOverload<int>(&QLabel::setNum)` and `qOverload<const QString&>(&QLCDNumber::display)`.
- **Dependencies:** Qt Widgets core window classes.
- **Integration role:** Confirms `uic` emits correct typed overload helpers.
- **Risks/study notes:** Breakage here often indicates connect-template regression.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qpagesetupwidget.ui`
- **Purpose:** Page setup panel UI with paper, orientation, margins, and pages-per-sheet controls.
- **Important symbols/config:** Many `QDoubleSpinBox` bounds, buddy links, native preview widget placeholder.
- **Dependencies:** Standard widgets.
- **Integration role:** Stresses nested layouts/spacers, accessibility/tooltip metadata, buddy fields.
- **Risks/study notes:** Large tree makes baseline diffs noisy on small generator changes.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qpagesetupwidget.ui.h`
- **Purpose:** Generated `Ui_QPageSetupWidget`.
- **Important symbols/config:** `QT_CONFIG(shortcut|tooltip|accessibility)` guarded emits; buddy assignment; exact numeric maxima copied.
- **Dependencies:** Qt Widgets.
- **Integration role:** Verifies guarded codegen and large-form determinism.
- **Risks/study notes:** Conditional sections are key when diagnosing config-specific test failures.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qprintpropertieswidget.ui`
- **Purpose:** Print properties tab widget with page setup and advanced tree page.
- **Important symbols/config:** Custom widget `QPageSetupWidget` from `qpagesetupdialog_unix_p.h`; two tabs.
- **Dependencies:** Qt widgets + Unix private print header.
- **Integration role:** Checks `uic` custom container widget handling.
- **Risks/study notes:** Platform/private header dependency can complicate standalone reuse.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qprintpropertieswidget.ui.h`
- **Purpose:** Generated `Ui_QPrintPropertiesWidget`.
- **Important symbols/config:** Includes `qpagesetupdialog_unix_p.h`; tab text assignment via `indexOf`.
- **Dependencies:** Qt Widgets + private print widget class.
- **Integration role:** Baseline for customwidget include and tab codegen.
- **Risks/study notes:** Private include path stability matters for test updates.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qprintsettingsoutput.ui`
- **Purpose:** Print settings panel with Copies and Options tabs.
- **Important symbols/config:** Range radio toggles enable `from/to` spinboxes via `<connections>`; duplex/color groups.
- **Dependencies:** Standard widgets.
- **Integration role:** Tests auto-generated direct signal-slot wiring from XML.
- **Risks/study notes:** UI state defaults (`printAll`, disabled range fields) are behavior-critical.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qprintsettingsoutput.ui.h`
- **Purpose:** Generated `Ui_QPrintSettingsOutput`.
- **Important symbols/config:** Connects `printRange::toggled` to `QSpinBox::setEnabled`; `Q_OS_MACOS` guard on layout spacing.
- **Dependencies:** Qt Widgets.
- **Integration role:** Golden output for connect emission and policy/spacer serialization.
- **Risks/study notes:** Layout object names like `_3`, `_4` come from designer and are brittle by design.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qprintwidget.ui`
- **Purpose:** Printer-selection widget with properties, preview, and output file path.
- **Important symbols/config:** Buddy labels (`&Name`, `Output &file`), stretch-heavy grid, inline file browser button.
- **Dependencies:** Standard widgets.
- **Integration role:** Tests mnemonic/buddy and mixed layout generation.
- **Risks/study notes:** No explicit behavior connections; logic expected in consuming code.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qprintwidget.ui.h`
- **Purpose:** Generated `Ui_QPrintWidget`.
- **Important symbols/config:** `QT_CONFIG(shortcut)` buddy wiring; translation of ampersand mnemonics.
- **Dependencies:** Qt Widgets.
- **Integration role:** Baseline for buddy assignment and sizing policy emission.
- **Risks/study notes:** Mnemonic text changes alter both display and shortcut behavior.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qsqlconnectiondialog.ui`
- **Purpose:** SQL connection dialog collecting driver/db/user/password/host/port.
- **Important symbols/config:** `portSpinBox` special value text `Default`, range `-1..65535`, tabstops.
- **Dependencies:** Standard widgets.
- **Integration role:** Tests tab order, buddy links, and spinbox special values.
- **Risks/study notes:** Uses password echo mode; no button-box standard wiring (custom OK/Cancel buttons).

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qsqlconnectiondialog.ui.h`
- **Purpose:** Generated `Ui_QSqlConnectionDialogUi`.
- **Important symbols/config:** `QT_CONFIG(shortcut)` buddy setup, `setTabOrder` chain, explicit `okButton->setDefault(true)`.
- **Dependencies:** Qt Widgets.
- **Integration role:** Baseline for tabstop generation and default button handling.
- **Risks/study notes:** `Q_OS_MACOS` guards on spacing/margins affect platform snapshots.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtbug126265.ui`
- **Purpose:** Minimal regression fixture (likely for QTBUG-126265) with focus-policy edge case.
- **Important symbols/config:** Second button has `Qt::NoFocus`.
- **Dependencies:** Basic QWidget/QPushButton.
- **Integration role:** Ensures `focusPolicy` enum serialization/parsing survives.
- **Risks/study notes:** Tiny fixture intentionally isolates one property regression.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtbug126265.ui.h`
- **Purpose:** Generated `Ui_Form` for regression case.
- **Important symbols/config:** `pushButton_2->setFocusPolicy(Qt::FocusPolicy::NoFocus)`.
- **Dependencies:** Qt Widgets.
- **Integration role:** Golden output for focus-policy codegen.
- **Risks/study notes:** Any enum namespace formatting change will show up here.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtgradientdialog.ui`
- **Purpose:** Gradient edit dialog wrapper around custom `QtGradientEditor`.
- **Important symbols/config:** Custom widget declaration (`qtgradienteditor.h`), button box accept/reject connections.
- **Dependencies:** Custom class + standard dialog widgets.
- **Integration role:** Tests custom container widget + connection generation.
- **Risks/study notes:** Depends on external custom widget availability.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtgradientdialog.ui.h`
- **Purpose:** Generated `Ui_QtGradientDialog`.
- **Important symbols/config:** Includes `qtgradienteditor.h`; typed button-box connects with `qOverload`.
- **Dependencies:** Qt Widgets + custom gradient editor.
- **Integration role:** Baseline for custom include + standard dialog wiring.
- **Risks/study notes:** Regeneration can shift include ordering; baseline is strict.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtgradienteditor.ui`
- **Purpose:** Full gradient editor surface with preview, stops, HSV/RGB controls, zoom, and mode buttons.
- **Important symbols/config:** Extensive absolute `geometry`; custom widgets (`QtColorButton`, `QtColorLine`, `QtGradientStopsWidget`, `QtGradientWidget`); rich tooltips/whatsThis/tabstops.
- **Dependencies:** Multiple custom editor components via dedicated headers.
- **Integration role:** Heavy fixture for complex property and customwidget codegen.
- **Risks/study notes:** Uses non-layout-managed top-level geometry, making UI rigid and diff-sensitive.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtgradienteditor.ui.h`
- **Purpose:** Generated `Ui_QtGradientEditor` from large custom form.
- **Important symbols/config:** Massive widget member set; many explicit `setGeometry`; `QT_CONFIG(tooltip|whatsthis)` guarded translations; tab-order chain.
- **Dependencies:** Qt Widgets + four custom headers.
- **Integration role:** Stress baseline for large generated files and conditional text emits.
- **Risks/study notes:** High churn risk if generator formatting changes; ideal canary for regressions.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtgradientview.ui`
- **Purpose:** Gradient list management view with New/Edit/Rename/Remove toolbar-style buttons.
- **Important symbols/config:** Zero outer margins; `QToolButtonTextBesideIcon`; list widget + tabstops.
- **Dependencies:** Standard widgets.
- **Integration role:** Small fixture for button style/autorise/tab-order generation.
- **Risks/study notes:** Behavioral logic intentionally absent.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtgradientview.ui.h`
- **Purpose:** Generated `Ui_QtGradientView`.
- **Important symbols/config:** Applies tool button style/autoraise on each action button; tab order list->buttons.
- **Dependencies:** Qt Widgets.
- **Integration role:** Baseline for repeated policy emission patterns.
- **Risks/study notes:** Mostly structural; low semantic risk.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtgradientviewdialog.ui`
- **Purpose:** Dialog hosting `QtGradientView` with OK/Cancel.
- **Important symbols/config:** Custom widget from `qtgradientview.h`; standard button-box connections.
- **Dependencies:** Custom gradient view + dialog widgets.
- **Integration role:** Custom child widget wrapping test.
- **Risks/study notes:** Similar pattern to other dialog wrappers; useful cross-check consistency.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtgradientviewdialog.ui.h`
- **Purpose:** Generated `Ui_QtGradientViewDialog`.
- **Important symbols/config:** Includes `qtgradientview.h`; typed accept/reject connects.
- **Dependencies:** Qt Widgets + custom view class.
- **Integration role:** Baseline for wrapper-dialog codegen consistency.
- **Risks/study notes:** Minimal logic; mainly include/connect contract.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtresourceeditordialog.ui`
- **Purpose:** Resource editor dialog with splitter: `.qrc` file list and resource tree.
- **Important symbols/config:** Two-side toolbutton command rows; button box accept/reject.
- **Dependencies:** Standard widgets.
- **Integration role:** Tests splitter child layouts and multiple command panels.
- **Risks/study notes:** Duplicate `layoutWidget` names in XML are normalized in generated code.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qtresourceeditordialog.ui.h`
- **Purpose:** Generated `Ui_QtResourceEditorDialog`.
- **Important symbols/config:** Renamed second splitter child member `layoutWidget1`; tooltips under `QT_CONFIG(tooltip)`.
- **Dependencies:** Qt Widgets.
- **Integration role:** Baseline for object-name collision handling in generated members.
- **Risks/study notes:** Name normalization is easy to regress in codegen refactors.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qttoolbardialog.ui`
- **Purpose:** Toolbar customization dialog (actions tree, toolbar list, current actions list).
- **Important symbols/config:** Multi-panel grid; move/add/remove buttons; button box includes `Apply` and `RestoreDefaults`.
- **Dependencies:** Standard widgets.
- **Integration role:** Exercises `QTreeWidget` header text serialization and complex tab order.
- **Risks/study notes:** Uses textual arrows (`<-`, `->`) that are locale-sensitive only via translation layer.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qttoolbardialog.ui.h`
- **Purpose:** Generated `Ui_QtToolBarDialog`.
- **Important symbols/config:** Sets tree header item text in `retranslateUi`; `Q_OS_MACOS` spacing guards; multi-standard-buttons bitset.
- **Dependencies:** Qt Widgets.
- **Integration role:** Baseline for tree-header codegen and larger dialog layouts.
- **Risks/study notes:** Header-item translation path is a specific generator branch worth regression attention.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qttrid.ui`
- **Purpose:** Remote help viewer control window, intentionally using `qtTrId` translation IDs.
- **Important symbols/config:** Resource icon `:/remotecontrol/enter.png`; disabled `actionGroupBox` default; menu/action setup.
- **Dependencies:** Qt Widgets + embedded resource include `remotecontrol.qrc`.
- **Integration role:** Validates translation-ID mode input and resource icon properties.
- **Risks/study notes:** Requires resource path correctness; translation strategy differs from `QCoreApplication::translate`.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/qttrid.ui.h`
- **Purpose:** Generated `Ui_RemoteControlClass` using `qtTrId(...)`.
- **Important symbols/config:** Includes `QAction`, `QIcon`; constructs one `QIcon` reused for three buttons; all user-visible strings via `qtTrId`.
- **Dependencies:** Qt Widgets + QtGui icon/action support.
- **Integration role:** Core baseline for `uic -tr trId`-style output behavior.
- **Risks/study notes:** Any fallback to `translate()` would indicate a serious mode regression.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/querywidget.ui`
- **Purpose:** XQuery example window with input/query/output group boxes.
- **Important symbols/config:** Read-only query/output text edits, fixed minimum sizes, simple main-window shell.
- **Dependencies:** Standard widgets.
- **Integration role:** Tests nested groupbox/textedit layout generation with read-only flags.
- **Risks/study notes:** Mostly static; functionality expected in external controller logic.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/querywidget.ui.h`
- **Purpose:** Generated `Ui_QueryWidget`.
- **Important symbols/config:** `Q_OS_MACOS` spacing/margin guards in nested layouts; straightforward `retranslateUi`.
- **Dependencies:** Qt Widgets.
- **Integration role:** Baseline for common main-window + grouped editor scaffolding.
- **Risks/study notes:** Object names like `_2`/`_3` are generated from designer layout names and not semantic.

