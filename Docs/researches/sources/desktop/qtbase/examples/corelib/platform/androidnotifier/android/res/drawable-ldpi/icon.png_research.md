# Research: sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-ldpi/icon.png

Source group: `group-013459-fa922d30515d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-ldpi/icon.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-ldpi/icon.png)

- **Purpose**
  - Low-density Android drawable asset (`drawable-ldpi`) used by the Qt `androidnotifier` example, likely as app/notification iconography.

- **Important symbols/configuration**
  - Binary PNG header indicates:
    - `IHDR` width/height: `0x24 x 0x24` = **36x36 px**
    - Bit depth/color type: **8-bit RGBA** (color type `6`)
    - `pHYs`: `3780 x 3780` pixels/meter (about **96 DPI** metadata)
  - Resource qualifier `-ldpi` ties this asset to low-density screens.

- **Dependencies**
  - Android resource packaging (`aapt/aapt2`) includes this under `R.drawable.icon`-style lookup.
  - Qt Android deployment flow (example’s `android/` tree) must preserve `res/drawable-ldpi/` structure.

- **Integration role**
  - Participates in Android density-based resource selection.
  - Loaded when the example references this drawable (directly or via manifest/notification code).

- **Risks**
  - If only `ldpi` variant exists, higher-density devices may upscale it and blur.
  - If used as launcher icon, `drawable` placement may be suboptimal vs modern `mipmap-*` conventions.
  - Binary asset changes are hard to diff/review in source control.

- **Study notes**
  - Verify whether sibling density folders (`mdpi/hdpi/xhdpi/...`) exist for the same icon.
  - Trace references in Android manifest/Java/Kotlin/C++ glue to confirm exact runtime usage (launcher vs notification vs in-app).

