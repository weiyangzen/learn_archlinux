## Chunk Notes: `id.po` (chunk 1/4)

**Scope**
- Partial view of Indonesian localization catalog for util-linux: [sources/base-system/util-linux/po/id.po](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/po/id.po).
- This chunk spans many user-facing strings for disk/partition tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkfs*`, `mkswap`, `fsck*`), mount/login utilities, and shared library messages.

**Purpose**
- Provides `gettext` translations (`msgid` -> `msgstr`) for runtime CLI/help/error output when `LANG=id`.
- Acts as UI/UX and safety text layer for low-level system tools where prompts and warnings influence destructive operations.

**Important symbols/configuration**
- PO header metadata:
  - `Project-Id-Version`, `POT-Creation-Date: 2026-04-01`, `PO-Revision-Date: 2010-02-18`
  - `Language: id`, `charset=ISO-8859-1`
- Translation units use:
  - `#, c-format` (format-string-sensitive)
  - `#, fuzzy` (needs review; potentially outdated)
  - plural forms (`msgid_plural`, `msgstr[0]`, `msgstr[1]`)
  - source references (`#: path:line`) tying strings back to C sources.

**Dependencies and integration role**
- Consumed by `gettext`/`libintl` in util-linux build/install flow (typically compiled to `.mo` and loaded at runtime).
- Coupled to many subsystems via referenced sources: `disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*`, `sys-utils/*`.
- Format placeholders (`%s`, `%ju`, `%<PRIu64>`, etc.) must stay structurally valid for C runtime formatting.

**Risks observed in this chunk**
- High volume of `fuzzy` and empty `msgstr ""` entries suggests incomplete/stale translation coverage.
- Header revision is very old vs POT date; drift risk is significant (new options, semantics, and warnings may be untranslated or imprecise).
- Safety-critical prompts (partition writes, wipes, signature removal) are present; mistranslation/ambiguity can lead to destructive user actions.
- `c-format` strings are error-prone if placeholders/order are altered.
- Charset is `ISO-8859-1`; modern pipelines are often UTF-8, so encoding handling should be verified.

**Study notes**
- Prioritize audit of:
  - destructive-operation prompts (`write`, `wipe`, `discard`, partition table changes),
  - `fuzzy` entries,
  - empty translations for help/diagnostics.
- Validate plural handling and check whether a `Plural-Forms` header is required/consistent for Indonesian in this project setup.
- Run msgfmt validation in later pass to catch format/consistency issues before packaging.
