## CHUNK Notes — `sources/base-system/util-linux/po-man/ar.po` (bytes 0–262144)

**Purpose**
- Arabic localization catalog (`.po`) for `util-linux-man` manpages.
- Maps English `msgid` strings to Arabic `msgstr` for shared manpage fragments and many disk/filesystem utilities.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: util-linux-man-2.42-rc2`
  - `POT-Creation-Date: 2026-03-24`
  - `PO-Revision-Date: 2026-03-25`
  - `Language: ar`, `charset=UTF-8`
  - `Plural-Forms: nplurals=6; ...` (Arabic plural rule)
- Translator directives appear in comments (e.g., keep `*{command}*`, `*{configfile}*`, `*{lib}*`, `{firstversion}` untranslated).
- Markup-sensitive tokens are preserved in strings: AsciiDoc emphasis (`*...*`), placeholders, option flags (`--foo`), paths, and ioctl/CLI literals.

**Dependencies**
- GNU gettext PO tooling and util-linux manpage i18n build flow.
- Source references (`#:`) point to upstream AsciiDoc files (`../man-common/*.adoc`, `../disk-utils/*.adoc`, etc.).
- Shared snippet reuse from `man-common` sections (help/version, colors, availability, translation footer).

**Integration role**
- Provides Arabic output for manpages of core util-linux tools, including in this chunk: `addpart`, `blockdev`, `cfdisk`, `delpart`, `fdformat`, `fdisk`, `fsck*`, `isosize`, `mkfs*`, `mkswap`, `partx`, `raw`, `resizepart`, and start of `sfdisk`.
- Central for distro docs/manpage localization quality in Arabic environments.

**Risks**
- Placeholder/markup drift can break rendered man text or substitutions.
- Technical mistranslation risk for destructive/storage semantics (partitioning, wipe/lock/ioctl behaviors).
- Consistency risk across repeated options and shared snippets.
- Chunk ends mid-entry (`sfdisk` section), so completeness review requires later chunks.

**Study notes**
- Validate all no-wrap option lines and placeholders first; these are highest breakage points.
- Cross-check repeated canonical terms (`read-only`, `sectors`, `UUID`, `lock`) for consistency across commands.
- Prioritize review of warning/destructive-action passages (`wipe`, `resize`, `fsck` repair flags, `mkswap` erase behavior).
