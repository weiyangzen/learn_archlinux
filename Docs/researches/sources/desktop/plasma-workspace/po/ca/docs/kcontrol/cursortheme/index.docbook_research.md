# Research: sources/desktop/plasma-workspace/po/ca/docs/kcontrol/cursortheme/index.docbook

Source group: `group-012729-385a7c1ad6fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ca/docs/kcontrol/cursortheme/index.docbook`

**Purpose**
- Catalan DocBook user documentation for KDE System Settings module “Tema de cursor” (mouse cursor theme).
- Explains two main capabilities: selecting/installing/removing cursor themes, and configuring launch feedback animations.

**Important symbols / configuration**
- Root metadata: `<article id="cursortheme" lang="&language;">`, date `29 de gener de 2023`, release `Plasma 5.27`.
- Section IDs define structure and cross-reference anchors: `cursorthemes`, `cursorthememanagement`, `cursorsize`, `lauchfeedback`.
- UI labels captured via `<guilabel>` reflect expected control names: `Aplica`, `Obtén cursors nous...`, `Instal·la des d'un fitxer...`, `Mida`, `Configura les reaccions de llançament...`, `Atura l'animació després de:`, `Habilita l'animació`.
- External/help links: KDE UserBase cursor-theme creation page, and internal help link `help:/plasma-desktop/panel.html`.
- Screenshot assets referenced: `main.png`, `get-new-stuff.png`, `cursor-size.png`, `launch-feedback.png`.

**Dependencies**
- Doc format dependency: KDE DocBook variant DTD `dtd/kdedbx45.dtd`.
- Entity dependency: language/entity sets (`&language;`, translator/author entities like `&Mike.McBride;`, `&traductor.Antoni.Bella;`) must be defined in shared entity files.
- Runtime doc integration assumes KDE help/documentation tooling resolves `help:/` URIs and bundled images.

**Integration role**
- Localized end-user documentation for Plasma Workspace’s cursor-theme KCM in System Settings.
- Acts as UI behavior contract for translators, doc maintainers, and support workflows (what options exist, how they should behave from user perspective).

**Risks / maintenance concerns**
- Possible anchor typo: `id="lauchfeedback"` (missing `n` in “launch”) may reduce consistency/searchability.
- Version drift risk: content targets Plasma 5.27; UI labels/flows may diverge in later Plasma releases.
- Link rot risk for external URL and internal `help:/` target if moved/renamed.
- Explicit note that features may be unavailable on some systems implies platform-dependent behavior not fully documented here.

**Study notes**
- Document is organized as task-oriented user guidance, not implementation detail.
- Useful extraction points for research mapping: theme lifecycle (apply/remove/get-new/install-file), size support variability, dual launch-feedback channels (cursor overlay + taskbar animation), timeout default (5s).

