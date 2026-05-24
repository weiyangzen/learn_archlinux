# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/POTFILES

Source group: `group-024819-51178db05867`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/LINGUAS`
- **Purpose:** Declares the set of locale catalogs to build/install for `gst-plugins-base` translations.
- **Important symbols/config:** Space-separated language codes (`af`, `ar`, …, `zh_CN`); this list is the inclusion gate for PO processing.
- **Dependencies:** GNU gettext/intltool/meson i18n flow reads this file to decide which `.po` files become compiled catalogs.
- **Integration role:** Controls which localized strings are available at runtime for plugin/tool messages.
- **Risks:** Missing code here silently excludes an otherwise valid `.po`; stale entries can reference missing files.
- **Study notes:** Treat as authoritative locale inventory; diff this first when adding/removing language support.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/POTFILES`
- **Purpose:** Source-file manifest for message extraction into the POT template.
- **Important symbols/config:** Paths to C sources (`gst-play.c`, `gst-device-monitor.c`, playback/audio/tag libs, etc.) that contain translatable strings.
- **Dependencies:** `xgettext`/gettext extraction pipeline; correctness depends on these paths matching real source layout.
- **Integration role:** Defines translation surface; only strings from listed files appear in POT/PO catalogs.
- **Risks:** Omitted files create untranslated UI/errors; obsolete paths break extraction or reduce coverage.
- **Study notes:** Good map of user-facing text origins (notably playback CLI and plugin diagnostics).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/af.po`
- **Purpose:** Afrikaans catalog for plugin/tool messages.
- **Important symbols/config:** Very old header (`PO-Revision-Date: 2004`), many `#, fuzzy`, many empty `msgstr`.
- **Dependencies:** Tied to current POT (`2026-01-25`), but translation content predates most modern strings.
- **Integration role:** Provides localized runtime errors/help where translated; otherwise falls back to source language.
- **Risks:** High untranslated/fuzzy rate, stale terminology, potential placeholder/semantic drift over time.
- **Study notes:** Candidate for major refresh; prioritize removing `fuzzy` and filling empty critical playback/device errors.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/ar.po`
- **Purpose:** Arabic translation catalog.
- **Important symbols/config:** Recent metadata (`PO-Revision-Date: 2026-01-11`), `Plural-Forms: nplurals=6`, broad message coverage.
- **Dependencies:** Depends on correct plural handling and format placeholders (`c-format`) in gettext runtime.
- **Integration role:** High-quality localization for CLI/player/device/plugin diagnostics in Arabic.
- **Risks:** A few fuzzy remnants (e.g., some photography-tag lines) can still reduce confidence.
- **Study notes:** Strong baseline locale; mostly maintenance-level work (fuzzy cleanup/regression checks).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/az.po`
- **Purpose:** Azerbaijani translation catalog.
- **Important symbols/config:** Legacy header (`PO-Revision-Date: 2004`), extensive empty `msgstr`, many fuzzy entries.
- **Dependencies:** Current POT is much newer than translation state.
- **Integration role:** Partial localization only; significant fallback to untranslated strings expected.
- **Risks:** Very high staleness and incomplete coverage; likely inconsistent terminology across old/new strings.
- **Study notes:** Needs full modernization pass; validate all `%` placeholders while filling missing strings.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/bg.po`
- **Purpose:** Bulgarian translation catalog.
- **Important symbols/config:** Recent (`PO-Revision-Date: 2026-01-08`), plural rule present, broad and mostly complete translations.
- **Dependencies:** Uses gettext plural and format handling; aligned with modern POT.
- **Integration role:** Near-complete localized UX for GStreamer base plugin messages.
- **Risks:** Isolated fuzzy lines remain; minor terminology issues possible in niche metadata tags.
- **Study notes:** Low-risk locale; focus on fuzzy elimination and spot QA for technical media terms.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/ca.po`
- **Purpose:** Catalan translation catalog.
- **Important symbols/config:** Older revision (`2012`), many fuzzy/empty entries in newer message blocks.
- **Dependencies:** New POT additions since 2012 drive large untranslated surface.
- **Integration role:** Mixed coverage: legacy strings translated, newer playback/plugin-install strings often missing.
- **Risks:** Inconsistent user experience and fallback language switching during runtime.
- **Study notes:** Prioritize recent command/help/error strings (`gst-play` era additions) before long-tail metadata tags.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/cs.po`
- **Purpose:** Czech translation catalog.
- **Important symbols/config:** Mid-age revision (`2017`), includes plural forms, partial coverage of newer entries.
- **Dependencies:** Gettext plural logic and `c-format` consistency required.
- **Integration role:** Solid baseline localization with gaps in newer options/messages.
- **Risks:** Some fuzzy/untranslated strings (notably newer playback/plugin-install text) can leak English output.
- **Study notes:** Incremental refresh is feasible; start with empty `msgstr` in CLI/status paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/da.po`
- **Purpose:** Danish translation catalog.
- **Important symbols/config:** Revision from `2020`, translator notes present, partial fuzzy/untranslated newer strings.
- **Dependencies:** Depends on POT sync and placeholder correctness.
- **Integration role:** Good general localization for core runtime messages; newer feature text may be incomplete.
- **Risks:** Drift in recently introduced options/messages; occasional fuzzy semantics.
- **Study notes:** Moderate maintenance target; close gaps around playbin3/newer control/help strings.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/de.po`
- **Purpose:** German translation catalog.
- **Important symbols/config:** Very recent (`2026-01-24`), comprehensive coverage, plural forms and formatting handled.
- **Dependencies:** Standard gettext runtime; strong alignment with current POT.
- **Integration role:** High-completeness locale for end-user diagnostics, controls, and metadata labels.
- **Risks:** Minor fuzzy residue only; otherwise low operational risk.
- **Study notes:** Reference-quality locale for terminology consistency checks in other languages.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/el.po`
- **Purpose:** Greek translation catalog.
- **Important symbols/config:** Old revision (`2012`), many fuzzy and blank newer strings.
- **Dependencies:** Significant mismatch versus 2026 POT.
- **Integration role:** Partial localization; modern features/messages likely fall back to source language.
- **Risks:** High incompleteness and terminology drift; user-facing inconsistency in mixed-language output.
- **Study notes:** Requires substantial update; prioritize high-frequency playback/device/plugin-error paths first.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/en_GB.po`
- **Purpose:** British English locale override catalog.
- **Important symbols/config:** Very old (`2004`), many fuzzy/empty entries; limited active en_GB-specific substitutions.
- **Dependencies:** If untranslated, gettext generally falls back to source `msgid` (often already English).
- **Integration role:** Intended for regional wording, but currently offers minimal effective divergence from default English.
- **Risks:** Stale overrides can preserve outdated phrasing; low functional risk, moderate localisation-quality risk.
- **Study notes:** Decide whether to modernize for UK style consistency or de-prioritize due to low functional impact.

