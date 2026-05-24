# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/res/layout/main.xml

Source group: `group-023800-e6efe88a299d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-1/res/layout/main.xml`

**Purpose**
- Defines the Android UI layout for tutorial app screen 1.
- Provides a minimal full-screen container with one centered `TextView` for status/info output.

**Important symbols / configuration**
- Root: `LinearLayout`
  - `android:layout_width="match_parent"`
  - `android:layout_height="match_parent"`
  - `android:orientation="vertical"`
- Child: `TextView` with id `@+id/textview_info`
  - Full-screen sizing (`match_parent` width/height)
  - Centered content via `android:gravity="center_vertical|center_horizontal"`
  - Uses platform large text style: `?android:attr/textAppearanceLarge`

**Dependencies**
- Android framework resource system (`res/layout`, `R.id.textview_info`).
- Activity/fragment code is expected to reference `textview_info` and update displayed text.
- Theme attribute resolution for `textAppearanceLarge` depends on active Android theme.

**Integration role**
- Likely the main content view for `android-tutorial-1`, used to show runtime tutorial messages (e.g., GStreamer init/playback status) rather than complex controls.
- Acts as a simple UI surface while media logic lives in Java/Kotlin/native layers.

**Risks / limitations**
- `TextView` fills the parent, so adding more views later requires layout changes.
- Uses old style reference (`?android:attr/...`), generally fine but can look inconsistent across API/theme variants.
- No padding/margins; long text may appear cramped at edges.
- No localization/default text defined in XML (relies on runtime assignment).

**Study notes**
- This file is intentionally minimal for tutorial clarity.
- Good entry point to trace UI-to-logic wiring: find where `R.id.textview_info` is looked up and updated in app code.

