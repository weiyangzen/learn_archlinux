# Folder Research: sources/arch-packaging/aurweb/po

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 49
- Recursive files: 49
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/po/Makefile`

- Status: `OK`
- Build-and-maintenance driver for AURWeb localization artifacts. It compiles `.po` catalogs into `.mo` binaries, regenerates the translation template (`aurweb.pot`), merges updates into language catalogs, and installs...
- - `DESTDIR=..`, `PREFIX=/web/locale`: install target root and locale prefix.

### `sources/arch-packaging/aurweb/po/ar.po`

- Status: `OK`
- Arabic GNU gettext catalog for AURWeb UI/server messages. Provides localized strings mapped from the `aurweb.pot` template to Arabic translations used at runtime.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/ast.po`

- Status: `OK`
- Asturian GNU gettext catalog for AURWeb. Defines Asturian translations for application strings extracted into `aurweb.pot`.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/aurweb.pot`

- Status: `OK`
- Master gettext template (POT) for AURWeb. It is the canonical source of translatable message IDs used to seed/update all language `.po` catalogs.
- - Header template metadata:

### `sources/arch-packaging/aurweb/po/az.po`

- Status: `OK`
- Azerbaijani GNU gettext catalog for AURWeb locale support.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/az_AZ.po`

- Status: `OK`
- A GNU gettext PO catalog for AURweb in `az_AZ` (Azerbaijani, Azerbaijan). It localizes UI and workflow strings used across legacy PHP pages, newer Python routers, and Jinja templates.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/bg.po`

- Status: `OK`
- Bulgarian (`bg`) gettext catalog for AURweb user-facing strings across web UI, package workflows, account management, and notification paths.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/ca.po`

- Status: `OK`
- Primary Catalan (`ca`) gettext translation catalog for AURweb. Unlike locale variants in this group, this file contains substantial real translations and is likely the active Catalan localization source.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/ca_ES.po`

- Status: `OK`
- Catalan (Spain) variant catalog (`ca_ES`) for AURweb. Intended as a regional locale split from generic Catalan, but currently unpopulated.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/cs.po`

- Status: `OK`
- Czech (`Language: cs`) GNU gettext catalog for `aurweb` UI/server strings. It localizes AUR web pages, templates, backend/router validation messages, and notification script outputs.
- - Catalog metadata:

### `sources/arch-packaging/aurweb/po/da.po`

- Status: `OK`
- Danish (`Language: da`) GNU gettext catalog for `aurweb`. Provides localized strings for frontend pages/templates and backend-generated messages.
- - Catalog metadata:

### `sources/arch-packaging/aurweb/po/de.po`

- Status: `OK`
- German (`Language: de`) GNU gettext catalog for `aurweb`, covering UI and backend/user-facing messages for AUR operations.
- - Catalog metadata:

### `sources/arch-packaging/aurweb/po/el.po`

- Status: `OK`
- Greek (`el`) GNU gettext catalog for aurweb UI/API strings. It localizes user-visible text from legacy PHP pages (`html/`, `lib/`, `template/`) and newer Python/FastAPI/Jinja paths (`aurweb/`, `templates/`).
- - Header metadata:

### `sources/arch-packaging/aurweb/po/es.po`

- Status: `OK`
- Spanish (`es`) gettext catalog for aurweb, localizing UI copy across package browsing, account/admin flows, request handling, and operational notifications.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/es_419.po`

- Status: `OK`
- Latin American Spanish (`es_419`) gettext catalog for aurweb. It provides region-targeted Spanish wording separate from generic `es`.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/et.po`

- Status: `OK`
- Estonian (`et`) gettext catalog scaffold for aurweb. It currently behaves as a template-like locale file with untranslated strings.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/fi.po`

- Status: `OK`
- Finnish (`fi`) GNU gettext catalog for `aurweb` UI and backend-facing user messages. It localizes strings across legacy PHP pages, Jinja templates, and newer Python/FastAPI modules.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/fi_FI.po`

