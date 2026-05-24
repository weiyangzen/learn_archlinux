# Research: sources/desktop/plasma-workspace/po/lb/kio_applications.po

Source group: `group-012889-cafa2b52f45d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/lb/kio_applications.po`

**Purpose**
- Luxembourgish (`lb`) localization catalog for `kio_applications` strings in Plasma Workspace/KIO.
- Maps English UI/source strings to translated text used when browsing or labeling application-related virtual folders.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: kio_settings` (legacy/mismatched naming vs current file name).
  - `POT-Creation-Date: 2025-11-17` indicates source template is much newer than local translation revision.
  - `PO-Revision-Date: 2005-12-24` shows this locale file is very old.
  - `Plural-Forms: nplurals=2; plural=n != 1;` defines Luxembourgish plural rule for gettext runtime.
- Active message entries:
  - `"Applications" -> "Applicatiounen"`
  - `"Programs" -> "Programmer"`
  - `"Unknown application folder"` marked `#, fuzzy` and currently translated as old settings-related text (`"Onbekannten Astellungsdossier"`), likely semantically stale.
- Obsolete entry (`#~`):
  - `"Settings" -> "Astellungen"` retained for history, ignored at runtime.

**Dependencies**
- GNU gettext PO tooling and KDE i18n pipeline (`kde-format` flags).
- Source references to `kio_applications.cpp` (line markers `:125`, `:134`) imply coupling to extracted strings from that C++ component.
- Bug/report workflow points to KDE Bugzilla (`Report-Msgid-Bugs-To`).

**Integration role**
- Consumed during build/runtime localization of Plasma Workspace/KIO application-folder UI.
- Ensures Luxembourgish users see translated labels/errors for application directory views.
- `fuzzy` entry may be excluded or treated as needing translator confirmation in QA workflows.

**Risks**
- High staleness risk: 2005 revision date vs 2025 template date suggests untranslated/new strings may be missing across file lifecycle.
- `fuzzy` mismatch can produce incorrect wording in UI (settings vs application folder concept drift).
- Metadata inconsistency (`Project-Id-Version: kio_settings`) may confuse maintenance/audit though usually not runtime-breaking.

**Study notes**
- Priority verification target: confirm/refresh `"Unknown application folder"` translation and remove `fuzzy` once validated.
- Run standard PO quality checks (`msgfmt --check`, KDE l10n validation) to detect further drift if broader file context exists.
- Compare against current POT or neighboring locale files to align terminology for “application folder” phrasing.

