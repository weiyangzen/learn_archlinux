# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/fur.po

Source group: `group-024820-3bd14a729f97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/eo.po`
- **Purpose:** Esperanto localization catalog for `gst-plugins-base` runtime/CLI strings (device errors, codec/type labels, playbin controls, plugin-install UX).
- **Important symbols/configuration:** Standard Gettext structure (`msgid`/`msgstr`), `#, c-format` placeholders (`%s`, `%d`, `%.2f`), `#, fuzzy` markers, plural rule `nplurals=2; plural=(n != 1);`.
- **Dependencies/integration role:** Consumed by GStreamer i18n at runtime; built/validated by gettext tooling (`msgfmt`-style checks). Directly affects user-facing diagnostics/help text.
- **Risks:** Header is older (`PO-Revision-Date: 2023`) than POT (`2026-01-25`); multiple untranslated and fuzzy entries indicate fallback-to-English and possible semantic drift.
- **Study notes:** Prioritize fuzzy/empty strings in newer feature areas (GL errors, plugin installer flow, playbin3 options) and verify `c-format` placeholder parity.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/es.po`
- **Purpose:** Spanish localization for the same shared GStreamer message set.
- **Important symbols/configuration:** Updated header (`PO-Revision-Date: 2026-01-15`), plural rule `nplurals=2; plural=(n!=1);`, many format strings using positional parameters (for reordered `%1$d/%2$s`).
- **Dependencies/integration role:** High-quality target locale likely used as a near-reference for current msgids.
- **Risks:** A few fuzzy/wording issues remain (e.g., some technical nouns translated awkwardly); minor typo-level issues can still hurt polish.
- **Study notes:** Run strict placeholder and terminology checks (`pad`, `sink`, `pipeline`) rather than broad completeness work.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/eu.po`
- **Purpose:** Basque localization file for `gst-plugins-base`.
- **Important symbols/configuration:** Very old catalog metadata (`Project-Id-Version 0.10.26.2`, `PO-Revision-Date: 2010`), many `#, fuzzy` flags and many empty `msgstr`.
- **Dependencies/integration role:** Still participates in build/runtime locale selection but appears largely legacy.
- **Risks:** High: substantial untranslated modern strings, outdated terminology, and potentially mismatched semantics for newer playbin/plugin/GL messages.
- **Study notes:** Treat as backlog-heavy modernization; first pass should be completeness and fuzzy resolution before style polish.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/fi.po`
- **Purpose:** Finnish localization catalog for GStreamer base plugin messages.
- **Important symbols/configuration:** Old revision (`2010`), plural rule for Finnish (`n != 1`), heavy fuzzy/empty sections in newer msgids.
- **Dependencies/integration role:** Impacts end-user Finnish diagnostics and CLI help.
- **Risks:** High staleness similar to `eu.po`; likely English fallback in many newer paths and inconsistent terminology over time.
- **Study notes:** Focus on filling post-2010 additions (plugin installer states, newer playback controls/options, metadata keys) and clearing fuzzy entries safely.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/fr.po`
- **Purpose:** French localization for the shared message catalog.
- **Important symbols/configuration:** Recent-ish (`PO-Revision-Date: 2023`), plural rule `plural=n>1`, broad coverage with fewer gaps than older locales.
- **Dependencies/integration role:** Core tier locale for production UX; many strings are fully localized and technically precise.
- **Risks:** Some newer strings remain empty/fuzzy (notably parts of plugin-installation flow and select newer labels), causing mixed-language UX.
- **Study notes:** Incremental maintenance candidate: patch untranslated new msgids and verify consistency for technical terms (`sink`, `pipeline`, `EOS` handling text).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/fur.po`
- **Purpose:** Friulian localization for `gst-plugins-base`.
- **Important symbols/configuration:** Modern revision (`2024-10-03`), good overall coverage, standard plural rule (`n != 1`), limited fuzzy markers.
- **Dependencies/integration role:** Good-quality small-locale pack integrated into same gettext pipeline.
- **Risks:** A few untranslated newer strings remain (e.g., some plugin-install related entries), plus isolated fuzzy translations.
- **Study notes:** Low-to-medium effort completion pass should bring this close to fully current.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/gl.po`
- **Purpose:** Galician localization file.
- **Important symbols/configuration:** Old revision (`2012`), many fuzzy lines and large untranslated tail for newer options/status strings.
- **Dependencies/integration role:** Active locale artifact but functionally outdated against 2026 POT.
- **Risks:** High fallback-to-English rate in modern command options and runtime notifications; technical phrasing may be inconsistent.
- **Study notes:** Needs broad refresh similar to `eu.po`/`fi.po`: completeness first, then terminology normalization.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/hr.po`
- **Purpose:** Croatian localization catalog.
- **Important symbols/configuration:** Very current (`PO-Revision-Date: 2026-01-07`), Croatian plural rule with 3 forms, extensive and detailed translations.
- **Dependencies/integration role:** Strong up-to-date locale likely aligned with latest msgids and options.
- **Risks:** Low; only isolated fuzzy marker(s) visible. Main risk is subtle terminology consistency, not coverage.
- **Study notes:** Use as a modern comparison point for newer strings (plugin installer and playbin controls).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/hu.po`
- **Purpose:** Hungarian localization for GStreamer base plugin messages.
- **Important symbols/configuration:** Last revised `2022`; plural rule `n != 1`; mostly complete core set with some fuzzy/empty newer entries.
- **Dependencies/integration role:** Mature locale with decent baseline quality.
- **Risks:** Medium: missing translations in newer plugin-install/status and option strings can produce partial English UI.
- **Study notes:** Targeted delta update against 2026 POT should be sufficient; enforce placeholder/format checks on all `c-format` items.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/id.po`
- **Purpose:** Indonesian localization catalog.
- **Important symbols/configuration:** Recent revision (`2024-03-07`), plural rule `nplurals=1`, generally complete translations across runtime/CLI areas.
- **Dependencies/integration role:** Good operational locale with broad coverage of current message domains.
- **Risks:** A small set of newer strings remains untranslated (notably some plugin-install/metadata lines), and a few technical term choices may need consistency review.
- **Study notes:** Maintenance is mostly incremental: fill remaining blanks and run automated format/placeholder validation.

