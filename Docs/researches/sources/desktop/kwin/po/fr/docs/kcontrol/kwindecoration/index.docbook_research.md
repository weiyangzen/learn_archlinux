# Research: sources/desktop/kwin/po/fr/docs/kcontrol/kwindecoration/index.docbook

Source group: `group-011014-5814aab36456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/fr/docs/kcontrol/kwindecoration/index.docbook`

**Purpose**
- French DocBook article for the KWin “Window Decorations” System Settings module.
- Explains user-facing configuration for decoration themes, per-theme options, and titlebar button layout.

**Important symbols / configuration**
- Root/article metadata: `article id="kwindecoration"`, `lang="&language;"`, `<date>09-04-2021</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
- Localization/entity wiring: DocBook doctype with `kdedbx45.dtd`, `%French "INCLUDE"`, translator entities in `<authorgroup>`.
- Main section IDs/titles: `sect1 id="window-deco"` and three `sect2` blocks (“Décorations des fenêtres”, “Décorations”, “Boutons de barre de titre”).
- UI option labels documented here include:
  - “Obtenir de nouvelles décorations de fenêtres”
  - “Prédominance des paramètres spécifiques de fenêtres”
  - “Fermer les fenêtre par un double-clic sur le bouton de menu”
  - “Afficher les infobulles pour les boutons de la barre de titre”
- Media references: `main.png`, `configure.png`, `decoration.png`, `button.png`.

**Dependencies**
- KDE DocBook toolchain and shared entity definitions (`&language;`, author/translator entities, `&systemsettings;`, `&pex;`).
- Local image assets referenced by `fileref`.
- Cross-doc link: `help:/kcontrol/windowspecific` (Window Rules module docs).
- External link: KDE Aurorae tutorial (`develop.kde.org`).

**Integration role**
- Serves as localized help content surfaced from KDE help/system settings docs for KWin decoration configuration.
- Connects this page to related configuration docs (Window Rules) and developer extension guidance (Aurorae).

**Risks**
- Version drift: content tied to Plasma 5.21 may not match newer UI behavior/options.
- Link fragility: `help:/...` routing and external tutorial URL can break or move.
- Asset coupling: missing/renamed PNGs will degrade rendered documentation.
- Translation quality consistency issues (minor wording/grammar irregularities) may affect clarity.

**Study notes**
- Functional scope is user configuration, not implementation internals.
- Accessibility is explicitly documented (large borders for low vision/motor impairments), which may be a key policy/documentation requirement.
- Distinguishes global decoration settings from per-window overrides and points users to the dedicated Window Rules module for finer control.

