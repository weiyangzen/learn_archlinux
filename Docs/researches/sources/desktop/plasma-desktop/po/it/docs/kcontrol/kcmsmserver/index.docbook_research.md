# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012117-f2e951e6de28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/kcmsmserver/index.docbook`

**Purpose**
- Italian DocBook documentation page for the KDE Plasma System Settings module `kcmsmserver` (Session Management).
- Explains end-user behavior for logout confirmation, session restore policy, excluded apps, and firmware/UEFI reboot entry.

**Important symbols / configuration**
- Root and metadata:
  - `<article id="kcmsmserver" lang="&language;">`
  - DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` via `dtd/kdedbx45.dtd`
  - Local entity toggles for language inclusion (`<!ENTITY % Italian "INCLUDE">`).
- Versioning/document state:
  - `<date>30/01/2023</date>`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
- Key section IDs (anchor targets):
  - `sessions`, `sessions-logoutscreen`, `sessions-restore`, `sessions-firmware`
- User-facing option text captured in translation:
  - Logout confirmation toggle.
  - Restore modes: last session / manually saved session / empty session.
  - Exclusion list syntax for apps using `:` or `,` (examples `xterm:konsole`, `xterm,konsole`).
  - One-shot reboot-to-firmware (UEFI setup) option.

**Dependencies**
- KDE DocBook toolchain and shared entities (`&systemsettings;`, `&plasma;`, `&language;`).
- Upstream English/source documentation structure (IDs and section schema must stay aligned).
- Plasma feature set as of 5.27 (text assumes corresponding UI options exist).

**Integration role**
- Acts as localized help content for KControl/System Settings docs in Italian (`po/it/...` path).
- Supports in-app/manual documentation consistency by mirroring module UI semantics and option naming.

**Risks**
- Translation drift vs. current Plasma UI labels can break user mapping.
- Feature drift risk: firmware/UEFI or manual save-session behavior may change in later Plasma versions.
- Terminology consistency risk across translators/maintainers (multiple translator credits).
- Minor wording quality issues (e.g., repeated phrasing/typos) may reduce clarity.

**Study notes**
- Verify whether Plasma 6+ kept identical option labels/flows; update `releaseinfo` and text together.
- Cross-check section IDs and entity references remain valid in build outputs.
- Confirm exclusion-list delimiter behavior (`:` and `,`) still matches actual parser behavior in `kcmsmserver`.
- Keep glossary consistency for “sessione”, “chiusura sessione”, “avviatore di applicazioni” across Italian KDE docs.

