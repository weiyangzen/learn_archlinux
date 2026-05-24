# Research: sources/base-system/shadow/po/ne.po

Source group: `group-004527-f0c64276a42c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/po/ne.po`

- **Purpose**: Nepali gettext catalog for `shadow` CLI/account-management tools (`login`, `passwd`, `useradd`, `usermod`, `group*`, `su`, etc.).
- **Important symbols/configuration**:
  - Header shows `Language: ne`, `Plural-Forms: nplurals=2; plural=(n!=1)`.
  - Very old translation metadata (`PO-Revision-Date: 2006-06-16`) against a much newer template date (`POT-Creation-Date: 2025-12-30`).
  - Uses `c-format` placeholders (`%s`, `%ld`, `%lu`, `%jd`) and plural blocks (`msgid_plural` with `msgstr[0/1]`).
  - Contains many `#, fuzzy` entries and multiple empty `msgstr ""` entries.
  - Contains many obsolete historical entries (`#~`), indicating long-lived drift.
- **Dependencies**: GNU gettext/libintl toolchain; runtime consumers are `shadow` binaries that map English `msgid` to localized output.
- **Integration role**: Provides Nepali UX for security/account lifecycle flows and admin diagnostics; incomplete strings fall back to English.
- **Risks**:
  - Staleness and partial coverage can produce mixed-language output in critical auth/account paths.
  - `fuzzy` and empty translations may hide untranslated security/ops messages.
  - Format-placeholder mismatches are possible in a large, aged catalog.
- **Study notes**:
  - Prioritize auditing `fuzzy` + empty entries first.
  - Validate with format checks (`msgfmt --check-format`) before shipping.
  - Review high-impact domains first: password expiry, PAM/auth failures, SELinux, UID/GID/subid management.

## FILE: `sources/base-system/shadow/po/nl.po`

- **Purpose**: Dutch gettext catalog for the same `shadow` tool suite, with broad command/help/error coverage.
- **Important symbols/configuration**:
  - Header is current (`PO-Revision-Date: 2026-02-01`, `Project-Id-Version: shadow 4.19.0`).
  - `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Extensive use of `c-format` placeholders and plural entries; no obvious `fuzzy` markers in the provided content.
  - Includes translated help text for many modern flags (`--prefix`, `--selinux-*`, `--btrfs-subvolume-home`, subuid/subgid ranges).
- **Dependencies**: GNU gettext/libintl; consumed by `shadow` binaries at runtime for Dutch locale output.
- **Integration role**: Appears to be the primary high-completeness Dutch localization for operational and security-sensitive CLI flows.
- **Risks**:
  - Even high-coverage files can have terminology errors (example: capability-related `set caps` rendered as “hoofdletters” suggests semantic mismatch).
  - Large catalogs are vulnerable to subtle placeholder/order issues if upstream msgids change.
- **Study notes**:
  - Treat as near-complete baseline locale.
  - Do targeted semantic QA on specialized terms (Linux capabilities, SELinux, subid tooling), not just completeness.
  - Keep synchronized with POT updates to avoid silent drift.

