# Research: sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/splash/Splash.qml

Source group: `group-012682-2cc27f990a85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/lookandfeel/org.kde.breeze/contents/splash/Splash.qml`

### Purpose
Defines the Breeze Plasma splash screen UI and its stage-driven transitions during session startup: fade-in content (logo + branding) and later fade-out of the busy spinner.

### Important symbols and configuration
- `root: Rectangle`
  - `color: "black"` establishes full-screen black backdrop.
  - `property int stage` is the external lifecycle input.
  - `onStageChanged`:
    - `stage == 2`: starts `introAnimation` to fade in `content`.
    - `stage == 5`: retargets `introAnimation` to `busyIndicator` and fades it out (`from 1 -> to 0`).
- `content: Item`
  - Starts at `opacity: 0`; main fade target for intro.
- `logo: Image`
  - Source: `images/plasma.svgz`.
  - Size tied to `Kirigami.Units.gridUnit * 8`; centered.
- `busyIndicator: Image`
  - Source: `images/busywidget.svgz`.
  - Positioned between logo and bottom area.
  - `RotationAnimator on rotation` spins infinitely, fixed `duration: 2000`, only runs when animations are enabled (`Kirigami.Units.longDuration > 1`).
- Bottom-right branding row
  - Localized text via `i18ndc(...)`: “Plasma made by KDE”.
  - Accessibility metadata on text (`Accessible.name`, `Accessible.role`).
  - KDE logo image (`images/kde.svgz`).
- `introAnimation: OpacityAnimator`
  - Default target `content`, duration `Kirigami.Units.veryLongDuration * 2`, easing `InOutQuad`.
  - Reused for two different targets via runtime retargeting.

### Dependencies
- QML imports:
  - `QtQuick`
  - `org.kde.kirigami as Kirigami`
- Runtime assets:
  - `images/plasma.svgz`
  - `images/busywidget.svgz`
  - `images/kde.svgz`
- Translation domain/key context:
  - `plasma_lookandfeel_org.kde.lookandfeel` via `i18ndc`.

### Integration role
This is the Look-and-Feel splash component used by Plasma startup flow; it relies on external stage signaling from the splash lifecycle controller/engine. It is presentation-only but tightly coupled to expected stage values (`2`, `5`).

### Risks / caveats
- Magic stage numbers (`2`, `5`) are implicit contract points; changes upstream can silently break animation timing.
- Reusing one `OpacityAnimator` by mutating `target/from/to` is compact but stateful; race/ordering issues are possible if stages change unexpectedly.
- Busy indicator is still image+rotation (`TODO` notes migration to PlasmaComponents3 BusyIndicator), so visual behavior may diverge from newer component standards.
- Spinner speed intentionally ignores user animation scaling except full-disable; this is deliberate but could conflict with user preference expectations.

### Study notes
- Good example of startup UX driven by lifecycle stages rather than timers.
- Demonstrates Kirigami unit-based sizing for DPI consistency.
- Shows accessibility and i18n included even in transient splash UI.
- The stage contract should be cross-checked with splash manager code when tracing startup behavior end-to-end.

