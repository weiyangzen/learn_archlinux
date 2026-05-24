# Research: sources/desktop/kwin/doc/windowspecific/window-matching-tbird-reminder.png

Source group: `group-010937-38ac9c0dc3e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/doc/windowspecific/window-matching-tbird-reminder.png`

- **Purpose**: Screenshot asset used in KWin handbook docs to illustrate the **Window Matching** tab state for the “Thunderbird - Reminder” rule workflow.
- **Important symbols/configuration**:
  - Referenced via DocBook: `<imagedata fileref="window-matching-tbird-reminder.png" format="PNG"/>`.
  - Main upstream reference: `sources/desktop/kwin/doc/windowspecific/index.docbook:933` (inside section `thunderbird---reminder`).
- **Dependencies**:
  - Doc toolchain: `kdoctools_create_handbook(...)` in `sources/desktop/kwin/doc/windowspecific/CMakeLists.txt`.
  - Consumed by multiple localized DocBook trees under `sources/desktop/kwin/po/*/docs/kcontrol/windowspecific/index.docbook` (same `fileref` string appears across many locales).
- **Integration role**:
  - Part of a sequential tutorial triad in the Thunderbird reminder subsection: `tbird-reminder-info.png` -> `window-matching-tbird-reminder.png` -> `tbird-reminder-attribute-2.png`.
  - This file acts as the “back-filled Window Matching tab + description entry” step between detection and attribute enabling.
- **Observed file facts**:
  - PNG, RGB, non-interlaced, `739x780`, `54026` bytes.
- **Risks**:
  - UI-doc drift risk: if KWin rule editor UI labels/layout change, this screenshot can become misleading while docs still build.
  - Localization coupling risk: many translated docs reference this exact filename; rename/removal without sync causes broken handbook images.
  - Accessibility/document quality risk: `<textobject><phrase></phrase></textobject>` is empty nearby, so screenshot context depends heavily on surrounding prose.
- **Study notes**:
  - For future audits, validate this image against current KWin “Detect Window Properties” -> “Window Matching” flow and Thunderbird reminder window class/type behavior.
  - If updating, keep filename stable or batch-update all `po/*` DocBook references in the same change.

