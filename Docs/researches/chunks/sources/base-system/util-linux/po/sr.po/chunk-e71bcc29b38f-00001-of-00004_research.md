### `sources/base-system/util-linux/po/sr.po` (chunk 1/4)

**Purpose**  
Serbian (`sr`) gettext catalog for `util-linux`, mapping English UI/CLI strings (`msgid`) to Serbian translations (`msgstr`) across disk, fsck, mkfs, partitioning, and common utility components.

**Important symbols/configuration**  
- PO header defines locale behavior and provenance: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator identity, UTF-8, and Serbian plural rule (`nplurals=3; ...`).
- Uses source anchors like `#: disk-utils/fdisk.c:...` to tie each string to exact code locations.
- Includes gettext workflow markers: `#, fuzzy` (needs review), `msgid_plural/msgstr[0..2]` (plural handling), and some entries with empty `msgstr` (untranslated in this chunk).
- Large taxonomy sections (`include/pt-gpt-partnames.h`, `include/pt-mbr-partnames.h`) provide localized partition-type names used by fdisk-family tools.

**Dependencies**  
- Runtime: GNU gettext/libintl locale loading for util-linux binaries.
- Build/update pipeline: POT generation from source and PO merge/update tooling (`msgmerge`, Poedit-like workflows).
- Strong coupling to upstream util-linux source paths and format specifiers (`%s`, `%ju`, `%<PRIu64>`).

**Integration role**  
This file is a shared localization surface for many binaries (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkswap`, `fsck*`, `mkfs*`, etc.), so one catalog influences safety-critical disk-operation prompts and diagnostics throughout the suite.

**Risks observed in this chunk**  
- `fuzzy` entries and blank translations indicate incomplete review; user-visible English fallback or stale wording is likely.
- Placeholder-sensitive strings are high risk: any specifier mismatch can break formatting or diagnostics.
- Terminology inconsistency appears in places (e.g., “512-byte sectors” rendered as “512-bit” in one line), which can mislead users in partition/size operations.
- Some translator comments look imported from unrelated projects, suggesting possible catalog-noise and review debt.
- For destructive operations (wipe/write/delete), ambiguous translation quality is a usability/safety concern.

**Study notes**  
- This chunk is heavily concentrated on `disk-utils/*` and `libfdisk/*` messages; next chunks likely continue alphabetically through remaining util-linux domains.
- Prioritize QA on: `fuzzy` entries, empty `msgstr`, and all strings with numeric/size placeholders or destructive confirmations.
- Validate plural forms in real CLI output for Serbian (`1/2-4/5+` forms), especially fsck/mkfs counters.
