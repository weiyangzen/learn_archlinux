# Research: sources/desktop/plasma-workspace/po/nl/docs/klipper/index.docbook

Source group: `group-012929-f9767fe2631e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nl/docs/klipper/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook user manual for Klipper (Plasma clipboard manager), covering usage, actions, clipboard/selection behavior, preferences, shortcuts, and credits.
- Serves as localized end-user documentation for KDE help systems, not runtime application logic.

**Important symbols/configuration**
- DocBook setup:
  - `<!DOCTYPE book ... kdedbx45.dtd>` (KDE DocBook variant).
  - Language control via entity include: `% Dutch "INCLUDE"`.
  - Book metadata: `<date>2022-05-05</date>`, `<releaseinfo>Plasma 5.25</releaseinfo>`.
- Core structural IDs used for cross-links/navigation:
  - Chapters: `introduction`, `using-klipper`, `preferences`, `credits`.
  - Key sections: `actions`, `clipboard-modes`, `shortcuts-page`, etc.
- UI/options documented (must stay aligned with app UI labels):
  - Clipboard sync: `Selectie en klembord`.
  - History behavior: `Klembordgeschiedenis`, `Aantal items`, text/non-text selection policies.
  - Action menu controls: timeout, rerun actions from history, trim whitespace, include MIME actions.
- Action command templating:
  - `%s` = clipboard content, `%0`..`%9` = regex capture groups.
  - Regex engine explicitly documented as Qt `QRegularExpression` (PCRE-based).
- Shortcut behavior documented:
  - Toggle actions: `Ctrl+Alt+X`.
  - Repeat last action: `Ctrl+Alt+R`.

**Dependencies**
- KDE DocBook entity ecosystem (`&klipper;`, `&plasma;`, `&FDLNotice;`, translator entities, etc.).
- External references in text: KDE Bugzilla, Qt regex docs, maintainer contact URL.
- Image assets referenced: `screenshot.png`, `klipper-widget.png`.

**Integration role**
- Part of localized documentation tree under `po/nl/docs/...`; consumed by KDE documentation/help packaging.
- Cross-reference integrity depends on stable `id`/`linkend` values and entity definitions shared in KDE docs infrastructure.

**Risks**
- Translation drift vs current UI/behavior (labels, options, shortcut defaults) can mislead users.
- External links use `http` in places and may rot/change.
- Technical inaccuracies or typos in localized explanatory text (e.g., command/regex placeholders) can cause user misconfiguration.
- If referenced screenshots/entities are missing in build context, doc rendering/package checks may fail.

**Study notes**
- Treat this as localization/documentation maintenance surface: validate terminology consistency with current Plasma UI.
- When updating, preserve structural IDs/entities to avoid breaking cross-links and generated index/help navigation.
- Good candidate for doc QA checks: link validation, screenshot presence, and option-name parity with current Klipper settings dialogs.

