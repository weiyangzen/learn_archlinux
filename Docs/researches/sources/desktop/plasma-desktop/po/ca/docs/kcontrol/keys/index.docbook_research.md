# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/keys/index.docbook

Source group: `group-011970-83f2243aff19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/plasma-desktop/po/ca/docs/kcontrol/keys/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ca/docs/kcontrol/keys/index.docbook)

- **Purpose**
  - Catalan DocBook help article for Plasma keyboard shortcuts (`Dreceres`) in System Settings/KControl context.
  - Explains shortcut concepts and user workflows: standard shortcuts, global shortcuts, and editing bindings.

- **Important symbols / configuration**
  - DocBook setup: `<!DOCTYPE ... kdedbx45.dtd ...>` with KDE DocBook variant.
  - Entity toggles:
    - `% addindex "IGNORE"`
    - `% Catalan "INCLUDE"` (language switch note in comment).
  - Root metadata:
    - `<article id="keys" lang="&language;">`
    - `<date>25 de març de 2018</date>`
    - `<releaseinfo>Plasma 5.12</releaseinfo>`
  - Key section IDs useful for anchors/tooling:
    - `key-bindings`, `key-bindings-intro`, `key-bindings-use-globapp`
    - `key-bindings-standard`, `key-bindings-global`, `key-bindings-use-confkeys`
  - UI asset refs in global shortcuts section:
    - `list-add.png`, `remove.png`

- **Dependencies**
  - KDE XML entities/macros (examples: `&plasma;`, `&systemsettings;`, `&Ctrl;`, `&Meta;`, translator/author entities).
  - KDE DocBook DTD and entity catalog resolution.
  - Referenced PNG icons must exist in the documentation asset set.

- **Integration role**
  - Localized (`po/ca`) documentation source consumed by KDE docs/help build pipeline.
  - Provides Catalan user-facing help for keyboard shortcut KCM behavior and terminology.
  - Section IDs likely serve as stable anchors in generated help navigation.

- **Risks**
  - **Version drift:** content stamped `Plasma 5.12` may not match current Plasma UI/feature set.
  - **Terminology drift:** strings like “jumplist” and component labels can age quickly across releases.
  - **Build fragility:** unresolved entities or missing icon assets break rendering/build.
  - **Localization consistency:** Catalan phrasing may diverge from updated upstream English source if not resynced.

- **Study notes**
  - Treat this as translation-layer documentation, not executable logic.
  - For research mapping, preserve the section IDs and UI-label terms (`Dreceres estàndard`, `Dreceres globals`, `Omissió`, `Personalitza`).
  - If validating accuracy, diff against the corresponding upstream English DocBook source for the same module/version lineage.

