## `sources/base-system/util-linux/po-man/ko.po` (chunk `c35900ba42bf-00006-of-00006`)

**Purpose**
- Korean gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` text to Korean `msgstr`.
- This tail chunk covers many manpages (`unshare`, `wdctl`, `zramctl`, `agetty`, `script*`, `setterm`, `column`, `hexdump`, `lastlog2`, `pam_lastlog2`, etc.), plus obsolete entries.

**Important symbols / configuration**
- Standard PO constructs: `msgid`, `msgstr`, translator comments, source refs (`#:`), and flags like `#, fuzzy`, `#, no-wrap`.
- `#, fuzzy` marks potentially stale/inexact translations; many entries in this chunk are fuzzy or untranslated (`msgstr ""`).
- `#~` entries are obsolete strings kept for reference and should not ship as active translations.
- Source references point to AsciiDoc manpage files (e.g., `../text-utils/column.1.adoc`), indicating translation is tightly coupled to upstream man text.
- Heavy use of escaped sequences and inline markup (`*...*`, `_..._`, `\\x..`, `\\n`) that must remain syntactically intact.

**Dependencies**
- GNU gettext PO tooling and util-linux manpage build pipeline.
- Upstream util-linux AsciiDoc man sources; changes there propagate into this catalog as new/fuzzy/untranslated entries.
- Manpage formatting/rendering rules (roff/asciidoc semantics) influence safe translation boundaries.

**Integration role**
- Supplies localized Korean man content at build/install time for util-linux documentation.
- Acts as a synchronization layer between evolving English docs and Korean output quality.

**Risks**
- High untranslated volume in this chunk means Korean users may see mixed English/Korean output.
- Fuzzy entries can drift from current option semantics (notably security-sensitive/help text around `agetty`, `script`, `pam_lastlog2`, etc.).
- Markup/escape corruption risk: malformed escapes or punctuation can break rendering or alter meaning.
- Obsolete (`#~`) and legacy wording nearby increases chance of accidental reuse of outdated option names/behaviors.

**Study notes**
- Prioritize de-fuzzy + fill `msgstr` for operational/security-impact docs (`agetty`, `script*`, `pam_lastlog2`, `unshare`).
- Run `msgfmt --check` and PO QA checks for format/escape integrity after edits.
- Compare fuzzy entries against referenced `.adoc` sources to confirm newer options/argument shapes are reflected.
- Audit newly added tool docs in this chunk (`bits`, `lastlog2*`) for complete Korean coverage.
