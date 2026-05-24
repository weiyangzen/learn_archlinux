# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/POTFILES.skip

Source group: `group-024513-d3f2f31c9b22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/LINGUAS`
- **Purpose:** Declares enabled translation locales for this gettext domain.
- **Important symbols/config:** Space-separated locale codes (`af`, `ar`, …, `zh_TW`).
- **Dependencies:** Read by gettext/meson i18n flow to decide which `.po` files to build/install.
- **Integration role:** Controls language coverage shipped for `gst-plugins-bad-1.0`.
- **Risks:** Missing locale here means existing `.po` won’t be built; stale list can hide new translation files.
- **Study notes:** Includes both regional variants and generic locales (e.g., `en_GB`, `pt_BR`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/POTFILES`
- **Purpose:** Source-file manifest for extracting translatable strings into the POT.
- **Important symbols/config:** Paths across plugins (`ext/*`, `gst/*`, `sys/dvb/*`, `gst-libs/*`).
- **Dependencies:** `xgettext`/gettext extraction tooling.
- **Integration role:** Defines exact code surfaces contributing user-visible messages.
- **Risks:** Missing path => untranslated runtime strings; stale paths => extraction warnings/no-op.
- **Study notes:** Focused on error/reporting-heavy modules (DVD, DVB, adaptive streaming, camerabin).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/POTFILES.skip`
- **Purpose:** Explicit exclusion list for files not suitable for gettext extraction.
- **Important symbols/config:** UI/resource files (`.ui`, `.glade`) and some sndfile sources.
- **Dependencies:** Gettext extraction rules.
- **Integration role:** Prevents noisy/incorrect POT entries from non-target files.
- **Risks:** Over-skipping can suppress needed translations; under-skipping can bloat POT with unusable strings.
- **Study notes:** Skips test/example UI assets, indicating runtime plugin messages are the priority.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/af.po`
- **Purpose:** Afrikaans translations for domain messages.
- **Important symbols/config:** Very old revision metadata (`2004`), many `fuzzy` tags and empty `msgstr`.
- **Dependencies:** Gettext runtime uses `msgid` lookup with this locale.
- **Integration role:** Partial localization; many strings likely fall back to English.
- **Risks:** Incomplete and stale translations, potential mistranslation where fuzzy entries remain.
- **Study notes:** Contains many obsolete (`#~`) legacy strings from older plugin eras.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/ar.po`
- **Purpose:** Arabic localization.
- **Important symbols/config:** Fresh metadata (`POT 2026-01-25`), Arabic plural formula (`nplurals=6`).
- **Dependencies:** Gettext plural handling + runtime locale selection.
- **Integration role:** High-quality current localization for active message set.
- **Risks:** Placeholder correctness still needs validation for `c-format` entries.
- **Study notes:** Appears fully translated for the shown active strings.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/ast.po`
- **Purpose:** Asturian localization.
- **Important symbols/config:** `POT 2021`, revision `2018`; some empty entries.
- **Dependencies:** Standard gettext pipeline.
- **Integration role:** Mostly translated but not fully up-to-date.
- **Risks:** Untranslated keys (e.g., some core messages) trigger fallback text.
- **Study notes:** Good coverage of DVD/DVB/channel errors despite age.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/az.po`
- **Purpose:** Azerbaijani localization.
- **Important symbols/config:** Very old revision (`2004`), many empty and fuzzy entries.
- **Dependencies:** Gettext.
- **Integration role:** Limited practical localization coverage.
- **Risks:** High fallback-to-English rate; fuzzy translations may be semantically off.
- **Study notes:** Legacy file with large obsolete section indicates minimal recent maintenance.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/bg.po`
- **Purpose:** Bulgarian localization.
- **Important symbols/config:** Maintained metadata (`2021` revision), plural form set.
- **Dependencies:** Gettext runtime/plural logic.
- **Integration role:** Strong coverage for current runtime error strings.
- **Risks:** As POT evolves post-2021, drift may accumulate without merge updates.
- **Study notes:** Appears complete for active entries shown.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/ca.po`
- **Purpose:** Catalan localization.
- **Important symbols/config:** Older revision (`2012`) with multiple empty/fuzzy strings.
- **Dependencies:** Gettext.
- **Integration role:** Partial localization.
- **Risks:** Mixed completeness and fuzzy status reduce message quality consistency.
- **Study notes:** Core DVD/device messages translated; newer channel/config strings often missing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/cs.po`
- **Purpose:** Czech localization.
- **Important symbols/config:** Revision `2017`; plural rule for Czech (`nplurals=3`).
- **Dependencies:** Gettext plural semantics.
- **Integration role:** Broad, mostly complete translation set.
- **Risks:** Some oldest keys still empty; freshness lag relative to newer POTs.
- **Study notes:** Terminology quality looks consistent for technical runtime messages.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/da.po`
- **Purpose:** Danish localization.
- **Important symbols/config:** Revision `2019`, near-complete active set.
- **Dependencies:** Gettext.
- **Integration role:** Good end-user localization for plugin diagnostics.
- **Risks:** Needs periodic msgmerge for newer upstream strings.
- **Study notes:** Includes translator comment clarifying “preroll” term choice.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/de.po`
- **Purpose:** German localization.
- **Important symbols/config:** Newer POT metadata (`2024-11-03`), large obsolete history.
- **Dependencies:** Gettext + `c-format` safety.
- **Integration role:** Mature translation, likely high runtime coverage.
- **Risks:** Obsolete block size can obscure active maintenance issues during review.
- **Study notes:** Good candidate as reference locale for terminology consistency.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/el.po`
- **Purpose:** Greek localization.
- **Important symbols/config:** Old revision (`2012`), many unfilled/fuzzy strings.
- **Dependencies:** Gettext.
- **Integration role:** Partial localization only.
- **Risks:** Significant fallback to English and possible outdated phrasing.
- **Study notes:** Device/file error strings are present; newer channel/config strings often absent.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/en_GB.po`
- **Purpose:** British English variant file.
- **Important symbols/config:** Very old revision (`2004`), many empty/fuzzy entries.
- **Dependencies:** Gettext locale override behavior.
- **Integration role:** Mostly falls back to source English; minimal variant-specific value.
- **Risks:** Poorly maintained variant can create inconsistent punctuation/spelling if partially applied.
- **Study notes:** Acts more like legacy scaffolding than curated locale.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/eo.po`
- **Purpose:** Esperanto localization.
- **Important symbols/config:** Updated revision (`2021`) and complete active translations.
- **Dependencies:** Gettext.
- **Integration role:** High coverage for shown runtime messages.
- **Risks:** Standard `c-format` placeholder validation still required.
- **Study notes:** Terminology appears consistently maintained.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/es.po`
- **Purpose:** Spanish localization.
- **Important symbols/config:** Recent metadata (`POT 2024`), extensive active and obsolete catalog.
- **Dependencies:** Gettext/plural handling.
- **Integration role:** Strong localization coverage for core and historical strings.
- **Risks:** Very large file increases review burden for format-string regressions.
- **Study notes:** Well-maintained modern baseline among major locales.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/eu.po`
- **Purpose:** Basque localization.
- **Important symbols/config:** Old revision (`2010`) with many empty/fuzzy entries.
- **Dependencies:** Gettext.
- **Integration role:** Partial and aging locale.
- **Risks:** Incomplete coverage and outdated technical vocabulary.
- **Study notes:** Old but includes substantial historical translation archive.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/fi.po`
- **Purpose:** Finnish localization.
- **Important symbols/config:** Revision `2009`, many untranslated/fuzzy active strings.
- **Dependencies:** Gettext.
- **Integration role:** Fragmented localization quality.
- **Risks:** High fallback behavior; potential inconsistency between old/new message sets.
- **Study notes:** Contains rich obsolete legacy block; active set needs refresh.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/fr.po`
- **Purpose:** French localization.
- **Important symbols/config:** Revision `2019`; active set appears complete.
- **Dependencies:** Gettext.
- **Integration role:** Reliable coverage for user-facing plugin errors.
- **Risks:** Drift risk as upstream POT advances beyond 2021 baseline.
- **Study notes:** Clear, consistent phrasing for operational errors.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/fur.po`
- **Purpose:** Friulian localization.
- **Important symbols/config:** Newer locale file (`2023`), modern metadata.
- **Dependencies:** Gettext.
- **Integration role:** Good coverage for current active strings.
- **Risks:** Smaller language community may impact future update cadence.
- **Study notes:** Strong completeness despite being newer and less common locale.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/gl.po`
- **Purpose:** Galician localization.
- **Important symbols/config:** Old revision (`2011`) with many empty/fuzzy entries.
- **Dependencies:** Gettext.
- **Integration role:** Partial localization.
- **Risks:** Incomplete translations and stale wording.
- **Study notes:** Core error messages translated; many newer entries missing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/hr.po`
- **Purpose:** Croatian localization.
- **Important symbols/config:** Very recent (`2026`) metadata and plural formula.
- **Dependencies:** Gettext plural logic.
- **Integration role:** Current, high-coverage translation.
- **Risks:** Minor line-break formatting in some long strings should be kept stable through merges.
- **Study notes:** Good reference for newest message catalog adoption.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/hu.po`
- **Purpose:** Hungarian localization.
- **Important symbols/config:** Revision `2019`, complete active entries shown.
- **Dependencies:** Gettext.
- **Integration role:** Good runtime diagnostics localization.
- **Risks:** Monitor for post-2021 POT drift.
- **Study notes:** Technical phrasing is consistent and specific.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/id.po`
- **Purpose:** Indonesian localization.
- **Important symbols/config:** Revision `2021`, broad coverage.
- **Dependencies:** Gettext.
- **Integration role:** Strong support for active plugin error strings.
- **Risks:** Ensure quote/placeholder integrity on future merges.
- **Study notes:** Completeness is high for the provided msgid set.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/it.po`
- **Purpose:** Italian localization.
- **Important symbols/config:** Revision `2019`, complete active set.
- **Dependencies:** Gettext.
- **Integration role:** Mature locale used for runtime-facing diagnostics.
- **Risks:** Legacy obsolete section is large; active-vs-obsolete review discipline needed.
- **Study notes:** Contains translator notes clarifying terminology choices.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/ja.po`
- **Purpose:** Japanese localization.
- **Important symbols/config:** Old revision (`2011`) and many missing/fuzzy active entries.
- **Dependencies:** Gettext.
- **Integration role:** Partial localization with fallback likely.
- **Risks:** Stale glossary for newer pipeline concepts.
- **Study notes:** Strong older translations; active catalog needs modernization.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/ka.po`
- **Purpose:** Georgian localization.
- **Important symbols/config:** Revision `2022`, appears mostly complete.
- **Dependencies:** Gettext.
- **Integration role:** Good coverage for current errors/warnings.
- **Risks:** Check technical accuracy in a few literal/awkward phrasings during QA.
- **Study notes:** Modern and maintained compared with many older locale files.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/kk.po`
- **Purpose:** Kazakh localization.
- **Important symbols/config:** Recent (`2026`) with `#, fuzzy` at header scope.
- **Dependencies:** Gettext.
- **Integration role:** New, mostly complete translation of active strings.
- **Risks:** Header-level fuzzy suggests catalog may require final verification pass.
- **Study notes:** Good example of recently synced locale to 1.27.90-era strings.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/ky.po`
- **Purpose:** Kyrgyz localization.
- **Important symbols/config:** Very old revision (`2007`), many empty/fuzzy entries.
- **Dependencies:** Gettext.
- **Integration role:** Low effective coverage.
- **Risks:** Major fallback to English; high maintenance debt.
- **Study notes:** Useful mostly as historical seed, not current-quality locale.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/lt.po`
- **Purpose:** Lithuanian localization.
- **Important symbols/config:** Revision `2008`, `POT 2023` indicates large staleness gap; many fuzzy/empty entries.
- **Dependencies:** Gettext/plural rules.
- **Integration role:** Partial translation with notable gaps.
- **Risks:** msgmerge lag across many cycles can hide outdated semantics.
- **Study notes:** Needs full refresh against modern POT.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/lv.po`
- **Purpose:** Latvian localization.
- **Important symbols/config:** Updated (`2023`) with complete active entries shown.
- **Dependencies:** Gettext and plural handling.
- **Integration role:** Strong modern locale coverage.
- **Risks:** Standard placeholder-format regression risk only.
- **Study notes:** Clean, current file with good maintenance signals.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/meson.build`
- **Purpose:** Hooks gettext into Meson for this `po/` directory.
- **Important symbols/config:** `i18n = import('i18n')`; `i18n.gettext('gst-plugins-bad-1.0', preset: 'glib')`.
- **Dependencies:** Meson i18n module, GLib gettext preset behavior.
- **Integration role:** Build-time generation/installation of translation catalogs for domain `gst-plugins-bad-1.0`.
- **Risks:** Domain mismatch would break runtime lookup; preset changes can alter tooling behavior.
- **Study notes:** Minimal and standard Meson gettext integration pattern.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/mt.po`
- **Purpose:** Maltese localization.
- **Important symbols/config:** Old revision (`2008`), many untranslated/fuzzy entries; some English strings left as-is.
- **Dependencies:** Gettext.
- **Integration role:** Partial, inconsistent localization.
- **Risks:** User-visible mixed-language output.
- **Study notes:** Needs modernization and cleanup of residual English phrases.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/nb.po`
- **Purpose:** Norwegian Bokmål localization.
- **Important symbols/config:** Revision `2019`, strong active coverage.
- **Dependencies:** Gettext.
- **Integration role:** Reliable locale for runtime diagnostics.
- **Risks:** Typo-level issues (e.g., phrasing artifacts) may persist without review.
- **Study notes:** Large obsolete block preserves historical translations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/nl.po`
- **Purpose:** Dutch localization.
- **Important symbols/config:** Revision `2022`, `POT 2023`, broad complete active set.
- **Dependencies:** Gettext/plural forms.
- **Integration role:** High-quality localization coverage.
- **Risks:** Large file size makes manual diff review harder.
- **Study notes:** One of the better-maintained long-lived locale catalogs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/or.po`
- **Purpose:** Oriya localization.
- **Important symbols/config:** Very old (`2004`) with substantial fuzzy/untranslated content.
- **Dependencies:** Gettext.
- **Integration role:** Minimal effective localization for modern messages.
- **Risks:** High fallback rate and potential technical inaccuracy in old strings.
- **Study notes:** Primarily historical; active modernization likely required.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/pl.po`
- **Purpose:** Polish localization.
- **Important symbols/config:** Revision `2019`, complete active entries shown.
- **Dependencies:** Gettext.
- **Integration role:** Strong production-ready locale support.
- **Risks:** Keep pace with future POT updates to avoid gradual drift.
- **Study notes:** Consistent handling of media/device terminology across messages.

