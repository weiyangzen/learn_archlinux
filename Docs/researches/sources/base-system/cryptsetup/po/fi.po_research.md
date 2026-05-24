# Research: sources/base-system/cryptsetup/po/fi.po

Source group: `group-001274-1243c0dc5947`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/cryptsetup/po/fi.po`

**Purpose**
- Finnish gettext catalog for `cryptsetup` user-facing messages (errors, warnings, prompts, help text).
- Maps English `msgid` strings to Finnish `msgstr` for CLI/library output across LUKS, dm-crypt, TCRYPT, and dm-verity flows.

**Important symbols/configuration**
- PO header metadata: `Project-Id-Version: cryptsetup 1.7.0`, `POT-Creation-Date: 2015-10-29`, `PO-Revision-Date: 2015-11-08`, `Language: fi`, `charset=UTF-8`.
- Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Source anchors (`#:`) tie each string to C files/functions (for example `lib/setup.c`, `src/cryptsetup.c`).
- `#, c-format` entries require strict preservation of printf tokens (`%s`, `%d`, `%<PRIu64>`, `%%`).
- `#~` marks obsolete/deprecated translations retained for history.

**Dependencies**
- GNU gettext PO/MO toolchain and locale loading.
- Upstream cryptsetup message templates (`.pot`) and runtime locale selection (`LANG/LC_MESSAGES`).
- Tight coupling to exact source strings in referenced C files; any msgid drift breaks lookup.

**Integration role**
- Localizes operationally critical interaction points: passphrase prompts, destructive-operation confirmations, kernel/module requirement errors, reencryption progress, and help/option text.
- Spans both library and CLI layers, so one catalog influences multiple binaries (`cryptsetup`, `veritysetup`, reencrypt paths).

**Risks**
- Placeholder mismatch risk in `c-format` strings can cause runtime formatting errors or broken output.
- Security/UX risk from mistranslation of destructive warnings or prompts (user may confirm wrong action).
- Semantic inaccuracies are visible in some entries (example: English “No known problems detected...” translated with opposite meaning), which can mislead diagnostics.
- Staleness risk: file targets cryptsetup 1.7-era strings; newer source may have untranslated/new messages.

**Study notes**
- Validate this file with `msgfmt --check-format` and compare against current POT for drift.
- Prioritize review of high-impact strings: keyslot wipe, header restore, reencryption/decrypt, passphrase prompts.
- Audit `%` specifiers and technical terms consistency (`UUID`, `keyslot`, `verity`, `PBKDF2`, `FIPS`).

