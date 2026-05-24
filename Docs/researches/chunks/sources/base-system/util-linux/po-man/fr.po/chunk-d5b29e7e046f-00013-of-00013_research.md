### `sources/base-system/util-linux/po-man/fr.po` (chunk `d5b29e7e046f-00013-of-00013`)

**Purpose**
- French localization catalog for util-linux manpages (`msgid` English source, `msgstr` French translation).
- This tail chunk is dominated by **obsolete/commented entries** (`#~`) and many **fuzzy** updates (`#, fuzzy`), mostly for commands from `scriptreplay` through `whereis`, plus `libuuid` API pages.

**Important symbols / configuration**
- `#~`: obsolete translation units kept for history/merge context.
- `#, fuzzy`: translation needs review after source text changed.
- `msgid` / `msgstr`: canonical gettext mapping.
- Extensive troff/man escaping in strings (`E<.UR ...>`, `\(aq`, `\(cq`, `\(rs`, etc.), which must remain syntactically valid.
- High option-surface vocabulary appears here (e.g., `sfdisk --lock/--no-reread`, `unshare --map-root-user`, `umount --lazy`, `swapon --discard=*`, `taskset --cpu-list`), so translation precision matters for CLI semantics.

**Dependencies**
- Gettext/PO tooling (`msgmerge`, `msgfmt`-style validation) and util-linux manpage localization pipeline.
- Manpage/troff rendering expectations: escaped macros and inline formatting tokens must survive translation intact.

**Integration role**
- Acts as localized documentation content for French manpages in util-linux package builds/distributions.
- Obsolete/fuzzy units influence translator workflow and merge quality even if not emitted directly in final compiled catalogs.

**Risks**
- Heavy fuzzy/obsolete density suggests drift from current upstream man sources.
- Escape/macro corruption risk is high (broken quoting, malformed `E<...>` sequences, accidental punctuation/spacing changes around option tokens).
- Mixed old/new phrasing for the same option names may cause inconsistent docs across commands.

**Study notes**
- Prioritize auditing non-obsolete active entries adjacent to this region; this chunk mostly preserves historical deltas.
- Run strict PO validation and grep for malformed troff escapes before accepting updates.
- For semantic review, focus first on safety-critical command docs in this chunk (`sfdisk`, `umount`, `unshare`, `swapon`, `switch_root`).
