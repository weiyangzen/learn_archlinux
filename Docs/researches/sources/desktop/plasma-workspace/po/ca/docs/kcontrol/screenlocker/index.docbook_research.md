# Research: sources/desktop/plasma-workspace/po/ca/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012738-1687d3fe5bfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ca/docs/kcontrol/screenlocker/index.docbook`

### Purpose
Catalan DocBook user documentation for KDE Plasma’s Screen Locker settings module (`screenlocker`), explaining how users configure auto-lock timing, wake lock behavior, passwordless grace period, shortcut, and lock-screen appearance.

### Important symbols / configuration
- Doc identity:
  - `<article id="screenlocker" ...>`
  - `<title>Bloqueig de la pantalla</title>`
  - `<date>2 de juliol de 2020</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Localization controls:
  - DTD entity block with `<!ENTITY % Catalan "INCLUDE">`
  - `lang="&language;"`
- Search/index metadata:
  - `<keywordset>` includes KDE/system settings/screen lock terms in Catalan.
- User-facing settings described in prose:
  - `Bloqueja automàticament la pantalla` (auto-lock)
  - inactivity minutes spinner
  - `Després de despertar-se` (lock after wake)
  - `Permet el desbloqueig sense contrasenya durant` (grace period)
  - keyboard shortcut field and default `Ctrl+Alt+L`
  - appearance config (`Configura`, wallpaper/background type options)

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd`
- KDE doc entity set (author/translator entities like `&Mike.McBride;`, `&traductor.Antoni.Bella;`)
- Plasma documentation toolchain that resolves `&language;` and localized entities.

### Integration role
- Lives under `po/ca/docs/...`, so it is part of localized documentation packaged with Plasma Workspace docs/help center.
- Acts as translator-maintained UX documentation aligned to the Screen Locker KCM behavior.
- Inline FIXME indicates split ownership/code location mismatch:
  - code in `plasma/kscreenlocker`
  - docbook in `plasma/plasma-workspace`

### Risks / maintenance concerns
- **Drift risk**: settings names/behavior may change in code while text remains at Plasma 5.20-era wording.
- **Cross-repo coupling**: FIXME suggests harder synchronized updates across modules.
- **Localization staleness**: Catalan strings can lag behind upstream English doc updates.
- **Entity/DTD fragility**: build failures possible if shared entities/DTD paths change.

### Study notes
- Verify current KCM UI labels and defaults against this doc (especially wake-lock, grace period, appearance options).
- Check whether `Ctrl+Alt+L` remains default in current Plasma versions.
- Compare with source English doc to identify untranslated or outdated sections.
- Track whether the FIXME has an associated issue/migration plan.

