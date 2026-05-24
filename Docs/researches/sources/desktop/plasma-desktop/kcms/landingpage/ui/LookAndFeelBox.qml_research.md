# Research: sources/desktop/plasma-desktop/kcms/landingpage/ui/LookAndFeelBox.qml

Source group: `group-011890-8597efb2d6bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/landingpage/ui/LookAndFeelBox.qml`

- **Purpose**
  - Reusable theme-choice tile for the landing-page KCM: shows a preview, supports radio-style selection via `ButtonGroup`, and optionally exposes a popup to switch the underlying global theme package.

- **Important symbols / configuration**
  - Root API: `group` (required), `packageId`, `variant`, aliases (`checked`, `popupEnabled`, `preview`, `hovered`), signals `toggled()` and `accepted(id)`.
  - `LookAndFeelMetaData { packageId: root.packageId }` feeds UI text/preview (`metaData.name`, `metaData.preview`).
  - Main `AbstractButton` is `checkable`, styled with `Kirigami.ShadowedRectangle`, and emits `root.toggled()` on toggle.
  - Secondary `indicator` button toggles a lazily-created `Popup` (`popupComponent.createObject(root)`), with menu accessibility role.
  - Popup list model is `LookAndFeelModel { variant: root.variant }`; delegate click emits `root.accepted(packageId)` then closes popup.
  - Performance note is explicit in code: model lookup is deferred until popup exists.

- **Dependencies**
  - QtQuick/Controls/Layouts, Kirigami, and `org.kde.plasma.landingpage.kcm` types (`LookAndFeelModel`, `LookAndFeelMetaData`, likely `LookAndFeel` enum usage from caller).

- **Integration role**
  - Serves as the core selector element used by `main.qml` for Light, Dark, and Automatic theme controls.
  - Bridges low-level metadata/model access into a compact UI component with signals for parent-level settings writes.

- **Risks / edge cases**
  - Popup lifetime is manual (create/destroy); correctness depends on `onClosed` always running.
  - `listView.model.indexOf(root.packageId)` assumes model exposes `indexOf`; if unavailable or delayed, current index can be invalid.
  - Preview image source loads directly from metadata; missing/invalid previews need graceful rendering behavior from `Image`.

- **Study notes**
  - Good example of lazy model instantiation in QML for startup cost control.
  - Accessibility is intentionally explicit (`Accessible.role/name`), including TODO for future Qt behavior.

---

## `sources/desktop/plasma-desktop/kcms/landingpage/ui/MostUsedIcon.qml`

- **Purpose**
  - Compact button component for launching “most used” KCM pages (icon + label), also reusable with explicit `kcmId` lookup.

- **Important symbols / configuration**
  - Public API: `kcmId`, aliases `kcmIcon`, `kcmName`.
  - `readonly property PlasmaCore.Action kcmAction: kcm.kcmAction(kcmId)` binds to backend-provided action.
  - Custom `contentItem` (`RowLayout` with `Kirigami.Icon` + `QQC2.Label`) avoids double-rendering behavior from `qqc2-desktop-style` (documented in comment).
  - Click behavior: `kcmAction.trigger()` if action exists.
  - Accessibility name is bound to label text.

- **Dependencies**
  - QtQuick, QQC2, Kirigami, PlasmaCore.
  - Implicit dependency on context property/object `kcm` exposing `kcmAction(id)`.

- **Integration role**
  - Used in `main.qml` for quick links (wallpaper/look-and-feel) and for repeated “most used pages” entries.

- **Risks / edge cases**
  - If `kcm` context or action is absent, button displays empty text/icon and becomes effectively inert.
  - Behavior relies on backend action text/icon quality for UI consistency.

- **Study notes**
  - Clear workaround pattern for style-engine rendering quirks when overriding `contentItem`.

---

## `sources/desktop/plasma-desktop/kcms/landingpage/ui/main.qml`

- **Purpose**
  - Top-level landing-page KCM UI (`KCMUtils.SimpleKCM`) aggregating appearance and behavior settings plus quick navigation to other KCMs.

- **Important symbols / configuration**
  - Theme section:
    - Three `LookAndFeelBox` instances: light, dark, automatic.
    - Light/dark toggles disable automatic mode and set `lookAndFeelPackage`.
    - `accepted(lnfId)` updates default light/dark package IDs.
    - Automatic option uses custom `SplitView` preview and tooltip with resolved theme names.
  - Appearance quick links:
    - `MostUsedIcon` for `kcm_wallpaper` and `kcm_lookandfeel`, visibility gated by `kcmAction !== null`.
  - Animation speed:
    - Slider with discrete `valueMapping` `[4, 2, 1.5, 1, 0.75, 0.5, 0]`.
    - Writes `kcm.globalsSettings.animationDurationFactor` on move; reverse mapping via `findIndex`.
  - Click behavior:
    - Radio buttons for double-click vs single-click behavior bound to `globalsSettings.singleClick`.
  - Behavior quick link:
    - `Kirigami.FormAction` triggering `kcm_workspace`.
  - Most used pages:
    - `Repeater` over `kcm.mostUsedModel`, delegate `MostUsedIcon`, click calls `kcm.openKCM(model.kcmPlugin)`.
    - Size harmonization via `Kirigami.SizeGroup`.

- **Dependencies**
  - QtQuick/QQC2/Layouts, Kirigami, KCMUtils, PlasmaCore, and landingpage-kcm module types/context (`kcm`, `LookAndFeel`, `SplitView`, models/settings).
  - Heavy reliance on backend settings object `kcm.globalsSettings` and action/model providers.

- **Integration role**
  - Orchestrator UI tying together reusable components (`LookAndFeelBox`, `MostUsedIcon`) and persisting settings through KCM backend bindings (`SettingHighlighter`, `SettingStateBinding`).

- **Risks / edge cases**
  - Theme “automatic” preview references child previews from other boxes; behavior depends on custom `SplitView` semantics.
  - Slider reverse mapping is threshold-based, not nearest-value; odd persisted factors may snap unexpectedly.
  - Many bindings assume backend fields/actions/models are always present and typed as expected.

- **Study notes**
  - Strong pattern of declarative settings wiring (`SettingStateBinding`/`SettingHighlighter`) and action-driven cross-KCM navigation.
  - Good file to map user-facing toggles directly to backend config keys for debugging and telemetry.

