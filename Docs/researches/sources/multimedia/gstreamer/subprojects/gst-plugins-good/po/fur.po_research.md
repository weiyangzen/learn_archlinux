# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/fur.po

Source group: `group-025035-8cb8d92bd203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/fi.po`
- **Purpose:** Finnish gettext catalog for `gst-plugins-good` runtime/user-facing error and status strings.
- **Important symbols/config:** `Plural-Forms: nplurals=2`; many `#, fuzzy`; many `msgstr ""` (untranslated); `#~` obsolete legacy strings retained.
- **Dependencies:** gettext PO tooling (`msgfmt`), GStreamer i18n lookup, source `msgid` stability, `c-format` placeholder compatibility.
- **Integration role:** Supplies Finnish localization for plugin diagnostics (network, codecs, V4L2/audio device, demux).
- **Risks:** Very stale (`PO-Revision-Date: 2010`) vs `POT-Creation-Date: 2024`; incomplete coverage; fuzzy carryovers can produce wrong text; typo-quality issues likely.
- **Study notes:** Prioritize filling empty/fuzzy entries for newer V4L2/DRM paths and validate all `%d/%s/%u/%lu` placeholder parity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/fr.po`
- **Purpose:** French localization catalog for `gst-plugins-good`.
- **Important symbols/config:** Good modern coverage; `c-format` entries translated; some untranslated strings remain (`Cannot query file size`, `Cannot demux file`, `No downstream pool to import from.`).
- **Dependencies:** gettext runtime + exact msgid matching from plugin code.
- **Integration role:** French end-user diagnostics across playback, transport, capture, encoder/decoder setup.
- **Risks:** Partial English fallbacks; a few wording/grammar inconsistencies; possible semantic mismatch around non-contiguous planes message.
- **Study notes:** Complete remaining untranslated entries and run `msgfmt --check-format` for format safety.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/fur.po`
- **Purpose:** Friulian localization catalog.
- **Important symbols/config:** `PO-Revision-Date: 2024-10-03`; mostly complete; plural form defined; `c-format` coverage broad.
- **Dependencies:** gettext PO compilation and source msgid sync.
- **Integration role:** Provides Friulian UI/error text for most plugin runtime failures.
- **Risks:** Minor data-quality artifacts (one string appears to contain a stray control character), plus potential phrasing/consistency issues.
- **Study notes:** Sanitize encoding/control chars and verify ambiguous strings (especially V4L2 capability/support messages).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/gl.po`
- **Purpose:** Galician localization catalog.
- **Important symbols/config:** Very old revision (`2012`), many `fuzzy` markers, multiple empty translations for newer msgids.
- **Dependencies:** gettext, upstream template sync.
- **Integration role:** Partial Galician support; many newer messages likely fallback to English.
- **Risks:** High drift from current codebase; fuzzy translations may be semantically wrong; incomplete user experience.
- **Study notes:** Needs full rebase against current POT and systematic fuzzy cleanup.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/hr.po`
- **Purpose:** Croatian localization catalog.
- **Important symbols/config:** Up-to-date metadata (`POT 2026-01-25`, revision 2026); extensive complete coverage; plural rule for 3-form Croatian.
- **Dependencies:** gettext + tight source-template synchronization.
- **Integration role:** Strong Croatian support for current plugin diagnostics and capability errors.
- **Risks:** Minor wording inconsistencies and occasional odd legacy text in obsolete entries; verify nuanced technical terms.
- **Study notes:** Low structural risk; focus on linguistic QA and consistency of technical vocabulary.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/hu.po`
- **Purpose:** Hungarian localization catalog.
- **Important symbols/config:** Mostly complete; has `fuzzy` on at least keyframe string; some untranslated entries (`Cannot query file size`, `Cannot demux file`); duplicate `X-Rosetta-Export-Date` header.
- **Dependencies:** gettext format checking and POT sync.
- **Integration role:** Broad Hungarian diagnostics coverage with small English fallbacks.
- **Risks:** Partial incompleteness for newer messages; fuzzy may degrade accuracy.
- **Study notes:** Resolve fuzzy/untranslated entries and clean duplicate header metadata.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/id.po`
- **Purpose:** Indonesian localization catalog.
- **Important symbols/config:** Recent revision (`2024-03-07`), very complete, plural form `nplurals=1`.
- **Dependencies:** gettext runtime + stable msgids.
- **Integration role:** Full Indonesian user-facing error/status text across codecs, capture, transport, and device handling.
- **Risks:** Some terminology consistency/quality concerns in specific translations; possible semantic mismatch in a few V4L2 strings.
- **Study notes:** Perform terminology QA pass (technical Indonesian consistency) and verify all `c-format` placeholder ordering.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/it.po`
- **Purpose:** Italian localization catalog.
- **Important symbols/config:** Stale revision (`2019`) vs POT `2024`; many `fuzzy` tags; several untranslated newer strings.
- **Dependencies:** gettext + template refresh workflow.
- **Integration role:** Provides substantial Italian coverage but not complete for recent additions.
- **Risks:** English fallback for missing items; fuzzy strings may be misleading; outdated phrasing.
- **Study notes:** Re-sync with current POT, clear fuzzy entries, and complete missing translations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/ja.po`
- **Purpose:** Japanese localization catalog.
- **Important symbols/config:** Old revision (`2012`), many fuzzy/empty entries for newer messages, plural form single.
- **Dependencies:** gettext and current msgid alignment.
- **Integration role:** Legacy Japanese coverage for older strings; weak coverage for modern diagnostics.
- **Risks:** High untranslated rate on newer functionality; possible incorrect fuzzy mappings.
- **Study notes:** Requires large-scale update and modern QA for technical phrasing and consistency.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/ka.po`
- **Purpose:** Georgian localization catalog.
- **Important symbols/config:** Current revision (`2026-01-06`) and POT (`2026-01-25`) alignment; comprehensive translated set.
- **Dependencies:** gettext + current upstream strings.
- **Integration role:** Strong Georgian support across plugin/device/network/codec paths.
- **Risks:** Mostly low; check technical consistency and occasional phrasing precision.
- **Study notes:** Maintain with incremental POT updates; run routine format-placeholder validation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/kk.po`
- **Purpose:** Kazakh localization catalog.
- **Important symbols/config:** New/modern file (`2026`), near-complete translations; header marked `#, fuzzy`; plural form single.
- **Dependencies:** gettext and ongoing POT sync.
- **Integration role:** Provides broad Kazakh coverage for current diagnostic surface.
- **Risks:** Header fuzzy indicates catalog may not be fully reviewed; POT date (`2026-03-18`) is newer than PO revision (`2026-03-01`), so drift is likely.
- **Study notes:** Re-run merge/update from latest POT and clear fuzzy review state after QA.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/ky.po`
- **Purpose:** Kyrgyz localization catalog.
- **Important symbols/config:** Extremely old revision (`2007`), most `msgstr` entries empty, minimal translated content.
- **Dependencies:** gettext fallback behavior (likely English at runtime), full catalog refresh needed.
- **Integration role:** Currently acts mostly as a placeholder locale file rather than effective localization.
- **Risks:** Very high incompleteness; mixed old fuzzy fragments; poor end-user localization coverage.
- **Study notes:** Treat as bootstrap-only; requires full modern translation pass and metadata/plural-form review.

