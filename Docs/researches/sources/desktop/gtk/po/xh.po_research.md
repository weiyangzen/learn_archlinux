# Research: sources/desktop/gtk/po/xh.po

Source group: `group-010710-5a758d6a3632`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/wa.po` (Walloon)

**Purpose**
- GTK/GDK localization catalog for locale `wa` (Walloon), translating UI strings, diagnostics, print/file dialogs, input methods, and paper-size labels.
- Acts as a gettext `.po` resource mapping `msgid` (upstream English) to `msgstr` (Walloon).

**Important symbols / configuration**
- Header metadata: `Language: wa`, `Plural-Forms: nplurals=2; plural=n > 1;`, UTF-8 encoding.
- Uses `msgctxt` heavily (`keyboard label`, `Stock label`, `paper size`, etc.) to disambiguate same English source text by UI context.
- Contains pluralized entries (`msgid`/`msgid_plural` with indexed `msgstr[n]`).
- Many `#, fuzzy` markers and many empty `msgstr ""` entries indicate incomplete/uncertain translations.
- Keeps many historical `#~` obsolete entries, useful for migration/history but not active at runtime.

**Dependencies**
- Depends on GNU gettext semantics (`msgid`, `msgstr`, contexts, plural rules, `c-format` placeholders).
- Bound to GTK/GDK source references (`gdk/*.c`, `gtk/*.c`, print backends, tests) shown in `#:` comments.
- Placeholder correctness depends on format strings (`%s`, `%d`, `%H:%M`, etc.) matching source expectations.

**Integration role**
- Loaded when runtime locale resolves to Walloon; provides user-facing strings across core GTK widgets/dialogs.
- Influences UX consistency in keyboard labels, print/file chooser behavior text, accessibility/tooltips, and error reporting.

**Risks**
- Staleness: `POT-Creation-Date` 2010 while revision is older; likely drift from source catalog.
- Untranslated/fuzzy entries can cause mixed-language UI.
- Format/placeholder mismatch risk in `c-format` entries can break rendering or produce runtime warnings.
- Large obsolete block may complicate maintenance/review noise.

**Study notes**
- Prioritize QA with `msgfmt --check` and fuzzy/untranslated audits.
- Review high-impact areas first: file chooser, printing, authentication, error dialogs.
- Validate plural behavior (`n > 1`) against actual Walloon grammar expectations used by project.

---

## FILE: `sources/desktop/gtk/po/xh.po` (Xhosa)

**Purpose**
- GTK/GDK localization catalog for locale `xh` (Xhosa), covering the same broad UI/domain surface as `wa.po`.
- Provides translated strings for command-line options, widget labels, dialogs, errors, print stack, and input modules.

**Important symbols / configuration**
- Header metadata: `Language: xh`, `Plural-Forms: nplurals=2; plural=n!=1;`, UTF-8 encoding.
- Extensive use of `msgctxt` to separate semantic contexts (keyboard/stock labels, recent menu labels, paper sizes).
- Contains many empty translations and `#, fuzzy` entries; translation completeness appears partial.
- Includes many obsolete `#~` strings from older GTK message sets.

**Dependencies**
- Same gettext mechanics and validation constraints as other GTK `.po` files.
- Tightly coupled to upstream GTK message IDs and referenced source locations.
- Requires strict placeholder parity for `c-format` strings and plural blocks.

**Integration role**
- Supplies localized UX text when `xh` locale is active, across GTK core components and backend-specific dialogs (CUPS, file backend, Win32 messages, etc.).
- Helps locale-specific interaction quality in core flows (open/save, print, settings, status/error feedback).

**Risks**
- Aging catalog (`PO-Revision-Date` 2005) versus 2010 POT indicates likely translation lag.
- Fuzzy/empty entries increase inconsistent language output.
- Potential translator-intent issues (some strings appear semantically off in places) can reduce clarity.
- Obsolete payload increases maintenance burden and makes diffs noisier.

**Study notes**
- Run automated checks (`msgfmt --check`, untranslated/fuzzy reports) before functional validation.
- Focus manual review on format-sensitive and safety-critical text (errors, auth prompts, print/job controls).
- If modernizing, split effort: 1) correctness/placeholder fixes, 2) coverage expansion, 3) pruning obsolete history if workflow allows.

