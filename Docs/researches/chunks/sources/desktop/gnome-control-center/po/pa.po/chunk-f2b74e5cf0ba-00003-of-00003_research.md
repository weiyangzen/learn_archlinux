### CHUNK `chunk-f2b74e5cf0ba-00003-of-00003`  
**Source:** `sources/desktop/gnome-control-center/po/pa.po` (bytes `524288-676946`)

**Purpose**
- This chunk is a Punjabi (`pa`) GNU gettext PO segment for GNOME Control Center UI text.
- It is dominated by **obsolete entries** (`#~ msgid` / `#~ msgstr`), preserving older translations no longer active in current catalogs.

**Important symbols / localization structures**
- `#~`: marks deprecated/removed translation units.
- `msgctxt`: disambiguates identical English strings by UI context (e.g., `"notifications"`, `"Sound event"`).
- `msgid_plural` with `msgstr[0]`, `msgstr[1]`: plural handling.
- Format placeholders: `%s`, `%d`, `%i`, `%.0lf%%`, `%a %R` etc. must remain spec-compatible.
- UI accelerator markers `_` and mnemonics in labels (e.g., `_Settings...`).
- Embedded markup and escaped text: `<b>...</b>`, `<span ...>`, `\n`, and option lists.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime i18n loader.
- GNOME/GTK UI code that binds these msgids at runtime.
- Historical references to legacy stacks (GConf, XRandR helpers, old sound/theme tools) show past module dependencies.

**Integration role**
- Acts as localization history and fallback reference for removed GNOME Control Center strings.
- Likely not compiled into active runtime output when obsolete entries are excluded, but useful during translation recovery/merges.

**Risks**
- High maintenance noise: very large obsolete block can hide active translation issues.
- Placeholder/markup drift risk if obsolete strings are reactivated without validation.
- Terminology inconsistency over eras (legacy GNOME 2/early GNOME 3 wording mixed with newer strings).
- Some entries include accessibility/security messaging; stale translations could mislead if restored blindly.

**Study notes**
- For active-locale quality, prioritize non-`#~` entries elsewhere in `pa.po`.
- If cleanup is planned, separate obsolete inventory first, then validate placeholders and mnemonic collisions in active strings.
- This chunk is strong evidence the file preserves long-term translation history, not just current UI surface.
