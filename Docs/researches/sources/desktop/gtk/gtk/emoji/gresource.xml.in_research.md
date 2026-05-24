# Research: sources/desktop/gtk/gtk/emoji/gresource.xml.in

Source group: `group-010587-06985258ae0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/emoji/fi.data`
- **Purpose:** Finnish emoji metadata payload used for emoji lookup/search (names + keywords).
- **Important symbols/configuration:** Binary/NUL-delimited structure with repeated emoji records; visible fields include English emoji names, Finnish localized names, and Finnish/English search aliases. Interleaved non-text bytes indicate packed indices/offsets rather than plain text-only data.
- **Dependencies:** Consumed via GTK resource loading (paired with `@lang@.data` resource entry). Depends on a generator/build step that emits this binary format.
- **Integration role:** Locale-specific dataset for GTK emoji chooser/search behavior (`fi` language).
- **Risks:** Manual edits are high-risk (binary layout corruption, invalid offsets, broken lookup). Localization quality issues (synonyms, typos, outdated terms) directly affect search relevance.
- **Study notes:** Treat as generated artifact; changes should come from source emoji/annotation generation pipeline, not hand-editing this file.

## `sources/desktop/gtk/gtk/emoji/gresource.xml.in`
- **Purpose:** GResource template declaring emoji data as an embedded runtime resource.
- **Important symbols/configuration:** `prefix="/org/gtk/libgtk/emoji/"`; single file entry `<file>@lang@.data</file>` where `@lang@` is substituted during build.
- **Dependencies:** Build-time template substitution and GLib resource compilation tooling.
- **Integration role:** Registers locale-specific emoji data under a stable resource path so GTK runtime code can load it by language.
- **Risks:** Wrong `@lang@` substitution, missing generated `.data` file, or prefix/path mismatch will make emoji localization unavailable at runtime.
- **Study notes:** This file is intentionally minimal; correctness hinges on build-system wiring and resource path consistency with runtime lookup code.

