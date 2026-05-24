# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 3/Base.lproj/MainStoryboard_iPhone.storyboard

Source group: `group-023885-9d2b2d0ef717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 3/Base.lproj/MainStoryboard_iPad.storyboard`

**Purpose**
- iPad storyboard for Tutorial 3 player UI: video render surface, status message, and play/pause controls.

**Important symbols/configuration**
- Root controller: `ViewController` (`id=3L0-qY-zhg`).
- Video surface view: `EaglUIView` (`userLabel="Video"`), centered in `VideoContainer`.
- IBOutlets wired to controller:
  - `message_label`
  - `video_container_view`
  - `video_view`
  - `video_width_constraint` (constant `320`)
  - `video_height_constraint` (constant `240`)
- IBActions wired to controller:
  - `play:`
  - `pause:`
- UI uses SF Symbols (`play.fill`, `pause.fill`) via `UIButtonConfiguration` styles (`filled`/`tinted` capsule).
- Auto Layout + safe area; toolbar fixed height `70`, message label fixed height `30`.

**Dependencies**
- UIKit storyboard runtime (`com.apple.InterfaceBuilder3.CocoaTouch.Storyboard.XIB`).
- Custom classes expected in code: `ViewController`, `EaglUIView`.
- iOS deployment target + Interface Builder CocoaTouch plugin.
- Safe-area/layout behavior depends on iPad runtime metrics.

**Integration role**
- Declarative UI contract for Tutorial 3 playback controller.
- Exposes constraint outlets so controller can resize video view dynamically (likely to match media aspect ratio).
- Connects user controls to playback state methods in `ViewController`.

**Risks**
- Hardcoded initial video size (`320x240`) and several fixed vertical spacings may look dated on newer iPad sizes.
- `VideoContainer` has `userInteractionEnabled="NO"`; fine for passive rendering, but blocks future gesture controls unless changed.
- Mixed constraints include a fallback top constraint with priority `750` (`constant=708`), which can become brittle if layout changes.

**Study notes**
- Check `ViewController` implementation for how it updates `video_width_constraint` / `video_height_constraint`.
- Verify whether `EaglUIView` is legacy OpenGL-backed; if so, migration pressure exists toward Metal-backed rendering.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 3/Base.lproj/MainStoryboard_iPhone.storyboard`

**Purpose**
- iPhone-specific variant of the same Tutorial 3 playback UI and control wiring.

**Important symbols/configuration**
- Root controller: `ViewController` (`id=kYn-Hr-MJq`).
- Video render view: `EaglUIView` centered in `VideoContainer`, same initial constraints (`320x240`).
- IBOutlets mirror iPad file:
  - `message_label`
  - `video_container_view`
  - `video_view`
  - `video_width_constraint`
  - `video_height_constraint`
- IBActions mirror iPad file:
  - `play:`
  - `pause:`
- Document explicitly sets `useSafeAreas="YES"` and target runtime `iOS.CocoaTouch`.

**Dependencies**
- Same runtime/class dependencies as iPad storyboard (`ViewController`, `EaglUIView`, UIKit IB runtime).
- Uses system symbols and system background color resources.

**Integration role**
- Phone-form-factor layout binding for the same controller logic.
- Keeps behavior parity with iPad while adjusting frame geometry and safe-area positioning for iPhone screens.

**Risks**
- Same hardcoded default video dimensions (`320x240`) may underuse modern iPhone displays before runtime resizing.
- Fixed toolbar/message heights and constant vertical spacing can constrain adaptability (e.g., dynamic type, future device classes).
- Like iPad, `VideoContainer` is non-interactive, limiting future touch-to-focus/gesture UX.

**Study notes**
- Compare runtime behavior between iPhone/iPad in `ViewController` for orientation and aspect handling.
- Confirm whether Auto Layout constraint updates are animated or immediate during stream state changes.

