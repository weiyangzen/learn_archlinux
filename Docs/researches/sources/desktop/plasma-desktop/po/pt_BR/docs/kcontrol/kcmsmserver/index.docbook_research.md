# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012216-c6c9897ca5a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/kcmsmserver/index.docbook`

**Purpose**
- Brazilian Portuguese (`pt_BR`) DocBook article for KDE Plasma’s Session Management KCM (`kcmsmserver`) help page.
- Documents user-facing behavior for session restore, logout confirmation, and firmware reboot-to-setup option in System Settings.

**Important symbols / configuration**
- Doc identity: `<article id="kcmsmserver" lang="&language;">`.
- Localization switch via entity include: `<!ENTITY % Brazilian-Portuguese "INCLUDE">`.
- Metadata anchors: date `30/01/2023`, release `Plasma 5.27`, translator credit.
- Main configurable UX items described:
  - Logout confirmation toggle.
  - Startup restore modes:
    1. Restore from last logout.
    2. Restore manually saved session (`Salvar sessão` in launcher/search).
    3. Start with empty session.
  - Exclusion list syntax for apps not restored (`:` or `,` separators; examples `xterm:konsole` / `xterm,konsole`).
  - One-shot firmware action: reboot into UEFI setup on next restart.

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd` and entity resolution from KDE docs toolchain.
- Shared KDE entities/macros such as `&systemsettings;`, `&plasma;`, `&language;`, author entities.
- Tied to upstream KCM behavior and Plasma UI strings.

**Integration role**
- Part of localized help content shipped with `plasma-desktop` docs.
- Serves as user documentation layer for KCM options; must stay aligned with actual UI labels and runtime behavior in Plasma 5.27+.

**Risks**
- Translation/UI drift: labels or flows may change in newer Plasma versions, making help text stale.
- Feature availability mismatch: firmware/UEFI option may depend on platform support, but text is generic.
- Terminology consistency risk across pt_BR docs (`sessão`, logout verbs, launcher naming).

**Study notes**
- Cross-check against source-language `kcmsmserver` DocBook for semantic parity before editing.
- Validate that documented option names exactly match current pt_BR UI strings in System Settings.
- If updating for Plasma 6+, re-verify restore-session workflow and placement/wording of “Salvar sessão”.

