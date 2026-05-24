# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/POTFILES.skip

Source group: `group-025034-601bb0d9fc73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/LINGUAS`
- **Purpose:** Declares the set of locales built/distributed for `gst-plugins-good` translations.
- **Important symbols/config:** Single whitespace-separated locale list (`af`, `ar`, …, `zh_TW`), including regional variants (`pt_BR`, `en_GB`, `zh_HK`).
- **Dependencies:** Consumed by gettext/po build tooling to decide which `.po` files to process.
- **Integration role:** Acts as the language manifest tying translation files into packaging/build.
- **Risks:** Missing/extra locale codes here can silently exclude/include unintended translation catalogs.
- **Study notes:** Keep this list synchronized with actual `.po` inventory and CI checks.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/POTFILES`
- **Purpose:** Source extraction manifest for translatable strings (`msgid`) in plugin C sources.
- **Important symbols/config:** Paths across ext/gst/sys modules (e.g., `ext/jack/*`, `gst/isomp4/qtdemux.c`, `sys/v4l2/*`).
- **Dependencies:** Used by gettext extraction (`xgettext`-style workflow) to generate/update `.pot`.
- **Integration role:** Defines i18n surface area for runtime user-facing errors/messages.
- **Risks:** New user-visible strings in unlisted files won’t enter catalogs; moved/renamed files can stale the manifest.
- **Study notes:** Heavy v4l2/audio/network coverage explains many hardware/network error strings in PO files.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/POTFILES.skip`
- **Purpose:** Explicit exclusions from translation extraction.
- **Important symbols/config:** Skips legacy/low-priority files (`gst/goom/*`, `gst/oldcore/gstmultifilesrc.c`).
- **Dependencies:** Interpreted by gettext tooling alongside `POTFILES`.
- **Integration role:** Prevents noisy or obsolete strings from entering translation workload.
- **Risks:** Useful strings could remain untranslated if skip list is outdated.
- **Study notes:** Presence of `oldcore`/MMX files suggests historical technical debt boundaries.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/af.po`
- **Purpose:** Afrikaans catalog mapping `msgid`→`msgstr`.
- **Important symbols/config:** Very old `PO-Revision-Date` (2004) vs `POT-Creation-Date` 2024; many empty `msgstr`; `#, fuzzy`; `#~` obsolete entries; `c-format` placeholders.
- **Dependencies:** Generated/merged against POT; loaded at runtime by gettext.
- **Integration role:** Partial localization of runtime errors.
- **Risks:** Significant untranslated/stale content; fuzzy strings may be semantically wrong; placeholder mismatch risk in legacy edits.
- **Study notes:** Contains both typo and corrected msgids (“allocated” vs “allocate”), indicating source string history.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/ar.po`
- **Purpose:** Arabic translation catalog.
- **Important symbols/config:** Fresh metadata (`PO-Revision-Date` 2026-01-11, `POT-Creation-Date` 2026-01-25), Arabic `Plural-Forms` (6 forms), near-complete `msgstr`.
- **Dependencies:** gettext runtime + merge/update tooling.
- **Integration role:** High-coverage localization for user/device/network/media errors.
- **Risks:** Right-to-left and plural-form correctness are critical; placeholder order must match `c-format`.
- **Study notes:** Appears actively maintained and aligned with newer POT than most other locales in this batch.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/az.po`
- **Purpose:** Azerbaijani catalog.
- **Important symbols/config:** Very old revision (2004), POT 2024; many empty or fuzzy entries; many obsolete `#~`.
- **Dependencies:** gettext merge/runtime.
- **Integration role:** Low-current coverage localization.
- **Risks:** Large fallback-to-English behavior; fuzzy legacy strings may be misleading.
- **Study notes:** Maintenance gap is substantial; candidate for refresh or de-prioritization decision.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/bg.po`
- **Purpose:** Bulgarian catalog.
- **Important symbols/config:** Updated in 2024; plural rule `nplurals=2`; broad non-empty coverage including newer media/v4l2 strings.
- **Dependencies:** gettext workflow/runtime.
- **Integration role:** Strong localization for diagnostics and multimedia failures.
- **Risks:** Minor risk from source-string churn (new msgids not yet translated).
- **Study notes:** One of the healthier, modernized locale files in this set.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/ca.po`
- **Purpose:** Catalan catalog.
- **Important symbols/config:** Revision date 2012, POT 2024; mixed translated/untranslated entries; many `fuzzy` markers.
- **Dependencies:** gettext merge/runtime.
- **Integration role:** Partial user-facing localization.
- **Risks:** Aging translations and fuzzy reuse can reduce message quality.
- **Study notes:** Good historical depth (`#~` block large), but current coverage needs update pass.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/cs.po`
- **Purpose:** Czech catalog.
- **Important symbols/config:** Last revised 2017; partial modern string coverage; some fuzzy entries remain.
- **Dependencies:** gettext tools/runtime.
- **Integration role:** Medium coverage for playback/device errors.
- **Risks:** Newer msgids (`Cannot query file size`, etc.) still untranslated; risk of mixed-language UX.
- **Study notes:** Better than oldest catalogs, but not fully current with 2024 POT.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/da.po`
- **Purpose:** Danish catalog.
- **Important symbols/config:** Revised 2019; mostly translated; some fuzzy and a few empty entries (`Cannot query file size`, `Cannot demux file`).
- **Dependencies:** gettext runtime/update tools.
- **Integration role:** High localization coverage with minor gaps.
- **Risks:** Isolated untranslated strings surface as English in otherwise Danish UI.
- **Study notes:** Terminology comments in header show careful translation practice.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/de.po`
- **Purpose:** German catalog.
- **Important symbols/config:** Revised 2024; extensive complete translations; plural rule provided; substantial historical `#~` archive.
- **Dependencies:** gettext runtime/merge.
- **Integration role:** Mature, high-quality localization for broad plugin error surface.
- **Risks:** Mostly low; maintain placeholder integrity (`c-format`) during updates.
- **Study notes:** One of the most complete and actively maintained files.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/el.po`
- **Purpose:** Greek catalog.
- **Important symbols/config:** Revision 2012 with POT 2024; many fuzzy/untranslated lines; plural rule present.
- **Dependencies:** gettext pipeline.
- **Integration role:** Partial localization with substantial fallback behavior.
- **Risks:** Staleness and fuzzy carry-over; potential mistranslations in technical diagnostics.
- **Study notes:** Large legacy block indicates historic effort but limited recent maintenance.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/en_GB.po`
- **Purpose:** British English variant catalog.
- **Important symbols/config:** Very old revision (2004); many empty/fuzzy entries; language same family as source English.
- **Dependencies:** gettext locale override path for `en_GB`.
- **Integration role:** Optional dialect-specific wording when maintained.
- **Risks:** Low functional risk (falls back to source English), but little UK-specific customization currently.
- **Study notes:** May not justify heavy maintenance unless dialect consistency is a project requirement.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/eo.po`
- **Purpose:** Esperanto catalog.
- **Important symbols/config:** Revised 2023; mostly translated; small number of fuzzy/empty entries remain.
- **Dependencies:** gettext update/runtime.
- **Integration role:** Good non-core locale coverage.
- **Risks:** Minor gaps can produce mixed-language output.
- **Study notes:** Recent maintenance and generally consistent terminology.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/es.po`
- **Purpose:** Spanish catalog.
- **Important symbols/config:** Revised 2024; high coverage including modern v4l2/device messages; plural rule included.
- **Dependencies:** gettext runtime/merge.
- **Integration role:** Strong localization for a major user locale.
- **Risks:** Low; standard placeholder/format-string correctness still important.
- **Study notes:** Appears actively maintained and close to POT parity.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/eu.po`
- **Purpose:** Basque catalog.
- **Important symbols/config:** Revision 2010, POT 2024; many untranslated/fuzzy entries; some older translations still present.
- **Dependencies:** gettext tooling/runtime.
- **Integration role:** Partial localization with significant English fallback.
- **Risks:** High staleness risk; inconsistent message quality across modules.
- **Study notes:** Similar maintenance profile to other older catalogs (needs targeted refresh for modern msgids).

