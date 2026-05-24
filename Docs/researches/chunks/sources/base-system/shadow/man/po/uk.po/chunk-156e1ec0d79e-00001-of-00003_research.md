### `sources/base-system/shadow/man/po/uk.po` (chunk `00001/00003`)
**Purpose**
- Ukrainian gettext catalog for `shadow-utils` manpages, generated from DocBook/XML sources (`*.xml.out`) via `itstool`/gettext workflow.
- Maps English `msgid` strings (command docs, options, file paths, exit codes, metadata) to Ukrainian `msgstr`.

**Important Symbols / Configuration**
- Header metadata:
  - `Project-Id-Version: shadow 4.0.18`
  - `POT-Creation-Date: 2024-03-14`
  - `PO-Revision-Date: 2022-05-21`
  - `Plural-Forms` for Ukrainian (3-form rule).
- Placeholder-heavy strings (`<_:command-1/>`, `<_:option-1/>`, etc.) are structural tokens from `itstool`; must remain intact.
- Numerous `#, fuzzy` entries indicate translations needing review.
- Some entries are untranslated or empty (`msgstr ""`) in this chunk.

**Dependencies**
- Gettext toolchain (`msgid`/`msgstr`, fuzzy workflow, merge/update via POT).
- `itstool`/DocBook extraction pipeline (`(itstool) path:` comments and `*.xml.out` references).
- Upstream shadow manpage sources and release updates (new options/algorithms appear here).

**Integration Role**
- Feeds localized manpage output for many commands (`chage`, `chfn`, `chpasswd`, `group*`, `login`, `login.defs`, etc.).
- Cross-file references in comments tie each string to exact manpage sections/options, so this PO is a shared localization layer across the suite.

**Risks / Quality Issues Observed**
- Staleness risk: POT is 2024 while PO revision is 2022; many newer strings are fuzzy or partial.
- Security-doc accuracy risk in crypto-related text: new methods (`BCRYPT`, `YESCRYPT`) and rounds semantics include fuzzy/awkward mappings.
- Placeholder corruption risk: any accidental edit to `<_:.../>`, `%vendordir%`, option tokens, or format fragments can break rendered docs.
- Consistency risk: mixed untranslated/proper-noun/version entries and partial chunk ending mid-entry (`sulogin`) imply review must continue in next chunks.

**Study Notes**
- Prioritize resolving all `fuzzy` entries and validating placeholder integrity.
- Run gettext checks (`msgfmt --check`) after edits.
- Compare against current POT for drift and re-merge before content polishing.
- Continue analysis with chunks `00002` and `00003` to assess completion and unresolved sections.
