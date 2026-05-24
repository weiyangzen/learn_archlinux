# Research: sources/desktop/gnome-shell/po/pa.po

Source group: `group-010285-b6799638c2f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/pa.po`

- **Purpose**
  - Punjabi (`pa`) gettext catalog for GNOME Shell and related subprojects (core shell UI, extensions app, extensions CLI/tooling, GVC audio labels).
  - Maps English `msgid` strings to Punjabi `msgstr` for runtime UI localization.

- **Important symbols/configuration**
  - Header metadata defines translation behavior and provenance: `Project-Id-Version`, bug URL, `POT-Creation-Date` (2025-03-10), `PO-Revision-Date` (2025-03-14), translator/team, UTF-8 encoding.
  - `Plural-Forms: nplurals=2; plural=(n != 1);` controls plural selection (`msgid_plural` + `msgstr[0/1]`).
  - Uses `msgctxt` to disambiguate identical source strings by context (for example search-result vs window/menu usage).
  - Format flags (`javascript-format`, `c-format`, `no-c-format`) indicate placeholders/format parsing constraints.
  - Source references (`#:`) connect each string to exact source files and lines across JS/C/UI/XML/schema files.
  - Contains active entries plus obsolete historical translations (`#~ ...`) retained for translator history.

- **Dependencies**
  - Depends on gettext/PO tooling and GNOME i18n pipeline (POT extraction from JS/C/XML/UI schema sources).
  - Depends on upstream string stability in referenced GNOME Shell components and subprojects.
  - Requires correct runtime locale selection (`pa`) in GNOME environment.

- **Integration role**
  - Loaded by GNOME Shell localization at runtime to render Punjabi UI labels, dialogs, notifications, settings descriptions, auth prompts, and CLI help text.
  - Broad coverage means this single catalog influences both desktop UX and extension-management workflows.

- **Risks**
  - Placeholder mismatch risk (`%s`, `%d`, `%H∶%M`, etc.) can cause runtime formatting errors or broken output.
  - Plural/grammar correctness risk in numeric strings if `msgstr[n]` semantics drift from Punjabi usage.
  - Context collision risk if `msgctxt` is dropped/changed upstream.
  - Accelerator/shortcut marker risk (`_` in menu labels) can conflict or disappear.
  - Terminology consistency risk across very large surface area (network/security/power/accessibility/extension tooling).

- **Study notes**
  - Validate flagged format strings first (`javascript-format`, `c-format`) before linguistic polish.
  - Review date/time format translations carefully (some entries intentionally reorder day/month).
  - Treat schema descriptions and security/authentication text as high-sensitivity strings (must stay precise).
  - Obsolete `#~` section is useful for migration history but should not be treated as active runtime content.

