# Research: sources/desktop/plasma-desktop/po/tr/docs/knetattach/index.docbook

Source group: `group-012353-b8d8d4b91f19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/knetattach/index.docbook`

**Purpose**
- Turkish (`tr`) DocBook handbook for `knetattach` (Network Folder Wizard) in KDE/Plasma docs.
- Describes how users add remote folders (WebDAV, FTP, Samba, SSH) and access them via `remote:/` in Dolphin/Konqueror.

**Important Symbols / Configuration**
- DocBook/KDE declarations:
  - `<!DOCTYPE book ... "dtd/kdedbx45.dtd">`
  - Entities: `kappname=&knetattach;`, `package="kdebase"`, `%Turkish="INCLUDE"`, `%addindex="IGNORE"`.
- Metadata:
  - `<book id="knetattach" lang="&language;">`
  - Release marker: `Plasma 5.3`
  - Date: `2015‒04‒10`
- Structure:
  - Chapters: `introduction`, `using-knetattach`, `knetattach-walkthrough`, `credits`.
  - UI field documentation includes `Ad`, `Kullanıcı`, `Sunucu`, `Kapı`, `Klasör`, `Kodlama`, icon creation toggle, WebDAV encryption toggle.
- Behavioral doc details:
  - `remote:/` virtual folder flow.
  - Protocol-specific constraint notes (for example, no port field for Samba; encryption only for WebDAV).

**Dependencies**
- KDE DocBook toolchain and shared entity sets (`general.entities`, language `user.entities` implied by comments).
- External entity references/macros such as `&kde;`, `&konqueror;`, `&dolphin;`, `&FTP;`, `&Samba;`, `&FDLNotice;`, `&underFDL;`, `&underGPL;`.
- Image assets referenced by filename: `screenshot.png`, `screenshot1.png`, `screenshot2.png`, `screenshot3.png`, `screenshot4.png`.

**Integration Role**
- Part of localization tree under `po/tr/docs`, supplying Turkish end-user help content for the KNetAttach component.
- Feeds generated KDE help documentation, aligning UI labels and usage guidance for Turkish users.

**Risks**
- Content staleness risk: metadata/comments indicate older KDE/Plasma context (`kdebase`, Plasma 5.3, “no application any more” note), potentially mismatching current UI behavior.
- Terminology inconsistency risk: mixed translated/untranslated labels (`Yerler` vs `Places`) may confuse users.
- Security guidance risk: walkthrough uses FTP examples; may underemphasize secure alternatives unless users notice WebDAV encryption note.
- Asset/link fragility: missing screenshot files would degrade rendered docs.

**Study Notes**
- Useful source for mapping KNetAttach wizard fields to protocol requirements and UX flow.
- `remote:/` is the core integration concept tying wizard-created entries into file managers.
- Comments in header capture historical product-positioning transitions (standalone app vs integrated flow), valuable for migration/context analysis.

