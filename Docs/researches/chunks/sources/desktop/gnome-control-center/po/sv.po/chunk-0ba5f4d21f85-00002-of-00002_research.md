### `sources/desktop/gnome-control-center/po/sv.po` (CHUNK `chunk-0ba5f4d21f85-00002-of-00002`)

**Purpose**
- Swedish (`sv`) localization catalog for GNOME Control Center UI and runtime messages.
- This chunk covers strings for multiple panels/modules: `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, `shell`, and `subprojects/gvc`.
- Includes both active translations and obsolete historical entries (`#~`).

**Important symbols/configuration**
- Standard gettext entries: `msgid` (source), `msgstr` (Swedish), `msgctxt` (disambiguation), `msgid_plural` + `msgstr[0]/[1]` (plural forms).
- Format-sensitive strings marked `#, c-format` with placeholders like `%s`, `%d`, `%u`, `%ld`, positional `%1$u`.
- UI accelerator markers (`_`) embedded in many labels (keyboard mnemonics).
- Search keyword lists in `.desktop.in` entries require semicolon-delimited terms and trailing semicolon.
- Source references (`#:`) map each string to originating C/Blueprint/XML files.

**Dependencies**
- Gettext/i18n toolchain and runtime translation loading in GNOME Control Center.
- Tight coupling to upstream source strings in referenced files (C, `.blp`, `.desktop.in`, `.gschema.xml`, metainfo).
- Depends on module behavior for formatting/plurals/contexts to match exactly.

**Integration role**
- Provides user-facing Swedish text across security/password flows, accessibility options, tablet controls, wellbeing metrics, WWAN/SIM workflows, shell menus/help/about, and audio device labels.
- Ensures localized discoverability via translated panel search terms.

**Risks**
- Placeholder mismatch risk in `c-format` strings (type/order/count must remain exact).
- Mnemonic conflicts from `_` accelerators can reduce keyboard usability.
- Plural/context errors can produce grammatically wrong or ambiguous UI.
- Search-term strings can break discoverability if semicolon format is altered.
- Obsolete `#~` entries increase maintenance noise and can hide string drift.
- Some translations appear linguistically questionable in this chunk (quality risk, not necessarily runtime breakage).

**Study notes**
- Treat this file as high-impact UX infrastructure: small edits propagate across many panels.
- Prioritize validation of `c-format`, plural entries, and mnemonic uniqueness during updates.
- Track obsolete strings separately from active ones when reviewing translation freshness.
