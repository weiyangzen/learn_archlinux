# Research: sources/desktop/plasma-desktop/po/nl/docs/knetattach/index.docbook

Source group: `group-012180-a3522f23e073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/knetattach/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook user manual for `knetattach` (KDE Network Folder Wizard), explaining how users add and access remote folders in Plasma/KDE.
- Acts as localized end-user documentation, not executable code.

**Important Symbols / Configuration**
- DocBook + KDE DTD setup:
  - `<!DOCTYPE book PUBLIC "-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN" ...>`
  - Entity wiring: `kappname`, `package`, `%Dutch`, `%addindex`.
- Document metadata:
  - `<date>2015-04-10</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>`.
  - Keywords include KDE/kdebase/knetattach/network-folder wizard terms.
- Core UX/content structure:
  - Chapters: introduction, usage, walkthrough, credits/license.
  - Supported connection types documented: WebDav, FTP, Samba (Windows shares), SSH.
  - Key user-facing fields described: `Naam`, `Gebruiker`, `Server`, `Poort`, `Map`, `Codering`, icon creation option, WebDav encryption option.
  - Access path emphasized: `remote:/` and Places > Network.
- Media dependencies referenced by name: `screenshot.png`, `screenshot1.png`, `screenshot2.png`, `screenshot3.png`, `screenshot4.png`.

**Dependencies**
- KDE DocBook toolchain/entities (`kdedbx45.dtd`, `&FDLNotice;`, `&underFDL;`, `&underGPL;`, translation/error-report entities).
- KDE app entities/macros (`&knetattach;`, `&konqueror;`, `&dolphin;`, etc.) from shared entity files.
- External image assets in the same doc set.

**Integration Role**
- Part of Plasma Desktop localization tree (`po/nl/docs/...`), contributing Dutch help documentation shipped with KDE docs/help center.
- Aligns product behavior with UI terminology for Dutch users, especially around network locations and wizard workflow.

**Risks / Maintenance Concerns**
- Potential staleness: metadata targets Plasma 5.3 (2015), while behavior/UI labels may have changed.
- Terminology consistency risk: mixed old/new KDE app context (comments mention KDE4-era changes, `kdebase` legacy package naming).
- Screenshot drift risk: referenced images may no longer match current UI.
- Minor textual quality issues in Dutch prose (typos/spacing) can reduce documentation polish.

**Study Notes**
- If updating, verify against current Dolphin/KIO/knetattach behavior first, especially:
  - whether all listed protocols/options still appear,
  - whether `remote:/` and Places navigation labels are unchanged.
- Cross-check shared entities and screenshot files before edits to avoid broken DocBook builds.
- Keep localization changes synchronized with upstream source-language doc structure to reduce divergence.

