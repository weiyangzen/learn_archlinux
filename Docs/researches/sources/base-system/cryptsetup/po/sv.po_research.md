# Research: sources/base-system/cryptsetup/po/sv.po

Source group: `group-001285-3097c5858852`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/po/sv.po`

- **Purpose**
  - Swedish gettext catalog for `cryptsetup` CLI/library messages.
  - Localizes operational, validation, warning, and recovery text across LUKS/LUKS2, dm-crypt, dm-verity, dm-integrity, BITLK, FVAULT2, OPAL, token, and reencryption flows.

- **Important symbols / configuration**
  - PO header metadata is current for this snapshot: `Project-Id-Version: cryptsetup 2.8.2-rc0`, `POT-Creation-Date: 2025-12-12`, `PO-Revision-Date: 2026-02-21`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);` defines Swedish plural handling.
  - Uses standard gettext keys: `msgid` (source English), `msgstr` (Swedish), source refs (`#:`), format flags (`#, c-format`), and obsolete entries (`#~`).

- **Dependencies**
  - Build/runtime localization path depends on gettext/libintl tooling and locale selection (`sv`).
  - String placeholders (`%s`, `%d`, `%<PRIu64>`, etc.) must remain structurally compatible with C format expectations in referenced source files.

- **Integration role**
  - Directly affects UX and operator safety in security-sensitive commands (`luksFormat`, keyslot ops, header backup/restore, wipe, reencryption recovery, OPAL reset prompts).
  - Acts as the user-facing layer for error triage and confirmations from `lib/*`, `src/cryptsetup.c`, `src/veritysetup.c`, `src/integritysetup.c`, and token plugins.

- **Risks**
  - Translation correctness is safety-critical: prompt/confirmation ambiguity can cause destructive actions.
  - Placeholder or grammar drift can break runtime formatting or mislead users.
  - There are visible quality inconsistencies worth QA review (typos, wording mismatches, a few suspicious semantic drifts, and legacy `#~` entries).

- **Study notes**
  - Prioritize QA on high-impact strings: destructive confirmations, passphrase/token prompts, and reencryption recovery warnings.
  - Validate all `c-format` entries for placeholder parity against upstream `msgid`.
  - Run `msgfmt --check --check-format` and a targeted Swedish linguistic pass for consistency (terminology, capitalization, command option names, and device-type wording).

