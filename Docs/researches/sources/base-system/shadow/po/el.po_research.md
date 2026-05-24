# Research: sources/base-system/shadow/po/el.po

Source group: `group-004518-6363fb89718c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/po/el.po`

### Purpose
Greek (`el`) gettext catalog for the Shadow Password Suite CLI/tools (`login`, `passwd`, `useradd`, `usermod`, `group*`, SELinux/subid helpers, etc.). It localizes user-facing prompts, warnings, errors, and `--help` output.

### Important Symbols / Configuration
- PO metadata header:
  - `Project-Id-Version: shadow_po_el`
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2012-01-21` (very old vs template date)
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core gettext units:
  - `msgid` (source English), `msgstr` (Greek translation)
  - `msgid_plural` + indexed `msgstr[0|1]` for plural handling
- Quality markers present:
  - `#, fuzzy` entries (needs translator review)
  - Empty `msgstr ""` entries (untranslated)
  - `#~` obsolete translations retained for history

### Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`, PO processing in build/install).
- Runtime localization stack (`setlocale`/libc + gettext calls in Shadow binaries).
- Tight coupling to upstream Shadow source message keys and format strings (`%s`, `%ld`, `%ju`, etc.).

### Integration Role
This file is the Greek localization source consumed during i18n build steps to produce runtime message catalogs. It directly affects operator/user interaction in authentication/account-management paths, including security-critical messaging and command usage guidance.

### Risks
- **Staleness risk:** Header shows 2012 revision against a 2025 POT; many newer strings are fuzzy/untranslated.
- **Operational clarity risk:** Missing/weak translations in auth/account lifecycle messages can confuse admins/users.
- **Formatting risk:** Any placeholder mismatch in translated `c-format` strings can break output or cause runtime issues.
- **Consistency risk:** Mixed terminology/transliteration across decades of updates may reduce UX consistency.

### Study Notes
- Prioritize QA of:
  - empty `msgstr`, all `fuzzy`, and newly added security/subid/SELinux/BTRFS-related messages.
  - all `c-format` entries for exact placeholder parity/order.
- Validate with gettext checks (format/plural consistency) before release.
- Review obsolete `#~` entries only as reference; avoid reintroducing outdated wording unintentionally.

