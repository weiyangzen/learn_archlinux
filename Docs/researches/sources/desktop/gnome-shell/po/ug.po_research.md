# Research: sources/desktop/gnome-shell/po/ug.po

Source group: `group-010296-f312e9a8d89d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/ug.po`

### Purpose
Uyghur (`ug`) localization catalog for GNOME Shell and closely related subprojects (core shell UI, GDM login flows, extensions app/tool, GVC audio labels). It maps English source strings (`msgid`) to Uyghur translations (`msgstr`) used at runtime and in packaged desktop metadata.

### Important symbols / configuration
- **PO header metadata**
  - `Project-Id-Version: gnome-shell`
  - `POT-Creation-Date: 2026-01-20`
  - `PO-Revision-Date: 2026-01-27`
  - `Language: ug`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (critical for plural handling)
- **Translation constructs**
  - `msgctxt` used to disambiguate same English strings in different UI contexts.
  - `msgid_plural` with `msgstr[0]` only, consistent with Uyghur single plural form rule.
  - Format-sensitive entries include `javascript-format`, `c-format`, `no-c-format`.
- **Source coverage references**
  - `data/*.xml`, `data/*.gschema.xml.in`, `js/ui/*`, `js/gdm/*`, `src/*.c`, and `subprojects/extensions-*`.
  - Includes active entries and many obsolete `#~` historical strings.

### Dependencies
- GNU gettext toolchain (`msgfmt`, merge/update via POT).
- GNOME Shell source string extraction from JS/C/XML/UI files.
- Runtime formatting dependencies:
  - GLib/strftime-style placeholders (`%H:%M`, `%B %-d %Y`, etc.).
  - C/JS interpolation tokens (`%s`, `%d`, `%u`).
- Extensions tooling/domain strings indicate coupling with `subprojects/extensions-app` and `subprojects/extensions-tool`.

### Integration role
- Loaded by GNOME Shell i18n domain to render Uyghur UI text across:
  - Shell chrome (overview, quick settings, notifications, system actions),
  - Authentication/session dialogs (GDM/polkit/network auth),
  - Screenshot/screencast UX,
  - Extensions management app/CLI.
- Schema description translations improve localized system settings UX/documentation.
- Desktop/metainfo translations affect app center/menu presentation.

### Risks
- **Placeholder mismatch risk** (`%s/%d/%u`, strftime tokens): can break runtime rendering or produce malformed text.
- **Context drift risk**: same English source in multiple contexts may need different Uyghur phrasing; missing `msgctxt` awareness can cause semantic errors.
- **Terminology consistency risk** across shell vs extensions tool (e.g., “extension”, “session”, “workspace”).
- **Staleness risk** from large obsolete `#~` block: increases maintenance noise and can hide active-string regressions.
- **Naturalness/grammar quality risk** in some machine-like phrases, especially new features (screen-time/break prompts), which may reduce UX clarity.

### Study notes
- Prioritize QA on high-impact flows: login/auth errors, shutdown/restart dialogs, network auth, extension compatibility errors.
- Validate all format strings with `msgfmt --check-format`.
- Diff against latest POT to spot fuzzy/missing entries and changed placeholders.
- Consider glossary normalization for recurring technical terms (extension, quick settings, screencast, power profile).
- Review obsolete entries only as migration history; avoid using them as current source of truth.