- Status: `OK`
- Regional Finnish (Finland) locale stub (`fi_FI`) for `aurweb`. The file mirrors the message template space but currently serves as an untranslated placeholder catalog.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/fr.po`

- Status: `OK`
- French (`fr`) GNU gettext catalog for `aurweb`, providing high-coverage localization for UI text, workflow messaging, moderation/admin actions, and operational notifications.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/he.po`

- Status: `OK`
- Hebrew (`he`) GNU gettext catalog for `aurweb` UI and operational messages. It localizes end-user and maintainer-facing strings across legacy PHP pages, templates, Python routers, and notification scripts.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/hi_IN.po`

- Status: `OK`
- Hindi (India) (`hi_IN`) gettext catalog for `aurweb`, translating user/account/package-management flows and system notices used by web pages, templates, and backend-generated text.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/hr.po`

- Status: `OK`
- Croatian (`hr`) gettext catalog for `aurweb` translations across page text, account/package actions, and system messages.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/hu.po`

- Status: `OK`
- Hungarian (`hu`) GNU gettext catalog for `aurweb` UI/server messages. It localizes strings referenced from legacy PHP endpoints (`html/*.php`, `lib/*.inc.php`) and newer Python/Jinja surfaces (`aurweb/*.py`, `template...
- - PO header:

### `sources/arch-packaging/aurweb/po/id.po`

- Status: `OK`
- Indonesian (`id`) GNU gettext catalog for aurweb. It provides Indonesian localization coverage for shared aurweb strings across package browsing, account management, and request/maintenance flows.
- - PO header:

### `sources/arch-packaging/aurweb/po/id_ID.po`

- Status: `OK`
- Region-specific Indonesian (`id_ID`) gettext catalog for aurweb. Intended to localize the same message domain as `id.po`, but scoped to Indonesia locale code.
- - PO header:

### `sources/arch-packaging/aurweb/po/is.po`

- Status: `OK`
- Icelandic (`is`) gettext catalog for aurweb strings across package UI, account operations, request handling, and system/error templates.
- - PO header:

### `sources/arch-packaging/aurweb/po/it.po`

- Status: `OK`
- Italian (`it`) GNU gettext catalog for `aurweb`. It localizes end-user and maintainer workflows (account actions, package requests, moderation, package lifecycle, notifications, stats, auth and policy text).
- - Header metadata:

### `sources/arch-packaging/aurweb/po/ja.po`

- Status: `OK`
- Japanese (`ja`) GNU gettext catalog for `aurweb`, covering UI and operational strings across package browsing, package maintenance actions, account/authentication, governance voting, and notifications.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/ko.po`

- Status: `OK`
- Korean (`ko`) GNU gettext catalog template instance for `aurweb`. In current state it functions effectively as an untranslated skeleton aligned to the project POT.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/lt.po`

- Status: `OK`
- Lithuanian (`lt`) GNU gettext catalog for `aurweb`, currently serving as a not-yet-translated locale scaffold synchronized with upstream message keys.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/nb.po`

- Status: `OK`
- Norwegian Bokmål (`nb`) gettext catalog for `aurweb` UI/server messages. It localizes user-facing strings across account management, package actions, voting/proposals, requests, auth, notifications, and static error p...
- - File type: GNU gettext PO.

### `sources/arch-packaging/aurweb/po/nb_NO.po`

- Status: `OK`
- Norwegian Bokmål (Norway) regional gettext catalog (`nb_NO`) for `aurweb`. It targets the same product surface as `nb` but with region-specific locale code.
- - File type: GNU gettext PO.

### `sources/arch-packaging/aurweb/po/nl.po`

- Status: `OK`
- Dutch gettext catalog (`nl`) for `aurweb`, covering user interface and operational strings across account, package, request, and moderation flows.
- - File type: GNU gettext PO.

### `sources/arch-packaging/aurweb/po/pl.po`

- Status: `OK`
- Polish gettext catalog (`pl`) for `aurweb` UI and messaging, spanning end-user package workflows plus moderation and account operations.
- - File type: GNU gettext PO.

### `sources/arch-packaging/aurweb/po/pt.po`

- Status: `OK`
- Portuguese (`pt`) GNU gettext catalog for `aurweb` user-facing strings across web pages, templates, account workflows, package request flows, voting, comments, and notifications.
- - Catalog type: `.po` (UTF-8 gettext message catalog).

### `sources/arch-packaging/aurweb/po/pt_BR.po`

- Status: `OK`
- Brazilian Portuguese (`pt_BR`) gettext catalog for `aurweb` UI/UX text, covering core package management interactions and account/admin workflows.
- - Catalog type: `.po` (UTF-8 gettext message catalog).

### `sources/arch-packaging/aurweb/po/pt_PT.po`

- Status: `OK`
- European Portuguese (`pt_PT`) gettext catalog for `aurweb`, translating package interface, account flows, moderation/admin features, and request lifecycle messaging.
- - Catalog type: `.po` (UTF-8 gettext message catalog).

### `sources/arch-packaging/aurweb/po/ro.po`

- Status: `OK`
- Romanian (`ro`) gettext catalog for `aurweb` interface text, including package listings, orphan/adoption requests, votes, comments, notifications, and account management.
- - Catalog type: `.po` (UTF-8 gettext message catalog).

### `sources/arch-packaging/aurweb/po/ru.po`

- Status: `OK`
- Russian (`ru`) gettext catalog for `aurweb`, localizing AUR web UI/server-side messages referenced from `html/`, `template/`, `lib/`, `aurweb/`, and `scripts/` paths.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/sk.po`

- Status: `OK`
- Slovak (`sk`) gettext catalog for `aurweb`, covering user-facing strings across core web pages, templates, library messages, and helper scripts.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/sr.po`

- Status: `OK`
- Serbian (`sr`) gettext catalog for `aurweb` (Latin-script Serbian), translating AUR web interface strings for standard and privileged workflows.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/sr_RS.po`

- Status: `OK`
- Serbian (Serbia) locale catalog (`sr_RS`) for `aurweb`; intended as regional variant but currently minimally localized.
- - Header metadata:

### `sources/arch-packaging/aurweb/po/sv_SE.po`

- Status: `OK`
- Swedish (`sv_SE`) GNU gettext catalog for `aurweb`, providing localized UI and notification strings across AUR web pages, account management, package workflows, and support templates.
- - Catalog header declares project and locale metadata:

### `sources/arch-packaging/aurweb/po/tr.po`

- Status: `OK`
- Turkish (`tr`) GNU gettext catalog for `aurweb`, localizing AUR interface text, package maintenance actions, account administration, request handling, and operational notifications.
- - Header config:

### `sources/arch-packaging/aurweb/po/uk.po`

- Status: `OK`
- Ukrainian (`uk`) GNU gettext catalog for `aurweb`, supplying localized strings across AUR web UI, package lifecycle actions, account/permissions interfaces, and automation notifications.
- - Header config:

### `sources/arch-packaging/aurweb/po/vi.po`

- Status: `OK`
- Vietnamese GNU gettext catalog for `aurweb` UI/server strings. It maps `msgid` keys from PHP templates, backend libraries, and notification scripts into Vietnamese locale `vi`.
- - Header:

### `sources/arch-packaging/aurweb/po/zh.po`

- Status: `OK`
- Generic Chinese GNU gettext catalog (`Language: zh`) for `aurweb` strings. It serves as a locale catalog target tied to Transifex but currently behaves as an untranslated baseline.
- - Header:

### `sources/arch-packaging/aurweb/po/zh_CN.po`

- Status: `OK`
- Simplified Chinese (`zh_CN`) GNU gettext catalog for `aurweb`. This is an actively populated localization file covering most user-visible workflows.
- - Header:

### `sources/arch-packaging/aurweb/po/zh_TW.po`

- Status: `OK`
- Traditional Chinese (`zh_TW`) GNU gettext catalog for `aurweb`. It is a fully translated locale file for the tracked POT snapshot.
- - Header:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
