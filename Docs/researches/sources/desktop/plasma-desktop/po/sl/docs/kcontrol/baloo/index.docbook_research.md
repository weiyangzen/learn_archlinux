# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/baloo/index.docbook

Source group: `group-012263-ec323071dd19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/baloo/index.docbook`

- **Purpose**
  - Slovenian DocBook help page for Plasma System Settings module “File Search” (`baloo`), explaining how users configure Baloo indexing behavior (enable/disable, content indexing, hidden files, folder-specific rules).

- **Important symbols / configuration exposed**
  - XML/DocBook root: `<article id="baloo" lang="&language;">`.
  - Localization/document metadata: translator credit, date `30.01.2023`, release `Plasma 5.27`, Slovenian keywords.
  - User-facing options documented:
    - `Omogoči Iskanje Datotek` (enable file search).
    - `Indeksiraj tudi vsebino datotek` (index file contents).
    - `Indeksiraj skrite datoteke in mape` (include hidden files/folders).
    - Folder policy UI under `Konfiguracija specifične mape` with indexed/non-indexed toggles.
    - Add/remove filters via `Začetek indeksiranja mape...` / `Zaključek indeksiranja mape...`.
  - Behavioral defaults described:
    - `$HOME` indexed by default.
    - Removable media not indexed by default.
    - Dot-prefixed names treated as hidden.

- **Dependencies**
  - KDE DocBook toolchain and DTD: `dtd/kdedbx45.dtd`.
  - Entity-based localization infrastructure (`% Slovenian`, `&language;`, KDE entities like `&systemsettings;`, `&krunner;`, `&dolphin;`).
  - External reference link: `https://community.kde.org/Baloo/Configuration`.

- **Integration role**
  - Part of `po/sl` localized documentation for Plasma Desktop; this file provides in-app/user-manual guidance for the Baloo KCM (KControl module) and aligns UX labels with Slovenian UI text.

- **Risks**
  - **Translation/UI drift**: labels may diverge from current UI wording if upstream strings changed after Plasma 5.27.
  - **Behavior drift**: documented defaults could become outdated if Baloo/KCM logic changes.
  - **Link rot**: community wiki URL may change or become stale.
  - **Entity/DTD fragility**: broken entities or DTD mismatch can fail doc build/render.

- **Study notes**
  - Cross-check against current English source doc to detect semantic drift, not just string drift.
  - Verify Slovenian label consistency with actual KCM UI strings in the same release branch.
  - Treat this as user-facing policy documentation, not implementation logic; use source code/docs elsewhere for runtime behavior guarantees.

