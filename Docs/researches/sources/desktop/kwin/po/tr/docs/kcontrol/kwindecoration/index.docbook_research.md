# Research: sources/desktop/kwin/po/tr/docs/kcontrol/kwindecoration/index.docbook

Source group: `group-011197-994471618f0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/tr/docs/kcontrol/kwindecoration/index.docbook`

**Purpose**
- Turkish DocBook help page for KDE System Settings module `kwindecoration` (window decorations in KWin).
- Explains user-facing configuration areas: decoration style selection, per-style options, and titlebar button layout/behavior.

**Important symbols / configuration**
- Document identity and locale:
  - `<article id="kwindecoration" lang="&language;">`
  - Turkish entity toggle in DOCTYPE block (`<!ENTITY % Turkish "INCLUDE">`).
- Metadata:
  - `<date>2021‒04‒09</date>`
  - `<releaseinfo>Plasma 5.21</releaseinfo>`
  - Turkish keyword set for search/indexing (`kwin`, `pencere`, `tema`, etc.).
- Structural sections:
  - `sect1 id="window-deco"` main topic.
  - Subsections: `Pencere Dekorasyonları`, `Dekorasyonlar`, `Başlık Çubuğu Düğmeleri`.
- UI labels/options documented:
  - `Yeni Pencere Dekorasyonları Al`
  - `Pencereye Özgü Geçersiz Kılmalar`
  - `Pencere kenarlığı boyutu`
  - `Pencere menüsü düğmesine çift tıklayarak pencereleri kapat`
  - `Başlık çubuğu düğmesi araç ipuçlarını göster`

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd`.
- KDE docbook entity set (author/mail/systemsettings entities like `&Rik.Hemsley;`, `&systemsettings;`, `&eg;`).
- Referenced media assets: `main.png`, `configure.png`, `decoration.png`, `button.png`.
- Cross-doc link: `help:/kcontrol/windowspecific` (Window Rules module docs).
- External tutorial link: `https://develop.kde.org/docs/plasma/aurorae/`.

**Integration role**
- Locale-specific documentation node in KWin/KCM docs tree (`po/tr/.../kwindecoration`).
- Likely shown via KDE Help/KHelpCenter and context help from System Settings.
- Bridges UI controls to user guidance, including accessibility-oriented border-size explanation.

**Risks**
- Version drift: content is tied to Plasma 5.21; UI labels/options may diverge in newer Plasma versions.
- Translation drift risk if upstream English source changes and Turkish file is not synced.
- Asset/link fragility: missing screenshots or changed help URI would degrade doc quality.
- Terminology consistency risk (`biçem`, `dekorasyon`, `kenarlık`) across related Turkish KDE docs.

**Study notes**
- Verify this file against current upstream English source to identify outdated UI text.
- Validate all screenshot references exist in the same doc resource package.
- Check that `help:/kcontrol/windowspecific` still resolves in current KDE docs routing.
- If modernizing, prioritize updating release metadata and any option labels that changed in Plasma 6-era UI.

