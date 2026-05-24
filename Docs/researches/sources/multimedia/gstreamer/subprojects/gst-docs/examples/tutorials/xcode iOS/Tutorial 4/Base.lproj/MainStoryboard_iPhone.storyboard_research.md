# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 4/Base.lproj/MainStoryboard_iPhone.storyboard

Source group: `group-023891-a39725571c6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 4/Base.lproj/MainStoryboard_iPad.storyboard`

- **Purpose:** iPad storyboard for Tutorial 4’s single-screen playback UI, wiring a `VideoViewController` to video rendering, transport controls, status text, and seek slider.
- **Important symbols/configuration:**  
  - Root controller: `customClass="VideoViewController"` (`id="dpr-3h-qM7"`).  
  - Render surface: `customClass="EaglUIView"` (`userLabel="Video"`), centered in `VideoContainer`.  
  - Fixed video constraints via outlets: `video_width_constraint` (`320`) and `video_height_constraint` (`240`).  
  - Control actions: `play:`, `pause:`, `sliderTouchDown:`, `sliderTouchUp:`, `sliderValueChanged:`.  
  - Key outlets: `video_view`, `video_container_view`, `play_button`, `pause_button`, `message_label`, `time_label`, `time_slider`.  
  - Layout: safe-area anchored `VideoContainer` on top, message+slider stack in middle, 70pt toolbar bottom.
- **Dependencies:** UIKit storyboard/autolayout runtime, Interface Builder CocoaTouch plugin, iOS deployment target, SF Symbols (`play.fill`, `pause.fill`), and app-side classes/selectors (`VideoViewController`, `EaglUIView`, IBAction/IBOutlet signatures).
- **Integration role:** Declarative UI contract between Interface Builder and controller logic; controller code is expected to drive playback state, update time/message labels, and resize/position the GL-backed video view as media caps change.
- **Risks:**  
  - Hardcoded 320x240 default video size may look small on larger iPad displays until runtime resizing occurs.  
  - `pause:` appears connected both on the custom `UIButton` and enclosing `UIBarButtonItem`, which can be confusing and may risk duplicate handling depending on event path.  
  - `video_container_view` has `userInteractionEnabled="NO"`, blocking gesture-based controls unless intentionally delegated elsewhere.
- **Study notes:** Inspect `VideoViewController` implementation to confirm dynamic constraint updates, single-fire pause behavior, and slider seek flow (touch down pauses UI updates vs touch up commit seek).

---

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 4/Base.lproj/MainStoryboard_iPhone.storyboard`

- **Purpose:** iPhone-specific variant of the same Tutorial 4 playback screen, preserving identical control model with phone-sized frames/constraints.
- **Important symbols/configuration:**  
  - Root controller: `VideoViewController` (`id="Gfc-gg-hFy"`).  
  - Render view: `EaglUIView` inside `VideoContainer`, same fixed default `320x240` constraint outlets (`video_width_constraint`, `video_height_constraint`).  
  - Same control/action surface as iPad: `play:`, `pause:`, slider touch/value actions; identical outlet set to controller properties.  
  - Device document config: `retina6_1`, portrait, `appearance="dark"`.
- **Dependencies:** Same as iPad file; additionally depends on consistency between iPhone outlet/action wiring and shared controller code.
- **Integration role:** Phone layout binding for the shared playback controller, enabling one controller class to run across idioms with separate storyboard geometry.
- **Risks:**  
  - Duplicate `pause:` wiring pattern (button + bar button item) repeats here.  
  - Fixed 320x240 initial render size can constrain visual quality/fit on varied iPhone sizes.  
  - Dark appearance with `systemBackgroundColor` resource defined as white in document resources can cause visual mismatch/confusion in static analysis (runtime dynamic system colors may still resolve correctly).
- **Study notes:** Compare behavior parity with iPad storyboard, especially safe-area/bottom controls under notches and whether controller logic normalizes video sizing and status text updates consistently across both idioms.

