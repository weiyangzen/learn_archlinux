## `sources/base-system/util-linux/po/sl.po` (chunk `00004/00004`)

- **Purpose**: Slovenian gettext catalog content for `util-linux` command-line tools; this chunk is almost entirely historical localization data (`#~ msgid/msgstr`) rather than currently active strings.
- **What this chunk contains**: Large blocks of old/retired UI and error text for many tools (`fdisk/cfdisk/sfdisk`, `mount/umount`, loop device tooling, login/passwd, shutdown, hwclock, fsck, etc.), with many `#, fuzzy` markers and many printf-style placeholders (`%s`, `%d`, `%llu`, `%m`, etc.).
- **Important symbols/configuration**:
  - `#~` = obsolete entries kept for translator history.
  - `#, fuzzy` = translation marked uncertain/needs review.
  - Format strings indicate runtime interpolation contracts that must stay placeholder-compatible with source strings.
- **Dependencies**: GNU gettext PO workflow (`xgettext/msgmerge/msgfmt`), util-linux per-tool message catalogs, and runtime locale loading (`sl` locale).
- **Integration role**: Acts as localization memory and possibly migration aid when strings reappear; does not strongly indicate active runtime coverage for this chunk because entries are obsolete.
- **Risks**:
  - Placeholder mismatch risk if obsolete/fuzzy entries are revived without `msgfmt --check-format`.
  - Encoding/charset drift risk (visible mojibake like `�`) suggests historical encoding conversion issues in legacy strings.
  - Terminology drift and stale operational guidance in old mount/partition/login messages.
  - Security/UX risk if ambiguous translations are reused in auth/admin prompts.
- **Study notes**:
  - Treat this chunk as **legacy tail data**, not authoritative active translation quality.
  - For quality assessment, inspect non-`#~` entries in earlier file regions and validate with `msgfmt --check` + `--check-format`.
  - If modernizing, prune obsolete volume or keep only entries still useful for translator recall after comparing against current POT.
