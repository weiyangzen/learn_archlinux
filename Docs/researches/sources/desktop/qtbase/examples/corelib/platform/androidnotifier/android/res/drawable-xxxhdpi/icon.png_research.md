# Research: sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-xxxhdpi/icon.png

Source group: `group-013463-2370d2296fa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-xxxhdpi/icon.png`

- **Path**: [icon.png](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-xxxhdpi/icon.png)
- **Purpose**: High-density Android drawable asset for the Qt `androidnotifier` example’s Android packaging/resources.
- **Important symbols/config**
  - PNG signature present.
  - `IHDR`: `192 x 192`, `8-bit`, `RGBA` (`color type 6`), non-interlaced.
  - Chunk layout observed: `IHDR` -> `IDAT` (multiple) -> `IEND`.
  - No obvious textual metadata chunks (`tEXt/iTXt/zTXt`) detected.
- **Dependencies**
  - Android resource system (`res/drawable-xxxhdpi/...`) and build tooling (`aapt/aapt2`) that compiles drawables into app resources.
  - Consumed indirectly by example Android-side code/config (exact callsite not in this work item).
- **Integration role**
  - Provides density-qualified bitmap for `xxxhdpi` devices.  
  - Likely selected by Android resource resolution when this drawable name is requested at runtime.
- **Risks**
  - Binary asset: hard to diff/review semantically in code review.
  - If matching density variants are missing/inconsistent in sibling folders, runtime scaling may degrade quality.
  - If used as a notification small icon, full-color RGBA artwork can render poorly on modern Android (depends on usage path).
- **Study notes**
  - Verify same basename exists across other density buckets for consistent selection behavior.
  - Trace actual reference (`R.drawable.icon` / manifest / Qt Android glue) before changing dimensions or alpha behavior.

