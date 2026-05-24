# Research: sources/desktop/gnome-control-center/panels/mouse/assets/touch-scroll-traditional.webm

Source group: `group-010045-b4d83f2a3925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/mouse/assets/touch-scroll-natural.webm`
- **Purpose:** UI demo asset for the Mouse/Touchpad panel; filename and embedded `SCENE=touchpad natural` indicate it illustrates *natural* touchpad scrolling behavior.
- **Important symbols/config:** Matroska/WebM container (`webm`), video codec `V_VP9`, duration metadata `00:00:04.000000000`, `ALPHA_MODE=0` (no alpha), language `und`, mux/encode tags `Lavf61.7.100` and `Lavc61.19.101 libvpx-vp9`.
- **Provenance metadata:** Embedded `FILE=/var/home/jimmac/SparkleShare/settings-mockups/mouse-and-touchpad/src/mouse-touchpad-v3.blend`, `DATE=2025/04/09 09:28:33`, and `SCENE` tag; indicates export from a Blender-based mockup workflow.
- **Dependencies:** Requires runtime WebM/VP9 decode support from the desktop media stack used by gnome-control-center; packaging must preserve this exact asset path/name for UI lookup.
- **Integration role:** Static media resource likely shown in option preview/onboarding for the “natural scroll” toggle in the mouse/touchpad settings flow.
- **Risks:** Binary file is hard to review in diffs; codec support/perf can vary on older systems; asset provenance/licensing should remain traceable; any rename/path change can silently break preview loading.
- **Study notes:** Use `ffprobe`/`mediainfo` to confirm resolution/FPS/track count; extract a representative frame/GIF for docs; add checksum-based integrity checks in packaging/tests if asset regressions are a concern.

## `sources/desktop/gnome-control-center/panels/mouse/assets/touch-scroll-traditional.webm`
- **Purpose:** Companion UI demo asset for the same panel; filename and embedded `SCENE=touchpad traditional` indicate it illustrates *traditional* scrolling behavior.
- **Important symbols/config:** WebM container, VP9 video track (`V_VP9`), duration metadata `00:00:04.000000000`, `ALPHA_MODE=0`, language `und`, encoded/muxed with `Lavc61.19.101 libvpx-vp9` + `Lavf61.7.100`.
- **Provenance metadata:** Embedded source `FILE=/var/home/jimmac/SparkleShare/settings-mockups/mouse-and-touchpad/src/mouse-touchpad-v3.blend`, `DATE=2025/04/09 09:29:14`; exported ~41s after the natural variant, suggesting a paired render set.
- **Dependencies:** Same runtime decode and packaging constraints as the natural variant; both files must ship together for consistent option previews.
- **Integration role:** Provides the “traditional scroll” preview so users can compare behaviors side-by-side in settings UX.
- **Risks:** Same binary-review and compatibility risks; additionally, pair drift risk (one asset updated without the other) can cause inconsistent visual messaging.
- **Study notes:** Validate both variants share matched technical parameters (resolution/FPS/length) and differ only in motion semantics; capture side-by-side QA playback to prevent UI regressions.

