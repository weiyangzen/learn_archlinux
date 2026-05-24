# Research: sources/desktop/plasma-workspace/po/pt/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012951-a55f961ce00e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/pt/docs/kcontrol/screenlocker/index.docbook`

**Purpose**
- Portuguese (`pt`) DocBook user documentation for KDE Plasma’s **Screen Locker** settings module.
- Explains end-user behavior and UI options: auto-lock delay, password prompt, manual lock (`Ctrl+Alt+L`), lock on resume, and lock-screen wallpaper choices.

**Important symbols / configuration**
- DocBook structure:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - `<article id="screenlocker" lang="&language;">`
- Localization/entity controls:
  - `<!ENTITY % Portuguese "INCLUDE">` (language toggle mechanism in this doc set).
- Metadata:
  - `<date>2016-09-19</date>`
  - `<releaseinfo>Plasma 5.8</releaseinfo>`
  - Translator credit for José Pires.
- Notable comments:
  - `FIXME` about code/docs location mismatch (`kscreenlocker` vs `plasma-desktop` docbook location).
  - Bug reference comment to KDE bug `317156`.
- UI labels documented (Portuguese strings), e.g.:
  - `Bloquear o ecrã automaticamente ao fim de`
  - `Pedir uma senha após o bloqueio`
  - `Bloquear o ecrã ao reactivar`
  - `Papel de Parede`, `Cor Simples`

**Dependencies**
- KDE DocBook toolchain and KDE DTD variant (`kdedbx45.dtd`).
- Entity definitions likely provided by shared KDE localization/doc infrastructure (`&language;`, author entities like `&Mike.McBride;`).
- Tied to Plasma System Settings UI text and behavior consistency.

**Integration role**
- Part of translated help docs under Plasma workspace localization tree (`po/pt/docs/...`).
- Acts as user-facing documentation for Screen Locker configuration, integrated into KDE help/manual systems.

**Risks / maintenance concerns**
- **Version staleness risk**: content explicitly targets Plasma 5.8 (2016), may diverge from current UI/features.
- **Doc-code drift risk**: explicit `FIXME` suggests known structural mismatch between code location and docs.
- **Terminology consistency risk**: Portuguese wording and labels may not match latest upstream UI strings.
- Minor quality issue: duplicate keyword entry `bloqueio do ecrã`.

**Study notes**
- If validating accuracy, compare documented options against current `kscreenlocker` settings pages and shortcuts.
- Track whether bug reference/comment is still relevant or obsolete.
- Useful artifact for localization QA and historical UI behavior baselining.

