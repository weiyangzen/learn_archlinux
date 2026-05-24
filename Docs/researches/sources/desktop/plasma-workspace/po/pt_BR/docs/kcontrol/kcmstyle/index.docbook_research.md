# Research: sources/desktop/plasma-workspace/po/pt_BR/docs/kcontrol/kcmstyle/index.docbook

Source group: `group-012964-50620b974ef6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt_BR/docs/kcontrol/kcmstyle/index.docbook`

### Purpose
Brazilian Portuguese DocBook page for KDE System Settings module **“Estilo dos aplicativos”** (`kcmstyle`). It explains user-facing behavior of Plasma widget style selection and related UI settings (icons, toolbar labels, GTK style bridge).

### Important symbols / configuration
- Doc metadata:
  - `<article id="kcmstyle" lang="&language;">`
  - `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- Localization/entity setup:
  - `<!ENTITY % Brazilian-Portuguese "INCLUDE">`
  - Uses shared entities like `&plasma;`, `&kde;`, author entities (`&Mike.McBride;`), so build depends on KDE doc entity catalogs.
- Key UI labels/options documented:
  - `Estilo dos Aplicativos` grid with style previews.
  - `Configurar estilo...` per-style configuration entry.
  - `Configurar ícones e barras de ferramentas` global icon/toolbar behavior.
  - Options for icon visibility in buttons/menus and toolbar text placement (`Nenhum`, `Somente texto`, `Ao lado dos ícones`, `Abaixo do ícone`).
  - GTK bridge button: `Configurar estilo de aplicativo GNOME/GTK...` + install/get themes.
- Cross-doc link:
  - `help:/kcontrol/colors/index.html` for color settings.

### Dependencies
- KDE DocBook DTD variant: `dtd/kdedbx45.dtd`.
- KDE help/documentation toolchain that resolves entities and `help:/` URLs.
- Runtime concepts referenced from Plasma/KCMStyle and GTK theming integration, though this file is documentation-only.

### Integration role
- Part of `po/pt_BR/docs`, so it is a translated documentation artifact, not executable code.
- Serves Help Center/System Settings docs for Portuguese-speaking users.
- Must stay semantically aligned with upstream English source and actual UI strings/features.

### Risks
- **Documentation drift**: options/features described may no longer match current Plasma UI if module changed post-5.20.
- **Localization consistency**: translated labels must match in-product strings; mismatches reduce discoverability.
- **Entity/link fragility**: unresolved entities or stale `help:/` targets can break rendered docs.

### Study notes
- Treat this as a **user help contract** for KCMStyle behavior in Plasma 5.20.
- When researching behavior changes, compare:
  1. Current KCMStyle UI/options,
  2. Upstream English docbook source,
  3. This pt_BR translation for outdated terms/removed settings.
- Good candidate for l10n QA checks: label parity, link validity, and GTK integration wording.

