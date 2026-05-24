# Research: sources/desktop/qtbase/tests/auto/tools/uic/baseline/Dialog_with_Buttons_Bottom.ui.h

Source group: `group-016655-7abb8ce849f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/.gitattributes`
- **Purpose:** Enforces file-level git text behavior for baseline fixture stability.
- **Key config:** `Widget.ui -crlf` disables CRLF normalization for that file.
- **Dependencies:** Git attributes engine.
- **Integration role:** Keeps `Widget.ui` byte-exact for `uic` baseline comparison.
- **Risks/study notes:** Line-ending drift is a common false-positive source in golden-file tests.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Dialog_with_Buttons_Bottom.ui`
- **Purpose:** UI fixture for a `QDialog` with bottom horizontal `QDialogButtonBox`.
- **Key symbols/config:** `buttonBox`, `orientation=Horizontal`, `standardButtons=Cancel|Ok`, accepted/rejected connections to `accept()/reject()`.
- **Dependencies:** Qt Designer `.ui` schema, `QDialog`, `QDialogButtonBox`.
- **Integration role:** Input to `uic`; validates geometry/orientation/button wiring generation.
- **Risks/study notes:** Absolute geometry makes this a structural regression target, not responsive-layout behavior.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Dialog_with_Buttons_Bottom.ui.h`
- **Purpose:** Golden generated header for the previous `.ui`.
- **Key symbols/config:** `Ui_Dialog::setupUi`, `retranslateUi`, `QObject::connect` with `qOverload<>`, `QMetaObject::connectSlotsByName`.
- **Dependencies:** QtCore + QtWidgets includes (`QDialog`, `QDialogButtonBox`, etc.).
- **Integration role:** Expected `uic` output for test diffing.
- **Risks/study notes:** Sensitive to `uic` output formatting/API-style changes across Qt versions.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Dialog_with_Buttons_Right.ui`
- **Purpose:** Variant fixture with right-side vertical button box.
- **Key symbols/config:** `buttonBox` at right, `orientation=Vertical`, standard OK/Cancel and accepted/rejected connections.
- **Dependencies:** Same core dialog widgets.
- **Integration role:** Confirms orientation/geometry differences flow into generated code.
- **Risks/study notes:** Good paired fixture with bottom variant to catch orientation regressions.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Dialog_with_Buttons_Right.ui.h`
- **Purpose:** Golden `uic` output for vertical button-box dialog.
- **Key symbols/config:** `setOrientation(Qt::Vertical)` and same signal-slot hookups.
- **Dependencies:** QtWidgets dialog/buttonbox APIs.
- **Integration role:** Baseline used for deterministic header generation checks.
- **Risks/study notes:** Any generator refactor that reorders calls can break golden diff.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Dialog_without_Buttons.ui`
- **Purpose:** Minimal dialog fixture without child widgets/connections.
- **Key symbols/config:** Geometry + window title only.
- **Dependencies:** `QDialog` schema support.
- **Integration role:** Exercises minimal-code path in generator.
- **Risks/study notes:** Useful sentinel for accidental default-widget insertion behavior.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Dialog_without_Buttons.ui.h`
- **Purpose:** Golden header for minimal dialog.
- **Key symbols/config:** `setupUi` only sets object name/size/title; no extra members.
- **Dependencies:** Basic QtCore/QtWidgets.
- **Integration role:** Confirms lean output for trivial `.ui`.
- **Risks/study notes:** Over-generation regressions show up clearly here.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Main_Window.ui`
- **Purpose:** Basic `QMainWindow` fixture.
- **Key symbols/config:** `centralwidget`, `menubar` geometry, `statusbar`.
- **Dependencies:** Main-window widget classes.
- **Integration role:** Tests `uic` handling of main-window structure.
- **Risks/study notes:** Menubar geometry literal may vary by platform conventions, but fixture is static.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Main_Window.ui.h`
- **Purpose:** Generated baseline header for `Main_Window.ui`.
- **Key symbols/config:** `setCentralWidget`, `setMenuBar`, `setStatusBar`.
- **Dependencies:** QtWidgets main-window APIs.
- **Integration role:** Validates canonical setup order for main-window components.
- **Risks/study notes:** Setup ordering changes can affect golden diff even if runtime-equivalent.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/REUSE.toml`
- **Purpose:** SPDX/REUSE metadata for licensing compliance in this baseline folder.
- **Key symbols/config:** Annotation overrides for `Widget.ui` copyright/license.
- **Dependencies:** REUSE tooling.
- **Integration role:** Keeps licensing checks green for fixture files.
- **Risks/study notes:** Must stay aligned with embedded license headers/comments.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Widget.ui`
- **Purpose:** Core widget fixture with layout and multiline text.
- **Key symbols/config:** `QVBoxLayout`, `QLabel` multiline string, `QGroupBox`, `QPushButton`, embedded legal metadata.
- **Dependencies:** Qt widget/layout classes; preserved raw file formatting.
- **Integration role:** Tests string escaping/newline handling and basic layout generation.
- **Risks/study notes:** Newline escaping is a high-value regression point for `uic`.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/Widget.ui.h`
- **Purpose:** Golden output for `Widget.ui`.
- **Key symbols/config:** Generated label text split into C++ string literals with `\n`, created layout/widget members.
- **Dependencies:** QtCore translate API + QWidget stack.
- **Integration role:** Reference for translation string and layout construction correctness.
- **Risks/study notes:** Any change in literal wrapping or escaping will break snapshot tests.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/addlinkdialog.ui`
- **Purpose:** Dialog fixture for entering link title/URL.
- **Key symbols/config:** `QFormLayout`, `titleInput`, `urlInput`, separator `Line`, `QDialogButtonBox`.
- **Dependencies:** Form layout, line edits, dialog button box.
- **Integration role:** Tests nested layouts + spacer + line widget + standard accept/reject wiring.
- **Risks/study notes:** Field sizing (`minimumSize`) and spacer behavior are important for generated code parity.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/addlinkdialog.ui.h`
- **Purpose:** Generated baseline for link dialog.
- **Key symbols/config:** `QFormLayout::ItemRole` usage, `QFrame` line mapping from `Line`, accepted/rejected connects.
- **Dependencies:** Qt form/frame/dialog APIs.
- **Integration role:** Verifies Designer abstractions map to expected C++ calls.
- **Risks/study notes:** Role ordering and object names are common brittle points in golden comparisons.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/addtorrentform.ui`
- **Purpose:** Complex torrent-add dialog fixture with metadata fields and actions.
- **Key symbols/config:** Grouped grid, readonly `torrentContents`, disabled `okButton`, tabstops, explicit button click connections.
- **Dependencies:** Many QtWidgets (`QTextEdit`, `QGridLayout`, `QPushButton`, etc.).
- **Integration role:** Stress fixture for rich layout, properties, tab order, and explicit signal-slot edges.
- **Risks/study notes:** Large fixture catches regressions in property emission and tab order serialization.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/addtorrentform.ui.h`
- **Purpose:** Golden header for complex torrent dialog.
- **Key symbols/config:** Extensive member creation; `#ifndef Q_OS_MACOS` guards for spacing/margins; explicit `setTabOrder`; `browseTorrents->setDefault(true)`.
- **Dependencies:** Broad QtWidgets surface and platform macros.
- **Integration role:** Validates platform-conditional code emission and large-form determinism.
- **Risks/study notes:** Platform-guard output changes are high-churn across Qt versions.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/authenticationdialog.ui`
- **Purpose:** HTTP auth prompt dialog fixture.
- **Key symbols/config:** Username/password fields, bold site description label (`%1 at %2`), OK/Cancel button box.
- **Dependencies:** Grid layout, line edits, labels, button box.
- **Integration role:** Tests text formatting/font properties and standard dialog actions.
- **Risks/study notes:** Password field is not set to password echo here (intentional fixture state).

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/authenticationdialog.ui.h`
- **Purpose:** Generated baseline for auth dialog.
- **Key symbols/config:** Inline `QFont font; font.setBold(true);`, accepted/rejected hookups.
- **Dependencies:** Qt font + widget APIs.
- **Integration role:** Confirms font-property code generation and placeholder text translation.
- **Risks/study notes:** Local temp object generation style can vary with `uic` changes.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/backside.ui`
- **Purpose:** Rich widget fixture with controls, tree hierarchy, and bidirectional value sync.
- **Key symbols/config:** Checkable flat group boxes, slider/spinbox initial value 42, `QTreeWidget` nested items, tabstops, two-way `valueChanged(int)` connections.
- **Dependencies:** Tree widget schema + complex layouts.
- **Integration role:** Exercises nested item generation and cross-widget signal wiring.
- **Risks/study notes:** Two-way connections can loop in logic code; here it is a structure-generation test.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/backside.ui.h`
- **Purpose:** Golden header for `backside.ui`.
- **Key symbols/config:** Explicit `QTreeWidgetItem` construction chain, sorting disable/restore during `retranslateUi`, bidirectional connect statements.
- **Dependencies:** Header view/tree item APIs.
- **Integration role:** Validates item-tree materialization and translation-time item text assignment.
- **Risks/study notes:** Item indexing assumptions (`topLevelItem/child`) are brittle if source tree changes.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/batchtranslation.ui`
- **Purpose:** Dialog fixture for batch translation options and phrasebook ordering UI.
- **Key symbols/config:** Checkboxes default `true`, list + move up/down buttons, explanatory label, Run/Cancel.
- **Dependencies:** Group boxes, list view, nested layouts.
- **Integration role:** Tests medium-complex dialog with multiple grouped concerns.
- **Risks/study notes:** Includes copyright/license comment block in XML comment node.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/batchtranslation.ui.h`
- **Purpose:** Generated baseline for batch translation dialog.
- **Key symbols/config:** Multiple `#ifndef Q_OS_MACOS` margin/spacing guards, size policies, no explicit signal connections.
- **Dependencies:** Standard QtWidgets set.
- **Integration role:** Checks property propagation for nested layout defaults across platform branches.
- **Risks/study notes:** Platform guard differences are expected churn points.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/bookmarkdialog.ui`
- **Purpose:** Bookmark creation dialog fixture with custom tree widget.
- **Key symbols/config:** Custom widget `BookmarkWidget` (`extends QTreeWidget`, header `bookmarkwidget.h`), plus-line/tool button, new folder button, button box.
- **Dependencies:** Custom widget resolution plus standard widgets.
- **Integration role:** Tests `uic` custom-widget include generation and tree header text emission.
- **Risks/study notes:** Build/tests depend on custom header availability.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/bookmarkdialog.ui.h`
- **Purpose:** Golden generated header including custom widget include.
- **Key symbols/config:** `#include "bookmarkwidget.h"`, `BookmarkWidget*` member, tree header text set in `retranslateUi`.
- **Dependencies:** QtWidgets + project-local custom widget header.
- **Integration role:** Confirms custom widget instantiation and include-path behavior.
- **Risks/study notes:** Custom class rename/path changes break generated baseline compile.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/bookwindow.ui`
- **Purpose:** Main-window fixture for book table + editable detail form.
- **Key symbols/config:** `QTableView` row selection, details form with title/author/genre/year/rating, year range `-1000..2100`.
- **Dependencies:** MainWindow + form controls.
- **Integration role:** Tests table/form composition and value-bound properties.
- **Risks/study notes:** Rich-text labels (`<b>...`) validate untranslated HTML-like string handling.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/bookwindow.ui.h`
- **Purpose:** Generated baseline for book window.
- **Key symbols/config:** Form layout roles, enabled flags, year min/max, `yearEdit->setPrefix(QString())`.
- **Dependencies:** QtWidgets + core string APIs.
- **Integration role:** Golden for form-property emission and central-widget setup order.
- **Risks/study notes:** `QString()` prefix emission is a subtle compatibility check.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/browserwidget.ui`
- **Purpose:** SQL browser widget fixture with splitter, query box, and context actions.
- **Key symbols/config:** Custom `ConnectionWidget`, table `ActionsContextMenu`, two disabled actions (`insertRowAction`, `deleteRowAction`) with status tips.
- **Dependencies:** Custom widget include + QAction + splitter/table/text edit stack.
- **Integration role:** Tests action object generation from `.ui` action nodes.
- **Risks/study notes:** Action status-tip code may be gated by build config in generated output.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/browserwidget.ui.h`
- **Purpose:** Golden generated header for SQL browser.
- **Key symbols/config:** `QAction` members created before layout; `#if QT_CONFIG(statustip)` guarded status-tip translation; custom include `connectionwidget.h`.
- **Dependencies:** QtGui `QAction`, QtWidgets, custom header.
- **Integration role:** Verifies feature-guarded codegen and custom-widget split layout.
- **Risks/study notes:** `QT_CONFIG(...)` guard changes can affect baseline compatibility.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/bug18156QTreeWidget.ui`
- **Purpose:** Regression fixture for tree-widget header text placement (bug-focused).
- **Key symbols/config:** 3 header columns with only middle text `"4"`, dialog button box.
- **Dependencies:** `QTreeWidget` + dialog controls.
- **Integration role:** Ensures sparse header text columns serialize correctly.
- **Risks/study notes:** Likely tied to historical bug where empty columns were mishandled.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/bug18156QTreeWidget.ui.h`
- **Purpose:** Golden generated header for bug regression fixture.
- **Key symbols/config:** Explicit clears for column 0 and 2, translated text assignment for column 1 in `retranslateUi`.
- **Dependencies:** Tree/header APIs.
- **Integration role:** Confirms correct column index mapping in generated code.
- **Risks/study notes:** Index offset regressions are what this fixture protects against.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/buttongroup.ui`
- **Purpose:** Fixture for radio-button grouping and easing-curve property controls.
- **Key symbols/config:** `<buttongroups><buttongroup name="buttonGroup"/>`, radios with `buttonGroup` attribute, disabled spin boxes with `-1.0` defaults.
- **Dependencies:** `QButtonGroup`, list/graphics view, form/grid layouts.
- **Integration role:** Tests declarative button-group mapping from Designer to C++.
- **Risks/study notes:** Group assignment semantics are critical for mutual exclusivity behavior.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/buttongroup.ui.h`
- **Purpose:** Generated baseline for button-group fixture.
- **Key symbols/config:** Runtime `buttonGroup = new QButtonGroup(Form); addButton(lineRadio/circleRadio);`, various widget property translations.
- **Dependencies:** QtWidgets including `QButtonGroup`.
- **Integration role:** Golden for group creation and form/property setup.
- **Risks/study notes:** If `uic` changes where group creation is emitted, snapshot diff will fire.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/calculator.ui`
- **Purpose:** Classic fixed-size calculator UI fixture with absolute positioning.
- **Key symbols/config:** 27 `QToolButton`s + readonly right-aligned display; fixed min/max size 314x301.
- **Dependencies:** QWidget + tool buttons + line edit.
- **Integration role:** Stress test for non-layout geometry-heavy generation.
- **Risks/study notes:** Absolute geometry-heavy fixtures catch coordinate/ordering regressions.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/calculator.ui.h`
- **Purpose:** Golden generated header for calculator.
- **Key symbols/config:** Sequential `setGeometry` calls for each button; fixed size policy and display properties.
- **Dependencies:** QtWidgets basics.
- **Integration role:** Baseline for large absolute-position widget trees.
- **Risks/study notes:** Reordering generated declarations can create noisy diffs.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/calculatorform.ui`
- **Purpose:** Small calculator-builder form fixture using nested layouts/spacers.
- **Key symbols/config:** Two `QSpinBox` inputs, output label with very broad alignment flag set, plus/equal labels.
- **Dependencies:** Grid/hbox/vbox layout stack, frame-styled QLabel.
- **Integration role:** Tests translation of complex alignment bitmask and nested layout margins.
- **Risks/study notes:** Over-specified alignment flags are useful for enum-bitset generation checks.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/calculatorform.ui.h`
- **Purpose:** Generated baseline for calculator form.
- **Key symbols/config:** `outputWidget` gets `QFrame::Box/Sunken`; large OR’d `Qt::AlignmentFlag` expression retained.
- **Dependencies:** QtWidgets layout/label/spinbox APIs.
- **Integration role:** Confirms layout nesting and property bitmask emission in C++.
- **Risks/study notes:** Bitmask emission style changes are snapshot-sensitive.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/certificateinfo.ui`
- **Purpose:** Dialog fixture to display certificate path/details.
- **Key symbols/config:** Two group boxes with list widgets, `QDialogButtonBox::Close`, connection from `clicked(QAbstractButton*)` to `accept()`.
- **Dependencies:** Dialog/buttonbox/list widgets.
- **Integration role:** Tests non-standard buttonbox signal signature connection.
- **Risks/study notes:** `clicked(QAbstractButton*)` mapping can differ from accepted/rejected conventions.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/certificateinfo.ui.h`
- **Purpose:** Generated baseline for certificate info dialog.
- **Key symbols/config:** Connect uses `&QDialogButtonBox::clicked` to `qOverload<>(&QDialog::accept)`.
- **Dependencies:** `QAbstractButton` include required by signal type.
- **Integration role:** Golden for typed-signal connection generation.
- **Risks/study notes:** Signal/slot compatibility relies on Qt’s connection rules; this is a good regression anchor.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/chatdialog.ui`
- **Purpose:** Simple chat dialog fixture.
- **Key symbols/config:** Readonly/no-focus `QTextEdit`, side `QListWidget` participant list, message input row.
- **Dependencies:** Basic chat-oriented widgets/layouts.
- **Integration role:** Tests dual-pane layout and input row generation.
- **Risks/study notes:** Focus-policy property mapping is explicitly exercised.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/chatdialog.ui.h`
- **Purpose:** Generated baseline for chat dialog.
- **Key symbols/config:** `#ifndef Q_OS_MACOS` layout spacing/margins, read-only text edit setup, no explicit custom connections.
- **Dependencies:** QtWidgets core set.
- **Integration role:** Golden for straightforward dialog layout generation.
- **Risks/study notes:** Platform-guarded margin code again makes cross-version diffs likely.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/chatmainwindow.ui`
- **Purpose:** Main-window chat app fixture with menu/actions and key connections.
- **Key symbols/config:** `chatHistory`, `messageLineEdit`, `sendButton`; actions (`Quit`, `About Qt`, `Change nickname`); `returnPressed -> animateClick`; `actionQuit -> close`.
- **Dependencies:** MainWindow/menu/action framework.
- **Integration role:** Tests action/menu serialization, buddies, shortcuts, and explicit connections.
- **Risks/study notes:** Menu naming (`menuQuit` titled “Help”) intentionally checks fidelity to source names vs displayed text.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/chatmainwindow.ui.h`
- **Purpose:** Generated baseline for chat main window.
- **Key symbols/config:** `QAction` creation + menu wiring; `#if QT_CONFIG(shortcut/tooltip/whatsthis)` guards; buddy assignment for label.
- **Dependencies:** QtGui QAction + QtWidgets main-window stack.
- **Integration role:** High-value fixture for feature-guarded translation/property generation.
- **Risks/study notes:** Build-config-dependent blocks can drift with Qt feature toggles.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/chatsetnickname.ui`
- **Purpose:** Small nickname-entry dialog fixture.
- **Key symbols/config:** Label + line edit, OK/Cancel buttons, explicit clicked->accept/reject connections, min-size policy.
- **Dependencies:** Dialog/input/button widgets.
- **Integration role:** Tests simple modal dialog generation and button wiring.
- **Risks/study notes:** Spacer-heavy button row validates layout spacing persistence.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/chatsetnickname.ui.h`
- **Purpose:** Generated baseline for nickname dialog.
- **Key symbols/config:** Reuses `sizePolicy` object for label, explicit button connect calls.
- **Dependencies:** QtWidgets basics.
- **Integration role:** Golden for minimal-dialog setup with platform-guarded margins.
- **Risks/study notes:** Reused local size policy variable style is a potential generator-style diff point.

### `sources/desktop/qtbase/tests/auto/tools/uic/baseline/config.ui`
- **Purpose:** Large configuration dialog fixture (size/depth/skin/touch/LCD/gamma controls) with custom widget.
- **Key symbols/config:** Many radio groups, `size_custom` with spin boxes, `GammaView` custom widget (`gammaview.h`), slider palettes for RGB channels, explicit connections from `size_width/size_height valueChanged(int)` to `size_custom.click()`, layout defaults, SPDX comment block, and text containing a non-ASCII emoji (`🚀`).
- **Dependencies:** Extensive QtWidgets surface + custom widget integration + palette serialization.
- **Integration role:** Stress fixture for deep property trees, custom widgets, enum/bitset/palette generation, and connection emission.
- **Risks/study notes:** Highest snapshot fragility in this group (large XML, palette verbosity, unicode text, custom-widget dependency).

