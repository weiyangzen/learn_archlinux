# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 2/Base.lproj/MainStoryboard_iPhone.storyboard

Source group: `group-023879-df72ff20e251`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 2/Base.lproj/MainStoryboard_iPad.storyboard`

- **Purpose**: iPad storyboard for Tutorial 2 UI, defining one `ViewController` scene with a status/message label and playback controls (`play`, `pause`) in a bottom toolbar.
- **Important symbols/configuration**:
  - Root `<document>` targets `iOS.CocoaTouch.iPad`, `useAutolayout="YES"`, `initialViewController="6YK-Im-And"`.
  - Controller uses `customClass="ViewController"`.
  - Outlet: `message_label -> Y6i-9t-Uat` (label text defaults to `Initializing...`).
  - Actions: `play:` and `pause:` wired from custom toolbar buttons to the controller.
  - UI resources use SF Symbols: `play.fill`, `pause.fill`; background uses `systemBackgroundColor`.
  - Layout constraints pin label and toolbar to safe area; label fixed height `30`, toolbar min height `>=70`.
- **Dependencies**:
  - UIKit storyboard runtime + Interface Builder metadata (`IBCocoaTouchPlugin`).
  - A `ViewController` class implementing `@IBOutlet message_label` and `@IBAction play:/pause:`.
  - iOS safe-area and system symbol/color availability.
- **Integration role**: Acts as declarative UI contract for the iPad variant; runtime logic (likely media pipeline state updates) must drive `message_label` text and button action behavior.
- **Risks**:
  - Strong coupling to selector/outlet names; code refactors can silently break connections.
  - Fixed heights (`30`, `>=70`) may constrain dynamic type/accessibility scaling.
  - Declared `appearance="light"`; dark-mode visual behavior may be unvalidated.
- **Study notes**:
  - This file is almost purely wiring/layout; behavior lives outside storyboard.
  - Safe-area anchoring indicates intent to avoid overlap with system UI on iPad.

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 2/Base.lproj/MainStoryboard_iPhone.storyboard`

- **Purpose**: iPhone storyboard counterpart of Tutorial 2 with the same single-screen control surface (message label + play/pause toolbar).
- **Important symbols/configuration**:
  - Root `<document>` targets `iOS.CocoaTouch`, `initialViewController="mLe-MM-wSl"`, device profile `retina6_12`.
  - Controller uses `customClass="ViewController"`.
  - Outlet: `message_label -> gVY-Kr-75V`.
  - Actions: `play:` and `pause:` wired to controller `mLe-MM-wSl`.
  - Uses same SF Symbols (`play.fill`, `pause.fill`) and `systemBackgroundColor`.
  - Constraint model matches iPad: label above toolbar, both pinned to safe area, label height `30`, toolbar min `>=70`.
- **Dependencies**:
  - Same UIKit/IB runtime dependencies as iPad storyboard.
  - Same code-side contract in `ViewController` for outlet/actions.
- **Integration role**: Phone-specific layout asset for the same tutorial logic; enables size-class/device separation without changing controller API.
- **Risks**:
  - Duplicate UI definitions across iPhone/iPad can drift over time (feature or style mismatch).
  - Same selector/outlet fragility and accessibility sizing concerns as iPad file.
  - `Base.lproj` path suggests base localization only; visible string `Initializing...` may remain untranslated if not externalized.
- **Study notes**:
  - Functional parity with iPad storyboard is high; primary differences are canvas/device geometry and object IDs.
  - Useful reference for how tutorial keeps one controller contract while splitting form-factor layout.

