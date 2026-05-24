# Research: sources/desktop/kwin/po/nl/docs/kcontrol/kwindecoration/index.docbook

Source group: `group-011093-7d542a290c54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/nl/docs/kcontrol/kwindecoration/index.docbook`

- **Purpose**
  - Dutch DocBook user documentation for KWin’s **Window Decorations** settings module in KDE System Settings.
  - Explains style selection, per-style configuration, titlebar button layout, accessibility-related border width, and related “Window Rules” workflow.

- **Important symbols / configuration**
  - Doc root and metadata: `<article id="kwindecoration" lang="&language;">`, `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
  - Section structure:
    - `<sect1 id="window-deco">` main page.
    - Subsections: `Vensterdecoraties`, `Decoraties`, `Titelbalkknoppen`.
  - Build/locale entities:
    - `<!ENTITY % Dutch "INCLUDE">` (language toggle pattern).
    - Author/mail entities (`&Rik.Hemsley;`, etc.) resolved externally.
  - UI references and assets:
    - Screenshots: `main.png`, `decoration.png`, `button.png`, inline `configure.png`.
    - Internal help link: `help:/kcontrol/windowspecific`.
    - External tutorial link: `https://develop.kde.org/docs/extend/plasma/aurorae/`.

- **Dependencies**
  - KDE DocBook DTD: `dtd/kdedbx45.dtd`.
  - KDE docs entity catalog (for `&language;`, author entities, `&systemsettings;`, `&eg;`).
  - Image files colocated with this doc path for successful render.
  - KDE help system handling `help:/...` URIs.

- **Integration role**
  - Part of localized KDE documentation tree (`po/nl/docs/...`), feeding Help Center/System Settings docs for KWin configuration UX.
  - Bridges user-facing settings UI and related modules (notably Window Rules).

- **Risks / quality notes**
  - Version drift risk: content is tagged Plasma 5.21 and may not match newer UI.
  - Localization consistency issues visible in snippet:
    - Typo: “U **wort** aangespoord...”
    - One tip remains in English (“If you are interested in creating your own window decoration...”).
  - Broken-doc risk if screenshot files or entity definitions are missing at build/package time.

- **Study notes**
  - Useful reference for mapping KWin decoration UX concepts to docs taxonomy (style selection vs per-window overrides vs titlebar button customization).
  - Good candidate for localization QA pass and UI-version verification against current Plasma behavior.

