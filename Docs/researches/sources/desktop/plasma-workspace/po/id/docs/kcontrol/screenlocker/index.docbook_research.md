# Research: sources/desktop/plasma-workspace/po/id/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012849-96728e09919c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/id/docs/kcontrol/screenlocker/index.docbook`

**Purpose**
- Indonesian DocBook user documentation for KDE Plasma Screen Locker settings (`Penguncian Layar`).
- Explains user-facing behavior: auto-lock timeout, password requirement timing, manual lock shortcut, lock-on-resume, and lock-screen wallpaper options.

**Important symbols / configuration**
- DocBook root: `<article id="screenlocker" lang="&language;">`.
- Language gating via internal entity block:
  - `<!ENTITY % Indonesian "INCLUDE">` (translation inclusion switch).
- Metadata:
  - `<date>19-09-2016</date>`, `<releaseinfo>Plasma 5.8</releaseinfo>`.
- UI labels captured as translatable guidance:
  - `Kunci layar secara otomatis setelah`
  - `Memerlukan sandi setelah penguncian`
  - `Kunci layar saat melanjutkan`
  - `Wallpaper`, `Warna Polos`
- Shortcut documentation:
  - `<keycombo>&Ctrl;&Alt;<keycap>L</keycap></keycombo>`.

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd` (KDE DocBook XML V4.5 variant).
- Shared KDE entity sets (e.g., `&Mike.McBride;`, `&Ctrl;`, `&Alt;`, `&language;`) resolved from external entity definitions/tooling in KDE docs build chain.
- Tied to Plasma/System Settings UI terminology for screen locker module.

**Integration role**
- Part of localized help docs under `po/id/docs/...`; integrates into KDE help/documentation packaging for Indonesian users.
- Serves as functional UX documentation counterpart to actual screen locker implementation and settings module.

**Risks / maintenance concerns**
- Potential staleness: content targets Plasma 5.8 (dated 2016); current UI/behavior may differ.
- Inline comment flags architectural drift:
  - `FIXME code in workspace/kscreenlocker - docbook in workspace/plasma-desktop`.
- Possible translation quality issues/typos (e.g., “menambahakan”, “akivitas”) may reduce clarity.
- If UI labels changed upstream, doc text may no longer match exact controls.

**Study notes**
- Treat this file as localization + UX contract text, not implementation logic.
- Cross-check against current screen locker module names/options when validating docs consistency.
- Useful anchor points for research: lock trigger timing, credential enforcement timing, resume-lock security, and wallpaper mode capabilities.

