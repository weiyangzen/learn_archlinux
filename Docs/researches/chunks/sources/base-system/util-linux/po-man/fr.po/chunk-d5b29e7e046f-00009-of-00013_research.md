## `sources/base-system/util-linux/po-man/fr.po` (chunk `00009/00013`)

**Purpose**
- French gettext catalog for util-linux manpages (`po-man`), mapping English `msgid` text to French `msgstr`.
- This chunk covers `wall/write`, many `text-utils` pages (`col`, `column`, `hexdump`, `more`, `pg`, etc.), plus newer `bits(1)`, `liblastlog2(3)` APIs, and `pam_lastlog2(8)` docs.

**Important symbols/configuration**
- Core PO structures: `msgid`, `msgstr`, source anchors `#:` to upstream AsciiDoc lines, and flags like `#, fuzzy` and `#, no-wrap`.
- Many entries in this chunk have empty `msgstr` (untranslated) or `fuzzy` status (needs human review).
- Contains translator constraints and placeholders that must be preserved (examples: `{plus}`, `{underscore}`, format escapes, option syntax, inline markup like `*--foo*`).
- Includes many obsolete entries prefixed `#~` (historical strings, not active in current catalog).

**Dependencies**
- Gettext toolchain (`msgmerge`, `msgfmt`) semantics and PO flags.
- Upstream util-linux man source files in AsciiDoc referenced by `#:` comments.
- Rendering consumers: manpage build/packaging pipeline that compiles localized docs.

**Integration role**
- Provides localized manual text for French users across core util-linux commands and newer subsystems (notably `bits`, `lastlog2`, `pam_lastlog2`).
- Acts as a synchronization layer between evolving upstream man text and downstream translated docs.

**Risks**
- `fuzzy`/empty translations can cause mixed-language output and uneven UX.
- Placeholder or markup mistakes can break formatting or alter semantic meaning in rendered manpages.
- Option/command syntax mistranslation is high-impact for copy-paste usability.
- Large obsolete `#~` block increases review noise and can hide active translation gaps.

**Study notes**
- Prioritize review of newly added/expanded pages in this chunk: `column(1)` advanced table/JSON/color options, `hexdump(1)` format/color grammar, `bits(1)`, and all `lastlog2`/`pam_lastlog2` entries.
- Validate all `fuzzy` strings against current `msgid` wording before finalizing.
- Check that examples, escapes, and inline formatting tokens are preserved exactly where required.
