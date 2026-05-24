## Source: `sources/base-system/util-linux/po-man/ko.po` (chunk `c35900ba42bf-00001-of-00006`)

### Purpose
- Korean gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` strings from many AsciiDoc man sources to Korean `msgstr`.
- Central localization layer for shared manpage fragments (`man-common/*.adoc`) and command/library pages (e.g., `fdisk`, `sfdisk`, `fsck`, `libblkid`, `terminal-colors.d`).

### Important Symbols / Configuration
- PO metadata shows translation/build contract:
  - `Project-Id-Version: util-linux-man 2.40.1-rc1`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2024-05-04`
  - `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`
- Structural markers matter:
  - `#, fuzzy` indicates stale/needs-review translations.
  - `#, no-wrap` preserves formatting-sensitive lines.
  - `#:` source refs tie entries to exact upstream adoc files/lines.
- Placeholder/markup tokens that must stay intact:
  - AsciiDoc variables: `{command}`, `{configfile}`, `{lib}`, `{firstversion}`, `{plus}`
  - Substitution token `%1`
  - CLI syntax/flags (`*--lock*[**=**_mode_]`, etc.), env vars (`NO_COLOR`, `LIBBLKID_DEBUG`, etc.).

### Dependencies
- Gettext PO toolchain behavior (`msgid/msgstr`, fuzzy lifecycle, merge/update workflows).
- Upstream util-linux AsciiDoc man sources referenced by `#:` comments.
- Manpage rendering expects preserved inline formatting (`*...*`, `_..._`, links, literals).

### Integration Role
- Acts as a shared localization database consumed during manpage generation for Korean output.
- Because one PO file spans many commands/libs, quality or formatting regressions here propagate broadly across docs.

### Risks
- Metadata lag: POT date (2026) is newer than PO revision (2024), so untranslated/stale entries are expected.
- Several entries in this chunk are clearly untranslated (`msgstr ""`) or fuzzy/mismatched (old color text reused for new `--annotate`/`--hyperlink` semantics).
- High risk of breaking docs if placeholders/markup are altered, especially option spellings and brace variables.
- Terminology inconsistency risk across many commands due to file size and multi-era edits.

### Study Notes
- Treat this chunk as localization QA-critical, not logic code.
- Next-pass checks should prioritize:
  - fuzzy entries tied to newly added options/features,
  - empty `msgstr` entries,
  - placeholder integrity (`{...}`, `%1`, option literals),
  - consistency of technical terms across disk/filesystem tooling pages.
