# Research: sources/desktop/kwin/po/nl/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011100-ce15b8d4f6ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/nl/docs/kcontrol/windowspecific/index.docbook`

### Purpose
Dutch (`nl`) DocBook manual page for KDE/KWin “Window Rules” (`Vensterregels`). It explains how users create per-window behavior rules (matching criteria + attribute overrides), with walkthroughs and troubleshooting examples.

### Important Symbols / Configuration
- Document root and metadata:
  - `<book id="windowspecific" lang="&language;">`
  - `<date>2016-06-23</date>`, `<releaseinfo>Plasma 5.8</releaseinfo>`
- DocBook/KDE entity wiring:
  - `<!DOCTYPE ... "dtd/kdedbx45.dtd">`
  - entity toggles like `%Dutch`, `&FDLNotice;`, `&documentation.index;`
- Core semantic chapter IDs used as anchors/cross-links:
  - `window-specific`, `overview`, `kwin-rule-editor`, `window-matching0`, `window-attributes1`, `examples`, `application-workarounds`, `credits`
- Rule model documented in content:
  - Matching operators: ignore, exact, substring, regex
  - Rule evaluation order: top-to-bottom, first matching rule wins per conflicting attribute
  - Attribute parameter modes: “initially apply”, “remember”, “force”, temporary/one-shot application

### Dependencies
- KDE DocBook toolchain and shared entities/macros (`&kwin;`, `&systemsettings;`, etc.).
- Local image assets referenced via `fileref="*.png"` for screenshots.
- External links relied on in text:
  - KDE UserBase KWin Rules page/history
  - Qt regex docs (`qregexp`, Qt5-era)
  - KDE bug report example

### Integration Role
- Acts as localized end-user documentation for KWin window-specific settings within KDE docs tree.
- Provides translatable instructional content that aligns with KCM/UI labels and behavior in System Settings.
- Supplies stable anchor IDs for intra-doc links and likely downstream help-center indexing/export.

### Risks / Maintenance Concerns
- Version drift: explicitly tied to Plasma 5.8 (2016), while UI/behavior may have changed.
- Terminology/API drift: references Qt5 `QRegExp` docs and mixed modern hints (`kcmshell6`) suggest partial updates.
- Translation/wording inconsistencies and minor typos may reduce clarity in procedural steps.
- Many screenshot dependencies; missing/renamed assets can break rendered documentation quality.
- Complex cross-linking by `id` increases risk of broken navigation if sections are renamed/split.

### Study Notes
- Treat this file as a specification of KWin rule concepts and UX flow, not authoritative for current UI state.
- If updating, verify:
  1. chapter IDs/cross-links,
  2. screenshot availability,
  3. UI label parity with current Plasma,
  4. external link freshness (especially Qt regex guidance).

