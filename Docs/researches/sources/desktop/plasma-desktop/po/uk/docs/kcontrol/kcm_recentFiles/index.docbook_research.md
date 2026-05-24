# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/kcm_recentFiles/index.docbook

Source group: `group-012363-3c5bf9bca383`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/kcm_recentFiles/index.docbook`

### Purpose
Ukrainian DocBook help page for the Plasma System Settings module `kcm_recentFiles` (“Recent Files”). It documents user-facing privacy/history controls: retention duration, selective forgetting, and per-application tracking scope.

### Important symbols / configuration
- `article id="kcm_recentFiles"`: binds this help content to the Recent Files KCM documentation target.
- `lang="&language;"` with `<!ENTITY % Ukrainian "INCLUDE">`: locale gating via KDE DocBook entity setup.
- Metadata:
  - `<date>30 листопада 2023 року</date>`
  - `<releaseinfo>Плазма 6.0</releaseinfo>`
  - Keywords for KDE/System Settings/Recent Files.
- UI terms captured in translation:
  - `Зберігатиме журнал` (history retention)
  - `Спорожнити журнал` actions: forget last hour / last two hours / day / all
  - Scope modes: `Для всіх програм`, `Не запам'ятовувати`, `Лише для вказаних програм`
  - Additional toggle: do not remember apps outside listed set.

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd` (`-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`).
- KDE documentation build/localization toolchain that resolves entities like `&language;`.
- Functional dependency on corresponding KCM UI strings/behavior staying aligned with docs.

### Integration role
Acts as localized end-user documentation in the Plasma Desktop docs tree (`po/uk`), likely packaged into KDE Help and linked from System Settings help for the Recent Files module.

### Risks
- Translation drift vs upstream UI behavior (option labels or forget-range semantics may change).
- Apostrophe/quote variants and punctuation in localized strings could diverge from live UI labels, reducing discoverability.
- If entity/DTD conventions change, this file may fail validation/build.

### Study notes
- Compare against source (likely English) `kcm_recentFiles` DocBook to detect missing/changed options.
- Verify all named controls still exist in Plasma 6+ KCM UI.
- For future updates, keep metadata date/releaseinfo in sync with actual feature set changes.

