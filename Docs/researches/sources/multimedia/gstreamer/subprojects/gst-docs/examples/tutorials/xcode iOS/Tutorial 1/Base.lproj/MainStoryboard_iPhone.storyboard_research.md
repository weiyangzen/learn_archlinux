# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 1/Base.lproj/MainStoryboard_iPhone.storyboard

Source group: `group-023873-90df01c4a4d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../Tutorial 1/Base.lproj/MainStoryboard_iPad.storyboard`
- **Purpose:** iPad storyboard for Tutorial 1; defines a single initial `ViewController` scene with one centered multi-line `UILabel`.
- **Important symbols/config:**
  - `initialViewController="X2s-ia-pOf"`.
  - `<viewController ... customClass="ViewController">` binds UI to app-side controller logic.
  - Outlet connection: `property="label"` -> label id `4w6-PN-gDi`.
  - Auto Layout: label pinned `leading/trailing = 20`, vertically centered in root view.
  - Label font is system `24pt`; `numberOfLines="0"`; `preferredMaxLayoutWidth="280"`.
  - Background uses `systemBackgroundColor`.
- **Dependencies:** iOS deployment target metadata, Interface Builder CocoaTouch plugin (`22130`), Xcode-8-format compatibility capability.
- **Integration role:** Device-specific Base localization asset loaded for iPad runtime; likely paired with `ViewController` code that updates `label` text (e.g., GStreamer tutorial status/output).
- **Risks/notes:**
  - Uses duplicated per-device storyboard pattern (iPad/iPhone), which can drift over time.
  - Height constraint on label has priority `1` (effectively negligible); layout relies mostly on intrinsic content size.
  - `preferredMaxLayoutWidth=280` may cause earlier wrapping than expected on wide iPad layouts.
  - Older layout guide style (`viewControllerLayoutGuide`) suggests legacy storyboard conventions.

### FILE: `.../Tutorial 1/Base.lproj/MainStoryboard_iPhone.storyboard`
- **Purpose:** iPhone storyboard variant of the same Tutorial 1 UI: one `ViewController` with one centered multi-line `UILabel`.
- **Important symbols/config:**
  - `initialViewController="2"`.
  - `<viewController ... customClass="ViewController">`.
  - Outlet connection: `property="label"` -> label id `Cit-jt-jhM`.
  - Constraints mirror iPad: `leading/trailing = 20`, centered on Y.
  - Label uses system `24pt`, `numberOfLines="0"`, `preferredMaxLayoutWidth="280"`.
  - `systemBackgroundColor` in resources; declares “System colors in document resources” capability.
- **Dependencies:** iOS deployment metadata, same IB plugin family, Xcode-8-format compatibility plus system-color capability (`minToolsVersion=11.0`).
- **Integration role:** iPhone runtime UI entry point for the same `ViewController` logic; keeps phone layout independent from iPad geometry.
- **Risks/notes:**
  - Same maintenance drift risk versus iPad storyboard due to duplicated structure.
  - Fixed `24pt` text with fixed side margins can reduce usable text area on smaller phones.
  - `preferredMaxLayoutWidth=280` may not match actual available width (`353` in frame), affecting wrap behavior.
  - Legacy storyboard format/capabilities may be auto-migrated by newer Xcode, causing noisy diffs.

