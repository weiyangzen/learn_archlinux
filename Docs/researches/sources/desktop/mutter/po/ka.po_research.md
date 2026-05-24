# Research: sources/desktop/mutter/po/ka.po

Source group: `group-011597-b6c19b43f67f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/ja.po`

- **Purpose**: Japanese gettext catalog for Mutter UI/CLI/runtime messages, keybinding labels, GSettings schema descriptions, MDK UI strings, and error/status text.
- **Important symbols/configuration**:
  - PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ja`, `Plural-Forms: nplurals=1; plural=0;`.
  - `X-DamnedLies-Scope: partial` indicates incomplete translation scope.
  - Uses `msgctxt`, `c-format`, and source references (`#:`) to preserve context/format safety.
- **Dependencies**:
  - GNU gettext tooling (`msgfmt`, merge/update workflow).
  - Upstream message sources in XML schemas/UI files/C sources (`data/*.xml`, `*.gschema.xml.in`, `src/*`, `mdk/*`).
- **Integration role**:
  - Loaded at runtime for Japanese locale via gettext domain.
  - Provides localized strings consumed by GNOME Settings shortcuts UI, Mutter compositor runtime messages, and Mutter Development Kit UI.
- **Risks**:
  - At least one untranslated active entry (`Enable experimental features` long description has empty `msgstr`), causing English fallback.
  - Large volume of `#~` obsolete strings can hide real regressions during manual review.
  - Placeholder/mnemonic correctness (`%s/%d`, `_` accelerators) must remain exact.
- **Study notes**:
  - Compare against `.pot`/current master to identify missing active entries beyond the visible empty `msgstr`.
  - Prioritize review of security/Wayland/Xwayland descriptions and long schema help text for consistency.
  - Keep an eye on terminology consistency (`workspace`, `monitor`, `compositor`, `privacy screen`).

## `sources/desktop/mutter/po/ka.po`

- **Purpose**: Georgian gettext catalog for the same Mutter surfaces (navigation/window/system actions, schema docs, MDK UI, runtime and error strings).
- **Important symbols/configuration**:
  - Header: `Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Includes newer Wayland-related entries such as Xwayland scaling factor (`Configure the Xwayland scaling factor`).
  - Uses `c-format`, `msgctxt`, and source mapping like the Japanese file.
- **Dependencies**:
  - Same gettext and upstream source-file extraction chain.
  - Tight coupling to exact source msgids from `data/*`, `src/*`, `mdk/*`.
- **Integration role**:
  - Georgian localization for compositor behavior descriptions, keyboard shortcut metadata, and UI text exposed in GNOME/Mutter tooling.
- **Risks**:
  - Several long technical translations read machine-like/awkward (notably Xwayland grab/endianness paragraphs), risking user misunderstanding.
  - Mixed terminology quality and occasional grammar issues can reduce trust in admin/security-facing settings text.
  - Obsolete/fuzzy legacy blocks are extensive; can distract from active-strings QA.
- **Study notes**:
  - Run focused linguistic QA on long security-sensitive schema descriptions first.
  - Validate format placeholders and accelerator markers after any edits.
  - Cross-check active entries against current template to ensure coverage parity and avoid silent English fallback.

