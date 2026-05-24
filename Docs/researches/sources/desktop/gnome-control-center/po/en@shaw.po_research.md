# Research: sources/desktop/gnome-control-center/po/en@shaw.po

Source group: `group-010165-58746671e9a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/en.po`
- **Purpose:** English gettext catalog for GNOME Control Center strings. It mostly mirrors source `msgid` text (many empty `msgstr`), serving as a translation/template artifact and extraction target.
- **Important symbols/config:** PO header (`POT-Creation-Date: 2011-01-25`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `#, fuzzy`), `msgctxt` usage (e.g., proxy method/balance/volume), plural blocks (`msgid_plural` + `msgstr[n]`), and format flags (`c-format`, `no-c-format`).
- **Dependencies:** GNU gettext/msgfmt/msgmerge toolchain; strings are extracted from C sources, `.ui` files, `.desktop` metadata, schemas, and panel modules.
- **Integration role:** Central i18n surface for many settings panels (background, display, keyboard, network, power, sound, users, etc.); also includes searchable keywords for shell discovery (`"Wallpaper;Screen;"`, `"Network;Wireless;IP;LAN;"`, etc.).
- **Risks:**  
  - Empty `msgstr` entries can hide translation drift until merge/QA time.  
  - Placeholder/markup safety (`%s`, `%d`, `%a`, `%R`, `<b>...</b>`, accelerators with `_`) is critical; mismatch can break runtime UI text.  
  - Keywords and accessibility labels are easy to regress silently.
- **Study notes:** Validate with `msgfmt -cv`; audit plural/context/accelerator consistency; cross-check high-risk strings (errors, auth, destructive actions) and search keywords.

## `sources/desktop/gnome-control-center/po/en@shaw.po`
- **Purpose:** Shavian-script English locale catalog (`Language: en@shaw`) for GNOME Control Center, providing translated UI text in Unicode Shavian.
- **Important symbols/config:** UTF-8 Shavian `msgstr` data, many `#, fuzzy` markers, plural rules (`nplurals=2`), and numerous legacy source references (`../capplets/...`) indicating an older control-center layout.
- **Dependencies:** Same gettext pipeline, plus runtime font/rendering support for Shavian Unicode codepoints and locale handling for `en@shaw`.
- **Integration role:** Niche locale pack for accessibility/linguistic experimentation; covers broad desktop settings vocabulary including dialogs, keybindings, display, themes, networking, and shell text.
- **Risks:**  
  - Staleness/version skew: references include older capplet-era paths not matching newer panel structure.  
  - Fuzzy entries and partial untranslated technical terms (e.g., product names/identifiers) may produce mixed-script UI.  
  - Format/markup/accelerator mismatches remain high-risk in such a large catalog.
- **Study notes:** Prioritize msgmerge freshness against current POT, clear/resolve fuzzy entries, run `msgfmt -cv`, and manually spot-check accelerator keys and format specifiers in high-frequency dialogs.

