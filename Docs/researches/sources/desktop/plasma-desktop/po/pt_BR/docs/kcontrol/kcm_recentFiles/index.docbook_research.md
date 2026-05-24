# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/kcm_recentFiles/index.docbook

Source group: `group-012213-d22a7814dad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/kcm_recentFiles/index.docbook`

### Purpose
Portuguese (Brazil) DocBook documentation page for the Plasma System Settings module **Recent Files** (`kcm_recentFiles`). It explains user-facing privacy/history controls (retention period, clear-history ranges, app-specific tracking).

### Important symbols / configuration
- Doc type: KDE DocBook XML 4.5 variant (`kdedbx45.dtd`).
- Language setup via entity toggle:
  - `<!ENTITY % Brazilian-Portuguese "INCLUDE">` (comment says language is changed here).
- Article metadata:
  - `id="kcm_recentFiles"`
  - `lang="&language;"`
  - `date: 30/11/2023`
  - `releaseinfo: Plasma 6.0`
- UI labels documented (localized): `Manter histórico`, `Limpar histórico`, `Para todos os aplicativos`, `Não lembrar`, `Apenas para aplicativos específicos`, `Excluir aplicativos que não estão na lista`.
- Uses standard KDE/DocBook inline UI tags: `guilabel`, `guibutton`, `guimenuitem`.

### Dependencies
- KDE DocBook toolchain and DTD (`dtd/kdedbx45.dtd`).
- Shared entity resolution for `&language;` and `&plasma;`.
- Plasma docs build/localization pipeline under `po/pt_BR/docs/...`.

### Integration role
Serves as localized help content tied to the Recent Files KCM in Plasma 6 documentation. It bridges UI behavior and user privacy controls for Brazilian Portuguese users.

### Risks
- **Localization drift**: UI strings may diverge from actual KCM labels after upstream UI changes.
- **Behavior drift**: documented clear-history options/time windows may become outdated if module logic changes.
- **Entity/build fragility**: incorrect entity configuration can break language selection or rendering.
- **Translation consistency**: mixed terminology across modules can reduce usability.

### Study notes
- Treat this as a **localized doc artifact**, not implementation logic.
- For validation, compare labels/options against the current KCM UI and source strings.
- Check other locale versions or upstream English doc when auditing meaning changes.

