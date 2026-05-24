# Research: sources/desktop/plasma-workspace/kcms/componentchooser/ui/ComponentComboBox.qml

Source group: `group-012552-66c632b90a01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/componentchooser/ui/ComponentComboBox.qml`
- **Purpose:** Reusable combo box for one “default app” category (browser, editor, etc.), binding UI selection to a backend `component` chooser object.
- **Important symbols/config:**
  - `property var component` (expects fields like `applications`, `index`, `select()`).
  - `model: component.applications`, `textRole: "name"`, `currentIndex: component.index`.
  - `onActivated: component.select(currentIndex)` pushes user selection back to backend.
  - `Kirigami.StyleHints.iconName` derives current icon via `KItemModels` role lookup.
  - Custom delegate shows `model.name` + `model.icon`.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, `org.kde.kirigami`, `org.kde.kitemmodels`.
- **Integration role:** Used repeatedly by `main.qml` for each app category; acts as the core selector widget.
- **Risks:** Assumes `component` and model roles (`name`, `icon`) always exist; weak typing via `var` can hide runtime binding issues.
- **Study notes:** Good example of bridging model-role data to control-level style hints (icon in field + per-row delegate icon).

### `sources/desktop/plasma-workspace/kcms/componentchooser/ui/ComponentOverlay.qml`
- **Purpose:** Modal “Details” dialog explaining MIME-association mismatches and offering corrective actions.
- **Important symbols/config:**
  - `property QtObject componentChooser` is context input.
  - Derived properties: `unsupportedMimeTypes`, `mimeTypesNotAssociated` (null-safe bindings).
  - HTML safety helpers: `sanitize()`, `formatListItem()`, `formatHtmlUnorderedStringList()`.
  - Actions:
    - `saveMimeTypesNotAssociated()` via “Open All in …”.
    - `saveAssociationUnsuportedMimeTypes()` via “Force All …”.
    - Manual fallback: `KCMLauncher.openSystemSettings("kcm_filetypes")`.
  - `onClosed` clears `componentChooser` to avoid stale references.
- **Dependencies:** `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, `Kirigami`, `KCM`; custom modal overlay `KcmPopupModal`.
- **Integration role:** Opened from `main.qml` inline warning action (“View Details”); operational hub for resolving MIME edge cases.
- **Risks:** Method names must exactly match backend API (notably `Unsuported` spelling); HTML-formatted label text relies on sanitize correctness.
- **Study notes:** Defensive rendering pattern: nullable input + visibility guards prevent broken UI when chooser data is absent.

### `sources/desktop/plasma-workspace/kcms/componentchooser/ui/KcmPopupModal.qml`
- **Purpose:** Custom modal backdrop for dialogs in this KCM, adapted from Kirigami to avoid covering footer-margin area.
- **Important symbols/config:**
  - `property int bottomMargin: 8` compensates KCM footer space.
  - Semi-transparent black `Rectangle` with `anchors.bottomMargin` adjusted by separator implicit height.
  - `Behavior on opacity` with `OpacityAnimator` and `Kirigami.Units.longDuration`.
- **Dependencies:** `QtQuick`, `Kirigami`.
- **Integration role:** Injected as `QQC2.Overlay.modal` in `ComponentOverlay.qml`.
- **Risks:** Hardcoded margin (`8`) may drift with theme/layout changes; visual assumptions tied to current KCM footer behavior.
- **Study notes:** Small but important UX patch point when default framework overlay behavior conflicts with host container geometry.

### `sources/desktop/plasma-workspace/kcms/componentchooser/ui/main.qml`
- **Purpose:** Main KCM page assembling all default-application categories, selectors, warning messages, and details overlay.
- **Important symbols/config:**
  - Root: `KCM.SimpleKCM` with custom paddings.
  - `ComponentOverlay` instance attached to `root.QQC2.Overlay.overlay`.
  - Inline component `MimeMessage` (warning + “View Details” action).
  - `Kirigami.FormLayout` with category sections (`Internet`, `Multimedia`, `Documents`, `Utilities`).
  - Repeated `ComponentComboBox` bindings to backend groups (`kcm.browsers`, `kcm.emailClients`, etc.).
  - `KCM.SettingHighlighter` per selector using `!<group>.isDefaults`.
  - `longestComboBox` computes unified preferred width across all combos.
- **Dependencies:** `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, `Kirigami`, `KCM`, plus local QML components.
- **Integration role:** Orchestrator UI tying backend chooser models to reusable selector/warning/detail components.
- **Risks:** Manual list in `longestComboBox` is maintenance-sensitive when categories are added/removed; `unsupportedMimeText()` appears unused in this file.
- **Study notes:** Clear composition pattern: reusable selector + reusable warning component paired per category, which keeps behavior consistent across many app types.

