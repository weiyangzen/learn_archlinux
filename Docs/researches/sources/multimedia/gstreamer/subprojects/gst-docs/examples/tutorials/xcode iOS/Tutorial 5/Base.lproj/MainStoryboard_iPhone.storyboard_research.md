# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 5/Base.lproj/MainStoryboard_iPhone.storyboard

Source group: `group-023898-a1b9b415c0f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 5/Base.lproj/MainStoryboard_iPad.storyboard`

- **Purpose**
  - iPad UI definition for Tutorial 5 app flow: `NavigationController` → `LibraryViewController` (table of media) → `VideoViewController` (playback screen).

- **Important symbols / configuration**
  - Root nav controller id: `b7k-ZL-0G1`.
  - Library screen custom class: `LibraryViewController` (`VW0-ax-bPv`).
  - Table cell reuse id: `CellIdentifier`, subtitle style, label tags `10` (title) and `11` (subtitle).
  - Push segue id: `playVideo` from library cell to playback VC.
  - Refresh button action: `refresh:` on `LibraryViewController`.
  - Playback VC custom class: `VideoViewController` with embedded `EaglUIView` (`customClass="EaglUIView"`) sized by fixed constraints `320x240`.
  - Playback toolbar uses SF Symbols `play.fill` / `pause.fill`; message label default text `Initializing...`; slider present.

- **Dependencies**
  - UIKit storyboard runtime (`iOS.CocoaTouch.iPad`), Auto Layout + safe area.
  - App classes: `LibraryViewController`, `VideoViewController`, `EaglUIView`.
  - System symbol images and system colors.

- **Integration role**
  - Declares navigation and baseline playback layout that controller code is expected to populate/control (media list, video surface, time/progress/status UI).

- **Risks / gaps**
  - No explicit playback control `IBAction` hookups visible on iPad (play/pause/slider), and no explicit `IBOutlet` block in this storyboard snippet for `VideoViewController`; controls may be non-functional unless wired programmatically.
  - Fixed `320x240` video constraints can underuse large iPad screens and may require runtime resizing logic.
  - `VideoContainer` has `userInteractionEnabled="NO"`; fine for passive video surface, but blocks gestures if later needed.

- **Study notes**
  - Verify `VideoViewController` iPad wiring in source (`viewDidLoad`/manual target-action/outlet assignment).
  - Check whether label tags `10/11` are used in table cell configuration code.
  - Compare iPad controller behavior against iPhone storyboard (which has explicit outlet/action bindings).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 5/Base.lproj/MainStoryboard_iPhone.storyboard`

- **Purpose**
  - iPhone UI definition for same Tutorial 5 flow: library list and playback, tuned to phone dimensions.

- **Important symbols / configuration**
  - Root nav controller id: `z4I-U6-JHy`.
  - Library custom class: `LibraryViewController` (`bdY-7c-pia`), same `CellIdentifier`, tags `10/11`, segue `playVideo`, refresh action `refresh:`.
  - Playback custom class: `VideoViewController` (`39p-ag-Tmh`) with `EaglUIView` video view and fixed `320x240` constraints.
  - Explicit playback actions wired:
    - `play:` on play button
    - `pause:` on pause button
    - Slider: `sliderTouchDown:`, `sliderTouchUp:`, `sliderValueChanged:`
  - Explicit outlets wired:
    - `message_label`, `pause_button`, `play_button`, `time_label`, `time_slider`
    - `video_container_view`, `video_view`, `video_width_constraint`, `video_height_constraint`

- **Dependencies**
  - UIKit storyboard runtime (`iOS.CocoaTouch`), Auto Layout/safe area.
  - Same custom classes and system symbols/colors as iPad version.

- **Integration role**
  - Serves as the fully wired interactive reference implementation for playback controls and status updates on phone.

- **Risks / gaps**
  - Fixed `320x240` video constraints can be limiting on varied iPhone sizes/orientations.
  - Document device appearance is dark, but declared `systemBackgroundColor` resource is static white in this file; potential visual mismatch in dark mode if not overridden at runtime.
  - `VideoContainer` interaction disabled, so scrubbing/gesture-on-video features would need design changes.

- **Study notes**
  - Treat this storyboard as the expected wiring contract for `VideoViewController` selectors/outlets.
  - Use it as baseline when auditing iPad parity (missing hookups are likely accidental or handled in code).
  - Confirm controller code updates width/height constraints dynamically to preserve aspect ratio with real stream dimensions.

