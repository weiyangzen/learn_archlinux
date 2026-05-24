# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/solid-actions/index.docbook

Source group: `group-012275-47f74d16d9aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/solid-actions/index.docbook`

**Purpose**
- Slovenian DocBook user documentation for KDE Plasma’s “Device Actions” (`solid-actions`) System Settings module.
- Explains how users manage actions triggered when new hardware/devices are connected.

**Important Symbols / Configuration**
- DocBook root and metadata:
  - `<article id="solid-actions" lang="&language;">`
  - DTD: `kdedbx45.dtd` with entities `%Slovenian` and `%addindex`.
  - `<date>10.12.2018</date>`, `<releaseinfo>&plasma; 5.14</releaseinfo>`.
- Main section IDs that likely anchor help navigation:
  - `kcm_solid_actions`, `icons-intro`, `add-action`, `edit-action`, `edit-parameter`.
- UI vocabulary captured for translation/docs:
  - Buttons: `Dodaj`, `Uredi`, `Odstrani / Ni mogoče izbrisati / Odstrani`, `Ponastavi parameter`, `Shrani spremembe parametrov`.
  - Parameter types: property match, conjunction/disjunction, device interface match.
  - Value evaluators: `Enako` (equals), `Vsebuje` (contains).
- Screenshot assets referenced:
  - `main.png`, `add-action.png`, `edit-action.png`.

**Dependencies**
- KDE DocBook toolchain and DTD (`kdedbx45.dtd`).
- Shared entities/macros such as `&plasma;`, `&language;`, `&Anne-Marie.Mahfouf;`.
- Image files must exist at expected relative paths for complete rendered docs.

**Integration Role**
- Acts as localized help content for the Plasma control module handling Solid device actions.
- Connects UI behavior (add/edit/remove actions, parameter logic) to end-user guidance in Slovenian.
- Section IDs and terminology likely need to stay aligned with KCM UI labels and capabilities.

**Risks**
- Terminology drift: UI labels or behavior may have changed since Plasma 5.14, making instructions outdated.
- Asset drift: missing/renamed screenshots would degrade rendered documentation quality.
- Logic misunderstanding risk in translation-sensitive areas (AND/OR condition semantics, evaluator behavior).
- Minor text inconsistencies suggest possible translation quality issues in some sentences.

**Study Notes**
- If researching behavior, cross-check with current Solid Actions KCM implementation and newer docs to detect feature/UI changes post-5.14.
- Treat this file as user-facing localization/reference text, not executable configuration.

