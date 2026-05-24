# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/solid-actions/index.docbook

Source group: `group-012222-cac1ff6a1751`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/solid-actions/index.docbook`

**Purpose**
- Brazilian Portuguese DocBook documentation for KDE Plasma System Settings module **“Ações dos dispositivos”** (Solid device actions).
- Explains end-user workflow for managing actions triggered when new hardware/devices are connected.

**Important symbols / configuration**
- Doc metadata:
  - `<article id="solid-actions" lang="&language;">`
  - `<date>10/12/2018</date>`
  - `<releaseinfo>&plasma; 5.14</releaseinfo>`
- Localization/entity setup:
  - DTD: `kdedbx45.dtd`
  - Entities: `% Brazilian-Portuguese "INCLUDE"`, `% addindex "IGNORE"`
- Main structural IDs used for cross-reference/navigation:
  - `kcm_solid_actions`, `icons-intro`, `add-action`, `edit-action`, `edit-parameter`
- UI semantics documented:
  - Buttons: `Adicionar`, `Editar`, `Descartar / Não pode ser excluído / Remover`, `Limpar o Parâmetro`, `Salvar as alterações do parâmetro`
  - Parameter logic types: property match, conjunction, disjunction, device-interface match
  - Value evaluator options: `Igual a`, `Contém`
- Screenshot assets referenced:
  - `main.png`, `add-action.png`, `edit-action.png`

**Dependencies**
- KDE DocBook toolchain and KDE-specific DTD/entities.
- Shared entity definitions for placeholders/macros like `&plasma;`, `&language;`, `&Anne-Marie.Mahfouf;`.
- Localized image assets must exist at referenced relative paths for complete rendered docs.

**Integration role**
- Part of Plasma’s `pt_BR` documentation set under `po/.../docs/kcontrol/...`.
- Serves as localized help content for KCM Solid Actions UI, aligning user guidance with module capabilities and conditional-action model.

**Risks**
- Version drift: text is tied to Plasma **5.14** and may not match newer UI labels/behavior.
- Terminology consistency risk across pt_BR docs (e.g., “Salvar” vs “Gravar”, capitalization variants).
- Asset/link risk if screenshot filenames or section IDs change.
- Translation quality/usability risk from long/complex button label explanation (`Descartar / Não pode ser excluído / Remover`) that may confuse if UI wording changed upstream.

**Study notes**
- This file documents behavior, not implementation; useful for understanding expected UX and condition-tree semantics.
- For source-level behavior validation, pair with Solid Actions KCM code and English upstream docs to confirm current logic and labels.
- Good anchor points for mapping UX-to-code are the condition types and evaluator options described in `edit-parameter`.

