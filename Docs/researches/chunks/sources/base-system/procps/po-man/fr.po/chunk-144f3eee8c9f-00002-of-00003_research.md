## CHUNK: `sources/base-system/procps/po-man/fr.po` (bytes 262144–524288)

**Purpose**
- French gettext catalog for procps manpages, mainly `top(1)` in this chunk (plus tail of `ps(1)`).
- Maps English `msgid` strings to French `msgstr` for localized manual output.

**Important symbols / configuration**
- Core PO constructs: `msgid`, `msgstr`, source refs (`#: ../top/top.1:<line>`), and flags like `#, no-wrap`.
- Heavy roff/man macro content must be preserved: `B<>`, `I<>`, `E<lt>...E<gt>`, `\\*(...)`, escaped sequences, and inline tables.
- Defines many reusable doc strings via `ds` macros (`Em`, `WE`, `CL`, `SA`, `TA`, etc.), then uses them throughout `top(1)`.
- Contains some untranslated entries (`msgstr ""`) and obsolete historical entries (`#~ msgid ...`).

**Dependencies**
- Depends on procps manpage sources (`../top/top.1`, `../ps/ps.1`) and gettext/manpage localization tooling.
- Render correctness depends on groff/man parser behavior; placeholder/macro integrity is required.

**Integration role**
- Feeds French manpage generation/runtime localization for procps in distro packaging.
- This chunk specifically carries most of `top(1)` user-facing docs: CLI options, interactive keys, filtering/searching, config files, secure mode, and troubleshooting.

**Risks**
- Placeholder drift: changing/removing roff tokens (`\\*(XX`, `B<>`, `E<lt>`) can break rendering or semantics.
- `no-wrap` blocks/tables are fragile; reflow can corrupt layout.
- Empty `msgstr` causes English fallback and inconsistent localization.
- Potential semantic mismatch risk in technical lines (units, kernel versions, operators) if translation diverges from `msgid`.

**Study notes**
- Audit priority: untranslated `msgstr ""`, formatting-token parity, and technical-value parity (units, limits, key bindings).
- Validate that translated field names/commands still match what users type in `top` (`o/O`, `u/U`, `E/e`, filter syntax).
- Keep obsolete `#~` entries separate from active maintenance focus.
