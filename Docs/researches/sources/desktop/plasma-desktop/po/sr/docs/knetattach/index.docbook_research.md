# Research: sources/desktop/plasma-desktop/po/sr/docs/knetattach/index.docbook

Source group: `group-012288-3ffcda968503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sr/docs/knetattach/index.docbook`

### Purpose
Serbian (`sr`) DocBook manual for **KNetAttach** (“network folder wizard”) in Plasma/KDE docs. It explains user workflow for adding remote folders (WebDAV, FTP, Samba, SSH), how entries appear in `remote:/`, and basic walkthrough/credits/licensing.

### Important symbols and configuration
- Doc type: KDE DocBook XML 4.5 variant (`dtd/kdedbx45.dtd`), with localization entities enabled (`% Serbian "INCLUDE"`).
- App-name grammar entities: `kappname-n/g/d/a/i/l` for Serbian case inflection of app name.
- Package/entity metadata: `package "kdebase"`, `book id="knetattach"`, `lang="&language;"`.
- Release metadata: date `10.4.2015`, `releaseinfo` = Plasma 5.3.
- Functional option vocabulary documented for wizard fields: Name, User, Server, Port, Folder, Encoding, desktop icon toggle, encryption toggle.
- UI/resource identifiers referenced in text: `remote:/`, “Network” in Places panel, “Add Network Folder”.
- Media dependencies declared via `imagedata fileref="screenshot*.png"` (`screenshot.png`..`screenshot4.png`).

### Dependencies
- KDE documentation entity set: `&FDLNotice;`, `&underFDL;`, `&underGPL;`, `&documentation.index;`, author mail entities (`&Orville.Bennett.mail;`, etc.).
- Build/runtime doc toolchain expects KDE DocBook DTD and shared entity files (`entities/general.entities`, `$LANG/user.entities` per comments).
- Depends on accompanying screenshot assets being present in expected doc resource path.

### Integration role
- Part of localized end-user help corpus for Plasma desktop components.
- Bridges UI behavior in Konqueror/Dolphin and KIO remote locations (`remote:/`) with end-user onboarding.
- Contributes searchable help metadata via `keywordset` for KDE Help Center indexing.

### Risks and maintenance concerns
- Historical drift risk: comments note KDE4 changes (“no application any more”); UI strings and flow may diverge in newer Plasma/KIO versions.
- Terminology/version staleness: package tag still `kdebase`; release fixed at Plasma 5.3.
- Screenshot mismatch risk if UI changed but images/text not updated.
- Translation consistency risk from many inflected app-name entities and old localized UI labels.

### Study notes
- This file is documentation-only; no executable logic, but it is valuable for reconstructing expected user-facing network-mount flow.
- Good anchor for tracing related implementation: KIO remote protocol handling, KNetAttach wizard UI, and Dolphin/Konqueror “Network” entry points.
- If auditing docs quality, verify current behavior for: supported protocols, credential prompts, `remote:/` visibility toggle semantics, and encryption option scope (WebDAV-only claim).

