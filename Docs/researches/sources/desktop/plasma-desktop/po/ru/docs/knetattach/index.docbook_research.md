# Research: sources/desktop/plasma-desktop/po/ru/docs/knetattach/index.docbook

Source group: `group-012253-20d94d65b90b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/knetattach/index.docbook`

### Purpose
Russian DocBook user manual for `knetattach` (KDE “Add Network Folder” wizard). It documents supported connection types, step-by-step usage, and where mounted/registered network folders appear in KDE file managers via `remote:/`.

### Important symbols/configuration
- DocBook/KDE DTD setup:
  - `<!DOCTYPE book ... "dtd/kdedbx45.dtd">`
  - Entities: `kappname` (`&knetattach;`), `package` (`kdebase`), `%Russian "INCLUDE"`, `%addindex "IGNORE"`.
- Document metadata:
  - `book id="knetattach" lang="&language;"`
  - Release info: `Plasma 5.3`
  - Date: `10 апреля 2015 г.`
- Core documented UI fields/options:
  - `Имя`, `Пользователь`, `Сервер`, `Порт`, `Папка`, `Кодировка`
  - `Создать значок для сетевой папки`
  - `Использовать шифрование` (WebDAV-only)
  - “Последние соединения” behavior
- Protocol coverage in text:
  - WebDAV, FTP, SMB/Samba (Microsoft Windows shares), SSH.
- Screenshot assets referenced:
  - `screenshot.png`, `screenshot1.png`, `screenshot2.png`, `screenshot3.png`, `screenshot4.png`.

### Dependencies
- KDE documentation entity system (`&knetattach;`, `&FTP;`, `&Samba;`, `&FDLNotice;`, `&underFDL;`, `&underGPL;`, author entities, etc.).
- KDE DocBook toolchain and `kdedbx45.dtd`.
- Local screenshot files for rendered manual completeness.

### Integration role
- Part of localization/docs tree (`po/ru/docs/...`), serving Russian-speaking users.
- Connects desktop UX concepts (`remote:/`, Places panel labels) with wizard configuration fields.
- Acts as product-facing reference aligned to a specific Plasma-era workflow.

### Risks / maintenance concerns
- Potentially stale product mapping:
  - Inline comment notes KNetAttach is no longer a standalone app in KDE4-era flow; may diverge further in modern Plasma.
- Terminology/UI drift risk:
  - Labels like Places entries or wizard buttons may no longer match current UI.
- Protocol/security guidance is shallow (e.g., encryption only described minimally).
- Hard dependency on screenshot filenames can break builds/previews if assets move.

### Study notes
- Treat this as localization + historical UX documentation, not authoritative current behavior.
- Verify against current Dolphin/KIO network workflow before reusing instructions.
- If updating, prioritize:
  1. Current entry points to network locations.
  2. Updated protocol/security notes.
  3. Screenshot refresh and label consistency in Russian UI.

