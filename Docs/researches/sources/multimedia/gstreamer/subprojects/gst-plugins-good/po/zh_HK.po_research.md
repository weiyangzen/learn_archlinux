# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/zh_HK.po

Source group: `group-025037-690208a76a73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/sq.po`
- **Purpose:** Albanian (`sq`) localization catalog for `gst-plugins-good` runtime/user-facing error messages.
- **Important symbols/config:** Very old header (`PO-Revision-Date: 2004`) vs newer template date; many `msgstr ""` empty; multiple `#, fuzzy`; has `c-format` entries and obsolete `#~` history.
- **Dependencies:** GNU gettext PO pipeline (`msgid`/`msgstr`, `msgfmt` checks), GStreamer plugin error strings (audio/video/network/v4l2 paths).
- **Integration role:** If installed, this file provides Albanian UI/error text for plugin failures.
- **Risks:** Extremely stale and incomplete translation coverage; fuzzy carryover can ship inaccurate text; potential format-placeholder drift if not validated.
- **Study notes:** Prioritize filling empty strings + clearing fuzzy flags, then run `msgfmt --check --check-format`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/sr.po`
- **Purpose:** Serbian (`sr`) translation for the same plugin message surface.
- **Important symbols/config:** Modernized header and broad coverage; `Plural-Forms` defined (`nplurals=3`); uses typographic quotes and preserved `c-format`.
- **Dependencies:** gettext plural/format handling; upstream POT sync.
- **Integration role:** High-coverage Serbian locale output across codecs, RTSP/network, device/V4L2 diagnostics.
- **Risks:** Minor terminology quality issues possible (domain terms like caps/colorimetry), but structurally complete.
- **Study notes:** Run format and placeholder validation; spot-check technical wording consistency.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/sv.po`
- **Purpose:** Swedish (`sv`) localization.
- **Important symbols/config:** Well-maintained header (2024 revision), mostly complete translations, `c-format` entries preserved; includes historical `#~` removed strings.
- **Dependencies:** gettext tooling; alignment with 2024 POT.
- **Integration role:** Swedish runtime diagnostics for playback/capture/device paths.
- **Risks:** A few phrasing/term oddities (e.g., `Invalid caps` translation semantics), but low structural risk.
- **Study notes:** Keep synced with POT updates; run automated format checks after rebases.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/tr.po`
- **Purpose:** Turkish (`tr`) localization.
- **Important symbols/config:** Revision is older than POT; mixed quality with untranslated entries (`Cannot query file size`, etc.), fuzzy markers, and some English leftovers (`Failed to set input/output %u...`).
- **Dependencies:** gettext with positional placeholders (`%1$d`, `%2$s`) in some strings.
- **Integration role:** Turkish UI text where translated; fallback to English where missing.
- **Risks:** Incomplete coverage, inconsistent technical terminology, possible user-visible mixed-language output.
- **Study notes:** Fix untranslated/fuzzy strings first, then normalize wording and run `msgfmt --check-format`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/uk.po`
- **Purpose:** Ukrainian (`uk`) localization.
- **Important symbols/config:** Broadly complete and recent, but header has `Plural-Forms: nplurals=1; plural=0;` (suspicious for Ukrainian plural rules).
- **Dependencies:** gettext plural logic and format checks.
- **Integration role:** Ukrainian diagnostics across codec/network/device paths.
- **Risks:** Incorrect plural-form metadata can break pluralized strings project-wide (even if this file currently has few/no plurals).
- **Study notes:** Verify and correct plural rule header; keep as high-quality baseline for Slavic localization style.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/vi.po`
- **Purpose:** Vietnamese (`vi`) localization.
- **Important symbols/config:** Very old revision (`2017`) vs current POT; many fuzzy/untranslated strings; some older terminology.
- **Dependencies:** gettext fuzzy-state handling and format placeholder validation.
- **Integration role:** Partial Vietnamese localization with fallback behavior for missing strings.
- **Risks:** Significant staleness, mixed-language UX, and potential mistranslations in technical diagnostics.
- **Study notes:** Large refresh needed from current POT; clear fuzzy entries and verify `%d/%s` placeholder fidelity.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/zh_CN.po`
- **Purpose:** Simplified Chinese (`zh_CN`) localization.
- **Important symbols/config:** Most up-to-date among listed files (`Project-Id-Version 1.27.90`, POT 2026-03-18, revision 2026-02-17); near-complete coverage; uses positional `c-format` placeholders.
- **Dependencies:** gettext; appears to track a newer upstream snapshot than neighboring locale files.
- **Integration role:** Primary Chinese localization for modern message set.
- **Risks:** Some terminology inaccuracies/typos (e.g., `LAME` rendered as `LAMP`, some server/device wording shifts); potential branch/version skew due to newer POT than others.
- **Study notes:** Do linguistic QA on technical terms and verify repository-wide POT alignment policy.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/zh_HK.po`
- **Purpose:** Hong Kong Chinese (`zh_HK`) localization.
- **Important symbols/config:** Header is very old (`0.10.2`, revision 2006); most `msgstr` entries are empty.
- **Dependencies:** gettext fallback behavior is critical here due to sparse translations.
- **Integration role:** Currently contributes little localized output beyond a few legacy strings.
- **Risks:** Effectively unmaintained; users will mostly see fallback language; high maintenance debt.
- **Study notes:** Decide whether to revive, replace with zh_TW/zh_CN derivation workflow, or deprecate locale.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/po/zh_TW.po`
- **Purpose:** Traditional Chinese (`zh_TW`) localization.
- **Important symbols/config:** Good coverage and modern maintenance (`PO-Revision-Date 2024-11-30`, POT 2025-02-23); consistent `c-format` handling.
- **Dependencies:** gettext and ongoing POT sync.
- **Integration role:** High-quality Traditional Chinese messaging for GStreamer plugin runtime diagnostics.
- **Risks:** Minor wording/term consistency issues possible; otherwise low.
- **Study notes:** Use as candidate reference for zh_HK modernization with region-specific terminology review.

## Cross-file observations
- Locale quality varies widely: `sr/sv/uk/zh_TW/zh_CN` are relatively current; `sq/vi/zh_HK` are stale; `tr` is mixed.
- Common technical hotspots: V4L2/device/caps/colorimetry strings and `c-format` placeholders.
- Recommended audit pass: `msgfmt --check --check-format` for all, then prioritize stale/incomplete locales by user impact.

