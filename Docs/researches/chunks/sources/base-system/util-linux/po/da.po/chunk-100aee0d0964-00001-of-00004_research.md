### `sources/base-system/util-linux/po/da.po` (chunk `00001/00004`)

**Purpose**
- Danish GNU gettext catalog for `util-linux` CLI/user-facing messages.
- Localizes help text, prompts, warnings, and errors across disk/partition/fs tools (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs*`, `fsck*`, `libmount`, `libfdisk`, etc.).

**Important symbols/configuration**
- PO header metadata:
  - `Project-Id-Version: util-linux-2.34-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2019-06-03`
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translator glossary comments at top define preferred terminology (useful for consistency reviews).
- Key PO markers present:
  - `#, c-format` for format-string-sensitive entries.
  - `#, fuzzy` for uncertain/outdated translations needing review.
  - `#:` source references mapping each string to C source locations.
- Some entries are untranslated or changed upstream (e.g., empty `msgstr` or fuzzy carryovers).

**Dependencies**
- Gettext toolchain and runtime (`xgettext/msgmerge/msgfmt`, `libintl`).
- Depends on string extraction from many util-linux components (especially `disk-utils`, `libfdisk`, `libmount`, common headers).
- Correct behavior depends on locale env (`LANG`, `LC_MESSAGES`, `LANGUAGE`).

**Integration role**
- Acts as the Danish localization layer consumed at runtime by util-linux binaries.
- Source references tie this file directly to UX of high-impact system operations (partition writes, wipes, mounts, fs checks), so translation quality affects operator safety and clarity.

**Risks**
- Large freshness gap: POT is 2026 while PO revision is 2019, indicating likely drift.
- Numerous `fuzzy` entries can degrade correctness for new/changed semantics.
- `c-format` strings risk runtime issues or misleading output if specifiers diverge.
- Safety-critical prompts/warnings (data loss, wipe/discard, write actions) may be ambiguous if stale or inconsistent.
- Terminology inconsistencies (old glossary choices vs newer upstream wording) can confuse users.

**Study notes**
- Prioritize auditing:
  - all `fuzzy` entries,
  - empty/untranslated `msgstr`,
  - `c-format` placeholder parity (`%s`, `%ju`, `%<PRIu64>`, etc.),
  - destructive-operation prompts in partitioning/swap/mount flows.
- Reconcile header/version metadata and run `msgfmt --check-format` during validation.
- Keep glossary but re-evaluate older terms where upstream semantics expanded (GPT attributes, discard/trim, lock modes, modern arch-specific partition labels).
