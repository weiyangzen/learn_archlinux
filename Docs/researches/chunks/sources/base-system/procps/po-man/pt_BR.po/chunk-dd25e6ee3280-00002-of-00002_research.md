## `sources/base-system/procps/po-man/pt_BR.po` (chunk `00002/00002`)

**Purpose**
- Gettext PO catalog for Brazilian Portuguese man-page localization in `procps` (`po-man` set).
- This chunk is the latter part of `top(1)` docs (sections 2a through 9), covering runtime display semantics, field definitions, interactive commands, config files, and troubleshooting text.

**Important symbols / configuration content**
- Standard PO units: `msgid` (English source), `msgstr` (pt_BR translation), source anchors like `#: ../top/top.1:<line>`.
- Translation state markers: `#, fuzzy` (needs review), many empty `msgstr ""` entries (untranslated).
- Obsolete entries at end use `#~ msgid/msgstr` (historical strings kept by gettext tooling).
- Heavy use of roff/procps macro tokens in strings (`\*(PU`, `\*(SA`, `\*(CI`, etc.) and inline key notation (`B<...>`, `E<lt>...E<gt>`), which must remain structurally valid.
- Documents key config paths/behavior for `top`:
  - Personal rcfile under XDG or legacy dotfile pattern.
  - System defaults file `topdefaultrc` in `/etc/`.
  - Restriction file `toprc` in `/etc/` (secure mode + delay).

**Dependencies**
- GNU gettext workflow (`msgmerge`, `msgfmt`, translators/editors) and manpage generation pipeline in procps.
- Upstream `top.1` source text; line references imply tight coupling to upstream content revisions.
- Roff formatting expectations: escaped macros and markup tokens must survive translation unchanged.

**Integration role**
- Provides localized `top(1)` manual text for pt_BR users, including:
  - CPU/memory/task field semantics.
  - Interactive command behavior (`f/F`, `o/O`, `S`, `V/v`, `Y`, `Z`, etc.).
  - Advanced features (alternate display mode, filtering/searching, inspect entries, secure restrictions).
- If entries are missing/fuzzy, output likely falls back to English or mixed-language man content.

**Risks**
- Coverage gap: large number of untranslated `msgstr ""` entries in this chunk.
- Quality risk: fuzzy/inaccurate translations present (example: `RUSER` line’s translation is semantically wrong).
- Format fragility: accidental edits to roff/gettext tokens can break rendering or semantic links in the manpage.
- Drift risk: upstream `top.1` changes can invalidate older translations and increase fuzzy/obsolete churn.

**Study notes**
- This chunk is operationally rich: it doubles as end-user behavior spec for `top`, not just prose.
- High-value review targets:
  - All `#, fuzzy` entries first.
  - Strings containing markup/macros and command key syntax.
  - Security/config sections (`/etc/toprc`, inspect `pipe/file` entries) where mistranslation can mislead admins.
- Since this is chunked view only, global PO metadata (headers/plural forms/catalog-wide consistency) is not assessable here.
