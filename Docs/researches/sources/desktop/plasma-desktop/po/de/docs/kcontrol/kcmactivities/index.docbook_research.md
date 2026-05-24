# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-011999-c43637b08927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/kcmactivities/index.docbook`

### Purpose
German DocBook help article for the KDE Plasma System Settings module **Activities** (`kcmactivities`). It documents what activities are and how to configure creation, switching behavior, and privacy/history tracking.

### Important symbols / configuration
- Document metadata:
  - `article id="kcmactivities"` and `lang="&language;"`
  - `date` = `2021-04-12`
  - `releaseinfo` = `Plasma 5.20`
  - Keywords: `KDE`, `Systemeinstellungen`, `Aktivität`
- DTD/entities:
  - Uses KDE DocBook variant DTD: `dtd/kdedbx45.dtd`
  - Local entity switches: `%German "INCLUDE"` and `%addindex "IGNORE"`
- Section anchors used for navigation:
  - `activities` (top section)
  - `activities-main` (`Aktivitäten` tab)
  - `activities-switching` (`Wechseln` tab)
  - `activities-privacy` (`Privatsphäre` tab)
- UI assets referenced:
  - `configure.png`
  - `edit-delete.png`
- Cross-doc dependency:
  - `help:/fundamentals/shortcuts.html` for KDE shortcuts documentation

### Dependencies
- KDE DocBook toolchain and entity definitions (`&language;`, `&plasma;`, `&kde;`)
- Localized UI terminology consistency with Plasma Activities KCM
- Referenced images must exist in the expected doc asset path

### Integration role
Acts as the **German localized user-facing manual page** for the Activities control module in Plasma desktop docs/help center. It maps directly to UI tabs and controls, so it supports discoverability and in-product help consistency.

### Risks / maintenance concerns
- **Version drift:** tagged for Plasma 5.20; UI/labels/behavior may differ in newer Plasma releases.
- **Localization drift:** translated button/label text can become inconsistent if upstream UI strings change.
- **Asset/link fragility:** missing `configure.png` / `edit-delete.png` or changed help URI would reduce doc quality.
- Minor language quality issues (typos/grammar) may exist, but functional meaning remains clear.

### Study notes
- This file is structured as a practical UI walkthrough rather than conceptual architecture.
- Most actionable content is around:
  - Per-activity metadata (icon/name/description)
  - Privacy toggle (“do not record usage”)
  - Shortcut assignment/removal
  - History retention and selective app tracking
- For source research, pair this with:
  - Upstream (non-translated) `kcmactivities` DocBook source
  - Current Plasma Activities KCM UI/string catalogs to validate label parity.

