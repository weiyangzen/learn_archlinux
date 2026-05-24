# Research: sources/desktop/qtbase/tests/auto/tools/uic/baseline/previewconfigurationwidget.ui.h

Source group: `group-016657-351f5ad3c7e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/history.ui`
- **Purpose:** Defines a `HistoryDialog` UI for search + tree display + remove actions.
- **Key symbols/config:** Custom widgets `SearchLineEdit` and `EditTreeView`; `QDialogButtonBox` with `Ok`; explicit `accepted() -> accept()` connection.
- **Dependencies/integration:** Depends on custom widget headers (`searchlineedit.h`, `edittreeview.h`) resolved by `uic` at compile time.
- **Risks/study notes:** Tests custom-widget XML parsing and connection generation; layout relies on spacers for right alignment.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/history.ui.h`
- **Purpose:** Baseline generated C++ for `history.ui` used by `uic` tests.
- **Key symbols/config:** `Ui_HistoryDialog::setupUi/retranslateUi`; typed signal-slot connect using `qOverload`.
- **Dependencies/integration:** Includes QtWidgets + custom widget headers; calls `QMetaObject::connectSlotsByName`.
- **Risks/study notes:** Regeneration-sensitive golden file; validates modern connect syntax emission.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/icontheme.ui`
- **Purpose:** Exercises icon theme/file fallback declarations in `.ui`.
- **Key symbols/config:** Five buttons covering file icon, theme string icon, theme enum-like string, and file fallback combinations.
- **Dependencies/integration:** Uses `iconset theme=...` plus file paths (`image1.png`, `image7.png`).
- **Risks/study notes:** Good coverage for `uic` handling of `QIcon::fromTheme` and fallback behavior encoding.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/icontheme.ui.h`
- **Purpose:** Generated code validating icon-theme translation from XML to C++.
- **Key symbols/config:** Emits `QIcon::fromTheme(...)`, `QIcon::ThemeIcon::EditCopy`, and `QIcon::hasThemeIcon(...)` fallback branches.
- **Dependencies/integration:** Requires `QtGui/QIcon`; runtime depends on platform icon theme availability.
- **Risks/study notes:** Behavior varies by host theme; baseline checks code shape, not visual icon outcome.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/idbased.ui`
- **Purpose:** Tests id-based translation mode (`idbasedtr="true"`).
- **Key symbols/config:** `<string id="...">` on title, tooltip, status tip, whatsthis, button text.
- **Dependencies/integration:** Intended to map to `qtTrId()` in generated code.
- **Risks/study notes:** Translation catalog IDs must exist at runtime; otherwise untranslated IDs appear.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/idbased.ui.h`
- **Purpose:** Generated baseline proving `qtTrId` emission.
- **Key symbols/config:** Uses `qtTrId("windowTitleId")` etc.; feature-guarded tooltip/statustip/whatsthis blocks.
- **Dependencies/integration:** Depends on Qt build config flags (`QT_CONFIG(...)`).
- **Risks/study notes:** Useful for verifying conditional compile output and ID-based localization path.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/identifierpage.ui`
- **Purpose:** Wizard-like page for identifier generation options.
- **Key symbols/config:** Disabled radio/line edit defaults; `globalButton.toggled(bool) -> prefixLineEdit.setEnabled(bool)`.
- **Dependencies/integration:** Pure QtWidgets form with simple state linkage.
- **Risks/study notes:** Initial disabled state likely toggled externally by parent logic not shown here.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/identifierpage.ui.h`
- **Purpose:** Generated C++ baseline for identifier settings page.
- **Key symbols/config:** Correct disabled defaults, checked global radio, and direct connect call.
- **Dependencies/integration:** Standard `QGridLayout` + `QRadioButton/QLineEdit`.
- **Risks/study notes:** Baseline checks connect emission for widget-to-widget slot invocation.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/imagedialog.ui`
- **Purpose:** Dialog for creating an image (name, width, height, color depth).
- **Key symbols/config:** Spinboxes with min/max/value; tab order; returnPressed on name triggers `okButton.animateClick()`.
- **Dependencies/integration:** Standard `QDialog` controls with explicit margins/spacings.
- **Risks/study notes:** Good test for tabstops and signal-to-signal-like user flow.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/imagedialog.ui.h`
- **Purpose:** Generated implementation baseline with platform-guarded margin/spacing code.
- **Key symbols/config:** `#ifndef Q_OS_MACOS` spacing/margins, `QWidget::setTabOrder`, `qOverload` for `animateClick`.
- **Dependencies/integration:** Uses QtWidgets core classes and compile-time OS guards.
- **Risks/study notes:** Platform-conditional output is a key regression surface in `uic`.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/inputpage.ui`
- **Purpose:** Simple input page for selecting a file path.
- **Key symbols/config:** Label + `QLineEdit` + `QToolButton("...")`; zero-spacing inner horizontal layout.
- **Dependencies/integration:** Typical wizard/page fragment.
- **Risks/study notes:** Minimal but useful for spacer and nested layout generation checks.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/inputpage.ui.h`
- **Purpose:** Generated baseline for `inputpage.ui`.
- **Key symbols/config:** Explicit `QSizePolicy` setup and button text translation.
- **Dependencies/integration:** Standard QtWidgets includes; no explicit signal connections.
- **Risks/study notes:** Mostly structure/styling emission verification.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/installdialog.ui`
- **Purpose:** Installation dialog with doc list, destination path, status/progress controls.
- **Key symbols/config:** List + install/cancel/close buttons; `closeButton.clicked() -> accept()`.
- **Dependencies/integration:** Uses `QListWidget`, `QProgressBar`, horizontal `Line`.
- **Risks/study notes:** External logic must manage button enabled states and progress updates.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/installdialog.ui.h`
- **Purpose:** Generated C++ baseline for install dialog.
- **Key symbols/config:** Emits frame line settings and progress bar default setup.
- **Dependencies/integration:** QtWidgets-only; direct connect for close action.
- **Risks/study notes:** Layout spans and row/column indexing are the main golden-check targets.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/languagesdialog.ui`
- **Purpose:** Dialog to manage auxiliary language files and order.
- **Key symbols/config:** `QTreeWidget` with Locale/File columns, toolbuttons with resource icons, rich-text tooltips, qrc include.
- **Dependencies/integration:** Depends on `linguist.qrc` image resources.
- **Risks/study notes:** Rich-text escaping and resource path handling are core parser/generator test points.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/languagesdialog.ui.h`
- **Purpose:** Generated baseline for language dialog resource/icon/tooltip handling.
- **Key symbols/config:** `QIcon::addFile(":/images/...")`, header text assignment, `QT_CONFIG(tooltip)` guards.
- **Dependencies/integration:** Requires compiled Qt resource system.
- **Risks/study notes:** Long multiline translated tooltip literals are fragile and high-value for regression detection.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/listwidgeteditor.ui`
- **Purpose:** Internal designer dialog for editing list-widget items and icons.
- **Key symbols/config:** Custom widget `qdesigner_internal::IconSelector`; button box with OK/Cancel connections; tabstops.
- **Dependencies/integration:** Uses private header `iconselector_p.h`.
- **Risks/study notes:** Namespaced class names and custom-widget container semantics are key test coverage.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/listwidgeteditor.ui.h`
- **Purpose:** Generated namespaced C++ baseline for `ListWidgetEditor`.
- **Key symbols/config:** Mangled object var name `qdesigner_internal__ListWidgetEditor`; `buttonBox` accept/reject connects.
- **Dependencies/integration:** Includes private designer header; nested `qdesigner_internal::Ui` namespace.
- **Risks/study notes:** Verifies namespace-safe symbol generation and private widget include emission.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/mainwindow.ui`
- **Purpose:** Large sample main window (`MakeQPF`) combining font selection, glyph coverage, preview, and output.
- **Key symbols/config:** Multiple group boxes, menu/actions, many toggled->setEnabled wiring chains between radio buttons and dependent controls.
- **Dependencies/integration:** Standard `QMainWindow` structure with menu/status/actions.
- **Risks/study notes:** High-complexity baseline; strong coverage for action wiring, nested layouts, and enabling logic.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/mainwindow.ui.h`
- **Purpose:** Generated C++ golden output for complex main window.
- **Key symbols/config:** Extensive widget member list; typed connects for actions and toggles; platform-guarded margins/spacings.
- **Dependencies/integration:** QtWidgets + `QAction`; relies on `retranslateUi` for all text.
- **Risks/study notes:** Large file is sensitive to generator ordering and naming changes.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/mydialog.ui`
- **Purpose:** Tiny dialog for label + quit button; includes legacy `pixmapfunction` tag.
- **Key symbols/config:** Button shortcut `Alt+Q`; window title/text strings.
- **Dependencies/integration:** No explicit connections.
- **Risks/study notes:** `pixmapfunction` present but unused in widgets here; still tests parser support.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/mydialog.ui.h`
- **Purpose:** Generated baseline for simple dialog + shortcut handling.
- **Key symbols/config:** Shortcut wrapped by `#if QT_CONFIG(shortcut)`.
- **Dependencies/integration:** Standard QtWidgets classes.
- **Risks/study notes:** Useful sanity check for minimal form generation path.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/myform.ui`
- **Purpose:** Export options form with radio/checkbox matrix.
- **Key symbols/config:** Pre-checked defaults (`LaTeX`, pictures, index), mnemonic-rich labels.
- **Dependencies/integration:** Pure widget/layout test form.
- **Risks/study notes:** Good accelerator (`&`) and default state coverage.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/myform.ui.h`
- **Purpose:** Generated baseline for medium-complexity grid of options.
- **Key symbols/config:** Explicit checked defaults mirrored in setup.
- **Dependencies/integration:** Standard includes only.
- **Risks/study notes:** Validates text/mnemonic preservation and order of widget creation.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/newactiondialog.ui`
- **Purpose:** Internal dialog to create a new action (text/object name/icon).
- **Key symbols/config:** Form layout with label buddies; custom `IconSelector`; button box accept/reject.
- **Dependencies/integration:** Depends on private `iconselector_p.h`.
- **Risks/study notes:** Covers buddy `<cstring>` parsing and namespaced custom widget use.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/newactiondialog.ui.h`
- **Purpose:** Generated namespaced C++ for new-action dialog.
- **Key symbols/config:** `QFormLayout::ItemRole` usage, buddy assignment under `QT_CONFIG(shortcut)`.
- **Dependencies/integration:** Includes private header; namespaced UI class.
- **Risks/study notes:** Regression-sensitive for form-layout code emission and buddy wiring.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/newdynamicpropertydialog.ui`
- **Purpose:** Dialog to create dynamic property with name + type.
- **Key symbols/config:** `m_lineEdit`, `m_comboBox`, `m_buttonBox` naming style; standard OK/Cancel.
- **Dependencies/integration:** Qt Designer internal namespace form.
- **Risks/study notes:** No explicit XML connections; likely connected externally.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/newdynamicpropertydialog.ui.h`
- **Purpose:** Generated C++ baseline for dynamic property dialog.
- **Key symbols/config:** Preserves `m_` member names from UI object names; standard button box setup.
- **Dependencies/integration:** QtWidgets form/layout includes.
- **Risks/study notes:** Tests generator handling of already-prefixed field names.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/newform.ui`
- **Purpose:** “New Form” chooser dialog with template tree and preview label.
- **Key symbols/config:** Tree icon size 128x128, undecorated root, startup checkbox, empty `QDialogButtonBox`.
- **Dependencies/integration:** Probably populated/configured in code-behind.
- **Risks/study notes:** Empty button-box config means runtime code must assign roles/buttons.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/newform.ui.h`
- **Purpose:** Generated baseline for template-picker dialog.
- **Key symbols/config:** Header item text initialized to `"0"`; no hardcoded button roles.
- **Dependencies/integration:** Standard classes with macOS spacing guards.
- **Risks/study notes:** Confirms `uic` leaves unspecified button box untouched.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/orderdialog.ui`
- **Purpose:** Internal dialog for page ordering/reordering.
- **Key symbols/config:** `QListWidget` internal drag-move + contiguous selection; up/down toolbuttons; button box with Reset.
- **Dependencies/integration:** Namespaced designer internal dialog.
- **Risks/study notes:** Reset button presence implies additional logic elsewhere; only UI wiring for accept/reject included.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/orderdialog.ui.h`
- **Purpose:** Generated namespaced C++ for page-order editor.
- **Key symbols/config:** Emits drag/drop mode, movement, and tooltip text.
- **Dependencies/integration:** QtWidgets item-view enums are central.
- **Risks/study notes:** Tests enum scoping and list-widget behavior property generation.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/outputpage.ui`
- **Purpose:** Output configuration page (project and collection file names).
- **Key symbols/config:** Two labels + two line edits with expanding policies.
- **Dependencies/integration:** Likely part of multi-page assistant/wizard.
- **Risks/study notes:** Minimal but useful for size-policy translation checks.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/outputpage.ui.h`
- **Purpose:** Generated baseline for output page.
- **Key symbols/config:** Explicit `QSizePolicy` objects for labels/edits.
- **Dependencies/integration:** No signal wiring.
- **Risks/study notes:** Primarily structural baseline.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/pagefold.ui`
- **Purpose:** Rich main-window sample for broad property/enumeration coverage.
- **Key symbols/config:** Buddies, tooltips/statustips/whatsthis, list item alignment (legacy and fully qualified enum), menu/actions, button box.
- **Dependencies/integration:** Standard Qt widgets with many property types.
- **Risks/study notes:** High-value compatibility form, especially mixed enum spellings and various text properties.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/pagefold.ui.h`
- **Purpose:** Generated C++ baseline for `pagefold.ui`.
- **Key symbols/config:** List item creation/alignment, `setCurrentIndex(-1/6)`, guarded tooltip/status/whatsthis blocks, buddy assignment.
- **Dependencies/integration:** Uses both old (`Qt::AlignCenter`) and scoped (`Qt::AlignmentFlag::AlignCenter`) forms.
- **Risks/study notes:** Strong regression sentinel for enum normalization and translation code ordering.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/paletteeditor.ui`
- **Purpose:** Internal palette editor with advanced controls and preview state toggles.
- **Key symbols/config:** Custom widgets `QtColorButton`, `qdesigner_internal::PreviewFrame`; compute/details radios; active/inactive/disabled preview radios.
- **Dependencies/integration:** Depends on `qtcolorbutton.h` and `previewframe.h`.
- **Risks/study notes:** Custom widget integration + complex group sizing policies make this a robust generator test.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/paletteeditor.ui.h`
- **Purpose:** Generated namespaced baseline for palette editor dialog.
- **Key symbols/config:** Includes custom headers; accepts/rejects via button box; detailed size-policy emission.
- **Dependencies/integration:** Private designer namespace and custom controls.
- **Risks/study notes:** Validates custom class instantiation and grouped layout code under OS-conditional margins.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/passworddialog.ui`
- **Purpose:** Authentication prompt with intro icon/text and credentials.
- **Key symbols/config:** `passwordLineEdit` uses password echo; button box OK/Cancel wired to accept/reject.
- **Dependencies/integration:** Dialog-level auth UI likely consumed by network/protected resources.
- **Risks/study notes:** Placeholder dummy texts indicate logic should set real intro/icon at runtime.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/passworddialog.ui.h`
- **Purpose:** Generated baseline for password dialog.
- **Key symbols/config:** Strongly typed connect calls and password echo-mode setup.
- **Dependencies/integration:** Standard QtWidgets includes.
- **Risks/study notes:** Functional behavior depends on external code reading fields and validating credentials.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/pathpage.ui`
- **Purpose:** Page for filter input and documentation source-path list management.
- **Key symbols/config:** `filterLineEdit`, `pathListWidget`, add/remove buttons, spacer-driven right column.
- **Dependencies/integration:** Likely part of assistant workflow for doc generation.
- **Risks/study notes:** No built-in add/remove logic; purely view scaffolding.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/pathpage.ui.h`
- **Purpose:** Generated C++ for path page.
- **Key symbols/config:** Explicit max-size policies on labels/buttons and list layout placement.
- **Dependencies/integration:** Standard widgets only.
- **Risks/study notes:** Good baseline for row/column spans and policy mapping.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/phrasebookbox.ui`
- **Purpose:** Phrase-book editor UI with source/translation/definition and phrase list.
- **Key symbols/config:** Rich `whatsThis` docs, label buddies, sorted tree view, action buttons (new/remove/save/close), global layout defaults.
- **Dependencies/integration:** Designed for Linguist-style editing workflows.
- **Risks/study notes:** Tests legacy `<layoutdefault>` handling and accessibility/help text propagation.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/phrasebookbox.ui.h`
- **Purpose:** Generated baseline for phrase-book editor.
- **Key symbols/config:** Applies global spacing/margins, tab order chain, guarded `whatsThis` setters.
- **Dependencies/integration:** QtWidgets with `QTreeView`.
- **Risks/study notes:** Translation and help-text heavy; useful for string escaping/regression coverage.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/pixmapfunction.ui`
- **Purpose:** Tests custom global pixmap loader hook usage (`<pixmapfunction>`).
- **Key symbols/config:** Label pixmap plus multi-state button icon pixmaps.
- **Dependencies/integration:** Requires callable `pixmapFunction(const char*)` in compile scope.
- **Risks/study notes:** Breaks if function symbol is missing; important backward-compatibility case.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/pixmapfunction.ui.h`
- **Purpose:** Generated code showing pixmap hook invocation in C++.
- **Key symbols/config:** `QPixmap(pixmapFunction("..."))` and `QIcon::addPixmap(...)` for all states.
- **Dependencies/integration:** No header declaring `pixmapFunction`; expected from surrounding code/tests.
- **Risks/study notes:** Deliberately tests unresolved-external expectations from `uic` output contract.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/plugindialog.ui`
- **Purpose:** Plugin info dialog with summary text, tree details, message, close button.
- **Key symbols/config:** `QDialogButtonBox::Close` with `rejected() -> reject()`.
- **Dependencies/integration:** Tree header initialized with placeholder “1”.
- **Risks/study notes:** Includes empty `QHBoxLayout` placeholder row likely for runtime insertion.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/plugindialog.ui.h`
- **Purpose:** Generated baseline for plugin information dialog.
- **Key symbols/config:** Close button wiring via rejected signal, word-wrap labels.
- **Dependencies/integration:** Standard QtWidgets plus tree header translation.
- **Risks/study notes:** Placeholder texts require runtime replacement to avoid dummy UI.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/preferencesdialog.ui`
- **Purpose:** Preferences dialog combining UI mode, font/preview/grid settings, template paths.
- **Key symbols/config:** Custom widgets `FontPanel`, `qdesigner_internal::PreviewConfigurationWidget`, `qdesigner_internal::GridPanel`; modal true; dialog button box.
- **Dependencies/integration:** Mixes public and private designer components.
- **Risks/study notes:** Heavy dependency on custom widget registration and private headers.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/preferencesdialog.ui.h`
- **Purpose:** Generated baseline for preferences dialog with custom panels.
- **Key symbols/config:** Includes `<gridpanel_p.h>`, `<previewconfigurationwidget_p.h>`, `"fontpanel.h"`; accept/reject connections.
- **Dependencies/integration:** Requires designer-private headers available in include path.
- **Risks/study notes:** Build fragility outside Qt-internal tree due to private-header dependence.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/previewconfigurationwidget.ui`
- **Purpose:** Group box for print/preview style and device-skin settings.
- **Key symbols/config:** Checkable group box; style combo; custom `TextPropertyEditor`; change/clear/remove toolbuttons.
- **Dependencies/integration:** Custom widget from `textpropertyeditor_p.h`.
- **Risks/study notes:** UI only; behavior of toolbuttons and enabled state depends on controller logic.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/previewconfigurationwidget.ui.h`
- **Purpose:** Generated baseline for preview configuration sub-widget.
- **Key symbols/config:** `QFormLayout` + nested hbox fields; minimum width for text editor.
- **Dependencies/integration:** Includes private `textpropertyeditor_p.h`.
- **Risks/study notes:** Confirms custom line-edit-derived widget instantiation in form layouts.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/previewdialogbase.ui`
- **Purpose:** Print preview dialog scaffold with paper options, page list, preview area, progress, action buttons.
- **Key symbols/config:** Label buddies for combos, `QTreeWidget` page list, disabled progress bar, button box accept/reject.
- **Dependencies/integration:** Likely used by preview subsystem that injects page render widgets into `QScrollArea`.
- **Risks/study notes:** Baseline covers mixed layouts and status + action row composition.

### FILE: `sources/desktop/qtbase/tests/auto/tools/uic/baseline/previewdialogbase.ui.h`
- **Purpose:** Generated C++ baseline for print preview dialog.
- **Key symbols/config:** Size policies for combos/scroll/progress, `QT_CONFIG(shortcut)` buddy wiring, column header text setup.
- **Dependencies/integration:** Standard QtWidgets with macOS margin guards.
- **Risks/study notes:** Good regression target for complex-but-generic dialog generation patterns.

