# Research: sources/desktop/plasma-workspace/applets/analog-clock/qml/configGeneral.qml

Source group: `group-012426-70f883be06be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/plasma-workspace/applets/analog-clock/qml/Hand.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/analog-clock/qml/Hand.qml)
- **Purpose:** Reusable clock-hand renderer (`KSvg.SvgItem`) with rotation origin logic based on SVG hints; used for hour/minute/second hands and shadows.
- **Important symbols/config:** `handRotation` (alias to `Rotation.angle`), `svgScale`, `horizontalRotationOffset`/`verticalRotationOffset`, `rotationCenterHintId`, computed `horizontalRotationCenter`/`verticalRotationCenter`.
- **Dependencies:** `QtQuick`, `org.kde.ksvg`, `org.kde.kirigami` (for `Kirigami.Units.longDuration` in rotation animation).
- **Integration role:** Consumed by `main.qml` with different `elementId` values (`HourHand`, `MinuteHand`, `SecondHand`, shadow variants); parent supplies scale, rotation, and optional shadow offsets.
- **Risks/quirks:** Several parity/alignment calculations use `width` where `height` might be expected (`verticalRotationCenter` fallback and `height` computation use `width % 2`), which may be intentional pixel-snapping but is an audit point for visual drift on non-square assets.
- **Study notes:** Rotation animation is always clockwise with elastic easing; verify whether this is desirable for all time jumps (e.g., minute rollover/reload).

## [sources/desktop/plasma-workspace/applets/analog-clock/qml/config.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/analog-clock/qml/config.qml)
- **Purpose:** Declares plasmoid config categories shown in settings UI.
- **Important symbols/config:** Single `ConfigCategory` named “Appearance”, icon `preferences-desktop-color`, source `configGeneral.qml`.
- **Dependencies:** `QtQuick`, `org.kde.plasma.configuration`.
- **Integration role:** Entry point for config pages; maps plasmoid settings dialog to the general appearance controls.
- **Risks:** Minimal; main risk is broken settings navigation if `source` filename changes.
- **Study notes:** If adding new tabs, extend this model with additional `ConfigCategory` entries.

## [sources/desktop/plasma-workspace/applets/analog-clock/qml/configGeneral.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/analog-clock/qml/configGeneral.qml)
- **Purpose:** Implements user-facing general settings controls.
- **Important symbols/config:** `cfg_showSecondHand` and `cfg_showTimezoneString` aliases bind checkbox state directly to plasmoid config keys.
- **Dependencies:** `QtQuick`, `QtQuick.Controls`, `org.kde.kirigami`, `org.kde.kcmutils`.
- **Integration role:** Writes configuration consumed in `main.qml` as `Plasmoid.configuration.showSecondHand` and `showTimezoneString`.
- **Risks:** Config key coupling is implicit via alias names; renaming aliases/keys without coordinated updates breaks persistence.
- **Study notes:** Layout uses `Kirigami.FormLayout`; localization handled via `i18n(...)`.

## [sources/desktop/plasma-workspace/applets/analog-clock/qml/main.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/applets/analog-clock/qml/main.qml)
- **Purpose:** Main analog clock plasmoid UI/behavior: compact analog face + optional timezone label + expanded monthly calendar view.
- **Important symbols/config:** `Clock` data source (`clockSource`), derived `hours/minutes/seconds`, `showSecondsHand`, `showTimezone`; tooltip strings from localized current time/date; `trackSeconds` toggled by settings or hover state.
- **Dependencies:** QtQuick/Layouts, Plasma (`plasmoid`, `core`, `components`), `KSvg`, Kirigami, `org.kde.plasma.clock`, `org.kde.plasma.workspace.calendar`.
- **Integration role:** Composes `Hand.qml` instances with themed SVG parts from `widgets/clock`; links config UI state to rendering; provides `MonthView` as full representation.
- **Risks/quirks:** Strong dependence on theme SVG element/hint IDs (`ClockFace`, `HourHand`, hint offsets, etc.); missing elements can degrade alignment. Cast `(compactRepresentationItem as MouseArea)` in `trackSeconds` depends on representation type consistency. Pixel rounding/even-size enforcement may still cause subtle subpixel issues across themes/scales.
- **Study notes:** `180 + ...` rotation offsets imply asset baseline orientation; shadow offsets are inferred from optional hint elements and recomputed on SVG repaint, so theme changes are handled dynamically.

