# Research: sources/desktop/gtk/gtk/emoji/ms.data

Source group: `group-010590-e29df3f98225`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/emoji/ms.data`

### Purpose
`ms.data` is the Malay (`ms`) emoji dataset used by GTK’s emoji chooser for localized names/keywords and search matching. It is a compiled binary `GVariant` blob (not plain text source).

### Important symbols / configuration
- Binary schema (from converter docs/code): `a(aussasasu)`  
  - `au`: emoji codepoint sequence (with special handling markers)
  - `s`: English label
  - `s`: localized label (Malay)
  - `as`: English tags
  - `as`: localized tags
  - `u`: emoji group ID (`0..9`)
- Group IDs map to major emoji categories (smileys, people/body, animals/nature, … flags).
- Tone/presentation handling uses sentinel values in codepoint arrays (`0` and `0x1F3FB`) interpreted at render time.

### Dependencies
- Produced by converter: [convert-emoji.c](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/gtk/emoji/convert-emoji.c)
- Input source described in [README.md](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/gtk/emoji/README.md) (emojibase JSON / CLDR-derived data).
- Loaded through GTK resource APIs in [gtkemojichooser.c](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/gtk/gtkemojichooser.c).
- Packaged via [gresource.xml.in](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/gtk/emoji/gresource.xml.in) into `/org/gtk/libgtk/emoji/ms.data`.

### Integration role
- Runtime lookup path pattern: `/org/gtk/libgtk/emoji/<lang>.data`.
- `GtkEmojiChooser` chooses language from default Pango language, tries full locale, then base locale, then English fallback.
- `ms.data` specifically enables Malay emoji search terms and display labels without changing core chooser logic.

### Risks
- Manual edits are high-risk (binary format); corruption can break variant parsing/loading.
- Locale coverage drift: if `ms.data` is not regenerated when upstream emoji/keywords change, Malay search quality degrades.
- Tag quality/consistency issues directly affect search recall/precision for Malay users.
- Packaging risk: if `ms.gresource` is missing at install time, runtime falls back to English.

### Study notes
- Treat this as generated artifact; edit upstream JSON or converter pipeline, then regenerate.
- Validate with chooser search behavior in Malay locale (`ms` / `ms-*`) rather than raw file diff only.
- Keep schema compatibility with `a(aussasasu)` and chooser parsing expectations.

