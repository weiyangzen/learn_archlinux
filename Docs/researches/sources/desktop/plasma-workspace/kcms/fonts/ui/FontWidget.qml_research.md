# Research: sources/desktop/plasma-workspace/kcms/fonts/ui/FontWidget.qml

Source group: `group-012566-19fd0bf7bc41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/fonts/ui/FontWidget.qml`

**Purpose**  
Reusable form-row widget for one font category in the Fonts KCM: shows current font family/point size in a read-only text field and provides an edit button that delegates selection to backend logic.

**Important symbols/configuration**  
- `FocusScope root`: encapsulates focus handling and tab navigation (`activeFocusOnTab: true`).
- Public API properties:
  - `label` (form label via `Kirigami.FormData.label`)
  - `tooltipText` (alias to tooltip text)
  - `category` (string key passed to backend, e.g., `font`, `fixed`)
  - `font` (QML `font` object rendered and edited)
- `TextField`:
  - `readOnly: true`
  - display text formatted with i18n: `"%1 %2pt"` from `root.font.family` and `root.font.pointSize`
  - visual preview uses `font: root.font`
- Edit `Button`:
  - icon-only (`document-edit`)
  - click handler: `kcm.adjustFont(root.font, root.category)`
  - tooltip hosted as `QtControls.ToolTip { id: tooltip }`

**Dependencies**  
- QtQuick, QtQuick.Layouts, QtQuick.Controls.
- Kirigami for form metadata/theming/mnemonics behavior.
- External context property `kcm` (not defined here) must expose `adjustFont(font, category)`.

**Integration role**  
This is the per-setting primitive consumed repeatedly by `main.qml`. It standardizes layout and edit behavior so each font category entry is consistent and backend-driven.

**Risks**  
- Strong reliance on `category` string correctness; typos silently route edits to wrong/unhandled settings.
- Assumes `kcm.adjustFont` exists and accepts current argument shapes.
- `focus: true` on the button may have unintended initial focus behavior in some container contexts.

**Study notes**  
- Useful seam for adding per-font validation or richer preview (style/weight/script) without touching every callsite.
- If migrating to stronger typing, `category` should move from free-form string to enum/model-driven identifier.

---

## `sources/desktop/plasma-workspace/kcms/fonts/ui/main.qml`

**Purpose**  
Top-level UI for Plasma Fonts KCM (`KCM.SimpleKCM`). It wires font selection, anti-aliasing/subpixel/hinting options, DPI forcing, policy/immutability gating, and user guidance messages.

**Important symbols/configuration**  
- Derived state flags on `root`:
  - `usingHugeFont` (`>14pt` across most categories)
  - `usingInadvisablySmallFont` (`<7pt`, excluding “Small” category by design)
  - `usingDisplayFont` (family name includes `"Display"` or translated equivalent)
- Action:
  - `kscreenAction`: opens `kcm_kscreen` if authorized (`KAuthorized.authorizeControlModule`).
- Header warning/info messages (`Kirigami.InlineMessage`) driven by backend signals:
  - `onAliasingChangeApplied`, `onFontsHaveChanged`, `onFontTooSmall`
  - Warnings for huge fonts, display fonts, too-small fonts, DPI usage guidance.
- Main form:
  - `adjustAllFontsButton` calls `kcm.adjustAllFonts()`, enabled only if at least one font key is mutable.
  - Six `FontWidget` instances bound to `kcm.fontsSettings` keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`).
  - `KCM.SettingStateBinding` used per setting for state/immutability integration.
- Anti-aliasing section:
  - Toggle AA, optional exclusion range (`exclude`, `excludeFrom`, `excludeTo`), with spin boxes and change-sync `Connections`.
- Rendering quality controls:
  - Sub-pixel and hinting `ComboBox`es bound to backend indices/models.
  - Delegates render label + preview image via `image://preview/<subpixel>_<hinting>_<dpr>`.
  - `FontsKCM.DevicePixelRatioHelper` compensates preview sizing for DPR.
- DPI forcing:
  - Visible only on X11 (`Qt.platform.pluginName === "xcb"`), hidden on Wayland.
  - `dpiCheckBox` toggles `fontsAASettings.dpi` between `0` and chosen value.

**Dependencies**  
- QtQuick/Layouts/Controls; Kirigami; KCM utils; KAuthorized from `org.kde.config`.
- `org.kde.plasma.kcm.fonts` for `DevicePixelRatioHelper`.
- Heavy dependency on backend `kcm` object and sub-objects:
  - `fontsSettings`, `fontsAASettings`
  - properties/models: `subPixelCurrentIndex`, `hintingCurrentIndex`, options models, `imageProviderReady`
  - signals for message visibility changes.

**Integration role**  
Acts as the orchestration layer between KDE config backends and user-facing controls. It enforces policy constraints (immutability, platform restrictions), presents previews, and surfaces UX guidance to reduce harmful settings choices.

**Risks**  
- Thresholds and font-family heuristics are brittle (`Display` substring, point-size cutoffs) and may misclassify in some locales/fonts.
- Stringly-typed setting names in multiple `SettingStateBinding`s increase maintenance risk.
- Preview image pipeline depends on provider readiness and valid index synchronization; stale indices or delayed readiness can degrade UX.
- DPI behavior is intentionally divergent by platform; regressions can appear if platform detection changes.

**Study notes**  
- This file is a strong map of backend contract surface; useful for auditing required `kcm` API/signal compatibility.
- `SettingStateBinding` usage indicates a standardized KCM dirty/immutable state framework worth tracing for save/apply lifecycle behavior.
- Messaging logic (`onFontsHaveChanged`) is central to UX safety nudges and should be retained in refactors.

