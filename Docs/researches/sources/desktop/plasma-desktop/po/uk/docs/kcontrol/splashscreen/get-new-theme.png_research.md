# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/splashscreen/get-new-theme.png

Source group: `group-012375-1e6a18306fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/splashscreen/get-new-theme.png`

- **Purpose:** Screenshot asset for the Ukrainian splash-screen KCM docs, specifically the “Get New…” theme-install flow.
- **Important symbols/config:** PNG binary with standard chunks (`IHDR`, `PLTE`, `tRNS`, `IDAT`, `IEND`), using **indexed color** (palette-based; `color type 3` visible in header bytes).
- **Dependencies:** Referenced by DocBook via `fileref="get-new-theme.png"` in `index.docbook`.
- **Integration role:** Visual companion to the section explaining online theme discovery/install from KDE Store.
- **Risks:**  
  - Screenshot can drift from current UI behavior/layout.  
  - Binary-only review: no textual accessibility metadata inside image itself.  
  - If replaced, path/name changes will break DocBook rendering unless updated.
- **Study notes:** Keep filename stable and regenerate image only when UI/help text changes; verify rendered size/readability in generated help output.

---

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/splashscreen/index.docbook`

- **Purpose:** Ukrainian localized DocBook help page for KDE Plasma Splash Screen settings (`article id="splashscreen"`).
- **Important symbols/config:**  
  - DocBook doctype: `kdedbx45.dtd` (KDE DocBook variant).  
  - Entity switches: `% addindex "IGNORE"`, `% Ukrainian "INCLUDE"`, `lang="&language;"`.  
  - Metadata: author (Anne‑Marie Mahfouf), Ukrainian translator credit, date `8 квітня 2021 року`, release `Плазма 5.20`.  
  - UI markup uses `<guilabel>` / `<guibutton>` for actionable labels.  
  - Screenshots: `splash-main.png`, `get-new-theme.png`.  
  - External link: `https://store.kde.org`.
- **Dependencies:** KDE documentation toolchain (DocBook + KDE entities), sibling PNG assets, and external KDE Store URL.
- **Integration role:** Main localized user documentation for the Splash Screen KCM in System Settings.
- **Risks:**  
  - Version staleness (content tied to Plasma 5.20).  
  - UI label drift vs current Plasma builds/translations.  
  - External URL availability/redirect behavior.
- **Study notes:** When updating, keep semantic DocBook tags (not plain text), revalidate entity usage, and sync screenshots + button names with current UI strings.

---

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/splashscreen/splash-main.png`

- **Purpose:** Primary screenshot of the splash-screen configuration module UI in the Ukrainian docs.
- **Important symbols/config:** PNG binary with palette/transparency structure (`IHDR` + `PLTE` + `tRNS` + `IDAT`).
- **Dependencies:** Referenced by DocBook via `fileref="splash-main.png"` in the main screenshot block.
- **Integration role:** Anchors the introductory explanation of installed splash themes and preview behavior.
- **Risks:**  
  - Screenshot may not match modern Plasma UI or translated labels.  
  - Binary diff churn in VCS if frequently regenerated.
- **Study notes:** Treat as documentation-coupled artifact; update only alongside text changes and confirm final help rendering after rebuild.

