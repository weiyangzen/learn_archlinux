# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/baloo/index.docbook

Source group: `group-012335-958ae26a5171`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/baloo/index.docbook`

### Purpose
Turkish DocBook help page for KDE Plasma’s **File Search** (`baloo`) System Settings module. It explains what Baloo indexing does, how to enable/disable it, and how users configure indexed folders and content scope.

### Important symbols / configuration
- Document metadata:
  - `<article id="baloo" ...>`
  - `<date>2023-01-30</date>`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
- Localization/DocBook entities:
  - Turkish language entity inclusion (`<!ENTITY % Turkish "INCLUDE">`)
  - KDE entity references such as `&systemsettings;`, `&krunner;`, `&dolphin;`, `&kde;`, `&plasma;`
- User-facing options described:
  - `Dosya Arama’yı etkinleştir` (enable file search)
  - `Ayrıca dosya içeriğini indeksle` (index file contents)
  - `Gizli dosyaları ve klasörleri indeksle` (include hidden files/dirs)
  - Folder-level include/exclude state (`İndekslenmiş` / `İndekslenmemiş`)
  - Add/remove indexed folders buttons
- Default behavior documented:
  - Only `$HOME` indexed by default
  - Removable media excluded by default
  - Dot-prefixed names treated as hidden

### Dependencies
- KDE DocBook toolchain/DTD:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
- KDE docs entity catalogs for UI/app placeholders and localization substitution.
- External reference link:
  - `https://community.kde.org/Baloo/Configuration`

### Integration role
- Part of `po/tr` localized documentation set for Plasma Desktop.
- Provides in-app/user-manual guidance aligned with the Baloo KCM (System Settings module), helping Turkish-speaking users configure indexing behavior that affects KRunner, Dolphin, and search integrations.

### Risks
- **Potential drift**: UI labels/options may change over Plasma releases; this file is tagged Plasma 5.27.
- **Link rot / external dependency**: community wiki URL may change or become stale.
- **Translation consistency risk**: terminology must stay aligned with current Turkish UI strings to avoid user confusion.
- Minor textual quality issue visible in snippet (`sürüclere` typo likely intended as `sürücülere`).

### Study notes
- This is descriptive documentation only; no executable logic.
- Useful for mapping Baloo feature flags and defaults from UX perspective before inspecting code/config backends.
- If doing cross-locale/source research, compare this file against upstream English docbook to detect semantic translation gaps.

