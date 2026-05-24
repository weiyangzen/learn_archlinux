# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/splashscreen/index.docbook

Source group: `group-012350-60b4036a42da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/splashscreen/index.docbook`

### Purpose
Turkish localized DocBook help page for the Plasma **Splash Screen** System Settings module. It explains selecting, previewing, and downloading splash themes.

### Important symbols / configuration
- `article id="splashscreen"`: stable document/topic identifier.
- `lang="&language;"` with entity toggles:
  - `<!ENTITY % Turkish "INCLUDE">`
  - `<!ENTITY % addindex "IGNORE">`
- DocBook DTD binding: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` via `dtd/kdedbx45.dtd`.
- Metadata:
  - `<date>2021‒04‒08</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Keywords (`KDE`, `sistem ayarları`, `açılış ekranı`, `tema`).
- KDE doc entities/macros used:
  - `&Anne-Marie.Mahfouf.mail;`
  - `&systemsettings;`
- UI strings documented: `Açılış Ekranını Önizle`, `Yeni Al…`, `Kur`, `Uygula`.
- External source link for downloads: `https://store.kde.org`.
- Referenced screenshots:
  - `splash-main.png`
  - `get-new-theme.png`

### Dependencies
- KDE DocBook toolchain and entity catalogs (for `&language;`, `&systemsettings;`, author mail entity).
- Local image assets referenced by `fileref`.
- KDE Store availability/network access for the “Yeni Al…” flow described.

### Integration role
Lives under `po/tr/docs/...`, so it functions as localized end-user documentation in the Turkish help set for Plasma Desktop configuration modules.

### Risks
- **Version drift**: text targets Plasma 5.20; UI/labels/flows may differ in later Plasma versions.
- **External dependency drift**: store URL/service behavior can change.
- **Localization quality**: visible typo-like string (`Açıllış`) suggests possible translation/editorial inconsistencies.
- **Asset coupling**: missing/renamed PNG files would break screenshots in rendered help.

### Study notes
- Compare against the current upstream English source to detect behavioral/UI drift.
- Validate entity resolution in the build pipeline (especially `&systemsettings;` and language entity setup).
- Check screenshot relevance against current module UI before publishing updated docs.

