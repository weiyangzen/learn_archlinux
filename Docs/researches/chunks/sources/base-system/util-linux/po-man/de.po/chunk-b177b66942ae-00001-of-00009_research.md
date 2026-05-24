## `sources/base-system/util-linux/po-man/de.po` (chunk 1/9) — Research Notes

### Purpose
- German `.po` localization catalog for `util-linux` man pages (`util-linux-man 2.42-rc2`).
- Maps English manpage source strings (`msgid`) to German translations (`msgstr`) across shared docs (`man-common/*.adoc`) and many `disk-utils/*` pages.

### Important Symbols / Configuration
- PO metadata header is significant for tooling and release sync:
  - `Project-Id-Version: util-linux-man 2.42-rc2`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2026-03-29`
  - `Language: de`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 25.12.3`
- Core PO mechanics:
  - `msgid`/`msgstr` pairs
  - source refs via `#:` to `.adoc` files
  - formatting flags like `#, no-wrap`
  - translator guard comments (e.g., keep `*{command}*`, `{lib}`, `{firstversion}`, `%1` unchanged)
- Embedded manpage markup is part of data contract:
  - AsciiDoc emphasis and placeholders (`*--option*`, `_arg_`, `{plus}`, links, `mailto:`)

### Dependencies
- GNU gettext PO toolchain (merge/update/compile workflows).
- Upstream `util-linux` AsciiDoc manpage sources under paths referenced in `#:` comments.
- Translation workflow ecosystems:
  - GNU Translation Project references
  - Lokalize-compatible editing/parsing behavior.

### Integration Role
- Acts as the German localization layer consumed when building/distributing localized man pages.
- Includes both:
  - shared reusable text blocks (`man-common`: COLORS, BUG REPORTING, ENV, help/version blocks),
  - command-specific docs (`addpart`, `blockdev`, `cfdisk`, `fdisk`, `fsck`, `mkswap`, `partx`, `sfdisk`, etc.).
- High-impact because shared entries propagate across many man pages.

### Risks / Quality Concerns Observed
- **Template/token integrity risk:** placeholders must remain exact (`{command}`, `%1`, `{plus}`, option spellings). Any drift can break substitution/rendering.
- **Markup fidelity risk:** inconsistent escaping/emphasis (`*`, `_`, backticks, links) can degrade formatting.
- **Sync risk:** `PO-Revision-Date` predates `POT-Creation-Date`, suggesting potential lag vs latest source template.
- **Localized content accuracy risk:** this chunk shows at least one likely typo in a translated link target (`sorceforge` in a mail address text), and some translations appear semantically fragile for safety-critical docs (partitioning/filesystem tools).

### Study Notes
- This chunk is broad and foundational: starts with shared common sections, then large portions of disk/filesystem/swap tooling docs.
- Technical domains covered include:
  - partition table manipulation (`fdisk`/`sfdisk`/`cfdisk`/`partx`),
  - filesystem check/build frontends (`fsck`, `mkfs`),
  - swap setup (`mkswap`),
  - low-level device behavior and ioctls (`blockdev`, `raw`, `addpart`/`delpart`/`resizepart`).
- Because these pages contain destructive operations, translation precision is operationally important, not just cosmetic.
