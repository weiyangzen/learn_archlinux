# Research: sources/desktop/gnome-shell/po/de.po

Source group: `group-010257-fb126f8a5c3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/de.po`

### Purpose
German (`de`) gettext catalog for GNOME Shell and related subprojects (`extensions-app`, `extensions-tool`, `gvc`). It localizes UI text, notifications, CLI/help output, settings schema descriptions, and accessibility/system prompts.

### Important symbols/configuration
- Header metadata:
  - `Project-Id-Version: gnome-shell master`
  - `POT-Creation-Date: 2026-03-03`
  - `PO-Revision-Date: 2026-03-04`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-DamnedLies-Scope: partial` (translation coverage is partial scope).
- Core gettext structures used throughout:
  - `msgid` / `msgstr`
  - plural pairs: `msgid_plural` + `msgstr[0..1]`
  - context disambiguation: `msgctxt`
  - format flags: `javascript-format`, `c-format`, `no-c-format`
- Source references (`#:`) map each string to exact GNOME Shell JS/C/XML/UI/schema locations.

### Dependencies
- Gettext toolchain and runtime i18n loading.
- Exact coupling to upstream source strings from:
  - `js/ui/*`, `js/misc/*`, `js/gdm/*`
  - `src/*.c`, `data/*.xml`, `data/*.gschema.xml.in`
  - `subprojects/extensions-app/*`, `subprojects/extensions-tool/*`, `subprojects/gvc/*`
- Correct runtime behavior depends on placeholder/format compatibility with upstream code (`%s`, `%d`, `%H:%M`, etc.).

### Integration role
- Acts as the German localization layer consumed at runtime and build/install time.
- Covers both desktop UI and CLI-facing text (notably `extensions-tool` command descriptions/errors).
- Includes active entries plus obsolete historical entries (`#~`), which preserve past translations but are not currently used.

### Risks
- Placeholder/format drift risk: any mismatch between source and translation can break rendering or produce runtime format errors.
- Search keyword quality risk: keyword strings must remain properly delimited; one entry appears suspicious:
  - `recordBildschirmfoto` in translated screenshot keywords suggests a missing separator, likely reducing search matching quality.
- Terminology consistency risk across large surface area (e.g., “Power Mode” vs “Energieprofil/Energie-Modus” comments indicate translator uncertainty).
- Partial-scope indicator implies potential untranslated/new strings elsewhere.

### Study notes
- High-churn domains: screenshots, networking, power profiles, extensions, login/auth flows.
- Translator comments and inline discussion are useful for understanding term choices and unresolved wording debates.
- Obsolete block (`#~`) is a useful change-history signal for GNOME Shell UI evolution but should not be treated as active UI text.

