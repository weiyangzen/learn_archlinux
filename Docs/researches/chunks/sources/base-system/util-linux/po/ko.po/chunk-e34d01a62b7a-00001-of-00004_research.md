## `sources/base-system/util-linux/po/ko.po` (chunk 1/4: bytes 0-262144)

### Purpose
Korean gettext catalog for `util-linux`. This chunk localizes user-facing CLI/help/error text for many low-level tools, especially disk/partition/filesystem paths (`fdisk`, `cfdisk`, `sfdisk`, `partx`, `mkfs*`, `mkswap`, `fsck*`, `libfdisk`, `libmount`).

### Important symbols and configuration
- PO metadata header:
  - `Project-Id-Version: util-linux 2.42-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2026-03-26`
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;`
- Core gettext structures:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]` (Korean single plural form)
  - `#, c-format` (format placeholders must stay compatible)
  - source refs like `#: disk-utils/fdisk.c:...`
- High-density domain terms included:
  - partition table operations, safety prompts, ioctl/lock errors, geometry/C-H-S/LBA terms, GPT/MBR/Sun/SGI/BSD labels, mount/umount diagnostics, and large partition-type name tables.

### Dependencies
- Build/runtime i18n stack: gettext tooling (`xgettext`/`msgfmt`) and locale loading in util-linux.
- Tight coupling to C format strings and source call sites across:
  - `disk-utils/*`, `libfdisk/src/*`, `libmount/src/*`, `include/pt-*.h`, plus shared libs.
- Depends on stable placeholder semantics (`%s`, `%ju`, `%<PRIu64>`, etc.) from upstream source strings.

### Integration role
Acts as a cross-cutting UX/safety layer: these translations are what Korean users read before destructive actions (write labels, wipe signatures, repartition, discard sectors, mount/umount failures). It directly affects operator decisions in system administration flows.

### Risks observed in this chunk
- **Format-string risk**: any placeholder mismatch can break output or crash in localized builds.
- **Safety-language risk**: ambiguous/mistranslated warnings/prompts can cause destructive mistakes.
- **Consistency risk**: terminology varies across many subsystems (partition/label/signature/geometry), increasing cognitive load.
- **Quality hotspots visible here**: a few strings read semantically awkward or potentially inverted; these should be reviewed with source-context validation before release.

### Study notes
- Prioritize QA on:
  - destructive confirmation prompts,
  - `c-format`/plural entries,
  - disklabel/GPT/MBR technical wording consistency.
- In later chunks, track whether terminology remains consistent and whether style/meaning drift appears between tool families.
