# Research: sources/desktop/gtk/po/eu.po

Source group: `group-010651-3edd58abb00d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/eu.po`

**Purpose**
- Basque (`eu`) gettext catalog for GTK/GDK/GSK and GTK tools; maps English `msgid` UI/error strings to Basque `msgstr`.
- Covers runtime UI text, diagnostics, accessibility roles, printing dialogs, file chooser flows, inspector labels, and CLI tool messages.

**Important symbols/configuration**
- Header metadata defines catalog identity and lifecycle: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team.
- `Language: eu` and `Plural-Forms: nplurals=2; plural=(n != 1);` control plural selection logic.
- `msgctxt` is heavily used (`keyboard label`, `accessibility`, `printer option`, etc.) to disambiguate identical English strings by UI context.
- Format-sensitive entries use `c-format` and positional placeholders (`%s`, `%d`, `%u`, `%1$s/%2$s`) that must be preserved exactly.
- Special control strings are present and must remain semantically constrained (`calendar:week_start:*`, `calendar:MY|YM`, `default:mm|default:inch`, protocol literals like `ftp://`).

**Dependencies**
- Depends on gettext tooling and GTK i18n pipeline (`xgettext/msgmerge/msgfmt` style flow) for extraction, merge, and binary `.mo` compilation.
- Coupled to source callsites referenced by `#:` comments across `gdk/*`, `gtk/*`, `gsk/*`, `tools/*`, and UI XML (`gtk/ui/*`).

**Integration role**
- Provides locale-specific text for nearly all GTK user-facing surfaces in this snapshot, including platform backends (X11/Wayland/Win32/macOS), rendering stack, printing backends (CUPS/CPDB/file), and developer tools.
- Acts as the Basque localization layer consumed at runtime when the process locale resolves to `eu`.

**Risks**
- Placeholder/format drift risk: any mismatch in `%` tokens, argument order, or plural branches can cause runtime formatting errors.
- Context-collision risk: identical `msgid` in different `msgctxt` domains can be mistranslated if context is ignored during edits.
- Semantic-token risk: translating constrained tokens incorrectly (calendar/unit/protocol/control markers) can break behavior, not just wording.
- Large catalog breadth raises regression risk during upstream msgid churn; stale/obsolete entries (`#~`) indicate ongoing evolution.
- A few entries look suspicious from a QA perspective (for example duplicated time pattern text), worth targeted validation.

**Study notes**
- Prioritize QA on `c-format` entries, pluralized messages, and keyboard accelerator labels (`_` mnemonics, short key names).
- Review non-translatable literals and pseudo-config strings first; these are high-impact correctness points.
- Treat trailing obsolete block as historical context only; active quality work should focus on non-`#~` entries synced to current POT.

