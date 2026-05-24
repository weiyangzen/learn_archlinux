## `sources/base-system/util-linux/po/sv.po` (chunk `00001/00004`)

**Purpose**
- Swedish gettext catalog for `util-linux`, mapping English UI/CLI strings (`msgid`) to Swedish (`msgstr`) across many binaries and libraries.
- This chunk is the beginning of the file and includes header metadata plus a large set of translations for disk/partition/fs/mount/login tooling.

**Important symbols and configuration**
- PO header defines localization behavior and provenance:
  - `Project-Id-Version: util-linux 2.41.2-rc1`
  - `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields
  - `Language: sv`, `Content-Type: utf-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Key PO mechanics present:
  - `#, c-format` entries (format-string safety critical)
  - `msgid_plural`/`msgstr[0|1]` plural handling
  - `#, fuzzy` markers (needs review)
  - Source references like `#: disk-utils/fdisk.c:...` linking strings to code locations.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Upstream util-linux source modules (disk-utils, libfdisk, libmount, login-utils, etc.) that emit these message IDs.
- Translator workflow tooling (header shows Poedit usage).

**Integration role**
- Acts as a cross-component localization layer for user-facing errors/help/messages.
- Compiled into Swedish `.mo` catalogs and loaded at runtime when locale is `sv`.
- High coverage in this chunk for partitioning/mount/fsck paths, so translation quality here directly affects safety-sensitive CLI flows.

**Risks observed in this chunk**
- Multiple `fuzzy` entries indicate potentially stale or unverified translations.
- Some `msgstr` values are empty, implying fallback to English at runtime.
- Format-string drift risk in `c-format` messages if placeholders diverge from `msgid`.
- Terminology consistency issues are visible (mixed phrasing for similar operations), which can confuse operators.
- The chunk ends mid-file, so quality/completeness assessment is incomplete until chunks `00002-00004` are reviewed.

**Study notes**
- Most strings here are operational and failure-path text; prioritize QA on destructive/storage commands (`fdisk`, `sfdisk`, `partx`, `mkswap`, `mkfs*`).
- Next pass should focus on:
  - validating all `fuzzy` and empty translations,
  - placeholder parity checks for all `c-format` entries,
  - consistency of key terms (partition, sector, label, mount, swap) across related commands.
