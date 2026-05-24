# Research: sources/desktop/plasma-workspace/po/pt_BR/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012968-ee40befed1d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/pt_BR/docs/kcontrol/screenlocker/index.docbook`

**Purpose**
- Brazilian Portuguese (`pt_BR`) DocBook article for KDE Plasma System Settings screen locker documentation.
- Explains user-facing behavior: auto-lock timeout, lock-after-suspend, grace period without password, manual lock shortcut, and lock-screen appearance/background options.

**Important symbols / configuration**
- Root metadata:
  - `<article id="screenlocker" lang="&language;">`
  - `<date>02/07/2020</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- Localization/entity setup:
  - `<!ENTITY % Brazilian-Portuguese "INCLUDE">`
  - Uses shared DocBook entity language mechanism (`lang="&language;"`).
- UI labels captured as translatable docs text:
  - `Bloquear tela automaticamente`
  - `Após sair do modo de suspensão`
  - `Permitir desbloquear sem senha para`
  - `Atalho de teclado`
  - `Aparência`, `Configurar`, `Tipo de papel de parede`
- Default shortcut documented: `Ctrl+Alt+L`.

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd`.
- KDE documentation entity set (author entities like `&Mike.McBride;`).
- Plasma docs build/localization pipeline under `po/pt_BR/docs/...`.

**Integration role**
- Serves as localized help content for the Screen Locker KCM documentation.
- Binds UI concepts to translated terminology used in System Settings, helping user guidance and discoverability.
- Comment indicates cross-repo/code-doc linkage concern:
  - `FIXME code in plasma/kscreenlocker - docbook in plasma/plasma-workspace`.

**Risks**
- **Version drift**: content tagged for Plasma 5.20 may not match newer UI/behavior.
- **Code/doc split risk**: noted `FIXME` suggests maintenance friction between code location and doc location.
- **Terminology mismatch**: translated labels can go stale if upstream UI strings change.
- **Date ambiguity**: `02/07/2020` format may be interpreted differently across locales.

**Study notes**
- Treat this as translation/documentation source, not runtime logic.
- When auditing behavior, verify against current `kscreenlocker` implementation and KCM UI labels.
- Useful anchor points for diff-based doc maintenance: shortcut default, grace-period semantics, suspend-lock option, and wallpaper configuration flow.

