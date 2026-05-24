# Research: sources/desktop/gnome-control-center/po/cy.po

Source group: `group-010163-4b28deef29f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/cy.po`

**Purpose**
- Welsh (`cy`) gettext catalog for `gnome-control-center` (GNOME 2-era), translating UI, error dialogs, schema descriptions, and accessibility/system-setting strings across many control-center modules.

**Important symbols / configuration**
- Standard PO header metadata is present (`Project-Id-Version`, revision/translator/team, UTF-8 encoding).
- Plural rule is explicitly set: `nplurals=2; plural=(n == 2) ? 1 : 0;` (important for Welsh plural handling).
- Core translation units are `msgid`/`msgstr`; pluralized entries use `msgid_plural` + `msgstr[0..1]`.
- Source references (`#:`) map strings to C, Glade, desktop, and schema files.
- Obsolete entries are retained with `#~`, indicating historical strings no longer in active template.

**Dependencies**
- Gettext PO toolchain (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Tight coupling to GNOME components visible in referenced paths/strings: capplets, `gnome-settings-daemon`, GConf schemas, XKB/XRandR, Glade UI resources.
- Translation correctness depends on source format conventions: C `printf` placeholders, Pango/HTML-like markup, and mnemonic underscores.

**Integration role**
- Acts as a cross-cutting localization layer for nearly every control-center surface: keyboard/mouse/display/sound/theme/network/accessibility/default apps/windows/font/background.
- Also localizes settings-daemon warnings and schema descriptions, so it affects both interactive UI and configuration-facing text.

**Risks**
- Terminology consistency risk is explicitly flagged by translators in comments (notably key-related terms and wording choices), which can cause UX inconsistency.
- High regression risk from placeholder or markup mismatch (`%s/%d`, `<b>`, `<small>`, etc.) and mnemonic underscore collisions.
- Catalog appears dated (2006 metadata), so strings may lag newer source behavior; obsolete `#~` entries confirm historical drift.
- Some translations may contain minor linguistic/typo issues that do not break runtime but reduce polish.

**Study notes**
- When validating, prioritize: placeholder parity, plural-form correctness, and markup/mnemonic integrity.
- Use translator comments at the top as lexical guidance; they document known ambiguity areas.
- For modernization work, compare against current POT and review high-impact modules first (accessibility, keybindings, daemon error prompts) because these are user-critical and technically dense.

