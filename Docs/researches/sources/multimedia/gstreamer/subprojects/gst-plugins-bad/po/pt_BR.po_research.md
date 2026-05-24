# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/po/pt_BR.po

Source group: `group-024514-ac42b875a8dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `pt_BR.po` (Brazilian Portuguese)
- **Purpose:** Brazilian Portuguese gettext catalog for `gst-plugins-bad` runtime/user-facing diagnostics.
- **Important symbols/config:** Standard PO header (`Project-Id-Version: 1.19.2`, `POT-Creation-Date: 2025-02-23`, `PO-Revision-Date: 2021-09-26`, `Plural-Forms: nplurals=2; plural=(n > 1);`), many `c-format` entries, and many obsolete `#~` strings.
- **Dependencies:** Gettext tooling (`msgfmt/msgmerge`), upstream `msgid` keys from GStreamer plugin code (DVD, OpenCV, DVB frontend, sndfile, fragment downloader).
- **Integration role:** Installed locale resource used when these plugin errors/warnings are emitted under `pt_BR`.
- **Risks:** Catalog is older than template date by years; likely untranslated newly-added strings outside this snippet; obsolete block indicates drift.
- **Study notes:** Prioritize `msgmerge` against current POT and placeholder checks for `%s` consistency.

### `ro.po` (Romanian)
- **Purpose:** Romanian localization for the same `gst-plugins-bad` message set.
- **Important symbols/config:** `Project-Id-Version: 1.27.90`, `POT-Creation-Date: 2026-01-25`, `PO-Revision-Date: 2026-01-06`; translator rationale comments on “frontend” terminology; plural rule with 3 forms.
- **Dependencies:** Same gettext + GStreamer message IDs; translator-comment conventions used heavily.
- **Integration role:** High-quality/current locale candidate; likely one of the reference non-English catalogs.
- **Risks:** Header has `Plural-Forms ... );;` (double semicolon) that may be harmless but is syntactically suspicious; terminology changes may diverge from other locales.
- **Study notes:** Validate plural-form parsing with `msgfmt --check`; preserve translator notes during merges.

### `ru.po` (Russian)
- **Purpose:** Russian translation catalog for plugin diagnostics and UI strings.
- **Important symbols/config:** `Project-Id-Version: 1.15.1`, `POT-Creation-Date: 2023-01-11`, `PO-Revision-Date: 2019-02-02`; extensive obsolete `#~` inventory.
- **Dependencies:** Gettext runtime and stable `msgid` keys.
- **Integration role:** Provides legacy-but-useful RU coverage for core errors.
- **Risks:** Significant staleness vs POT; likely missing newer strings; large obsolete corpus increases maintenance noise.
- **Study notes:** Refresh with `msgmerge`, then audit old terminology for modern GStreamer wording.

### `sk.po` (Slovak)
- **Purpose:** Slovak localization file for the same message domain.
- **Important symbols/config:** `Project-Id-Version: 1.15.1`, POT 2023-01-11, revision 2020-06-11; plural rule with 3 forms.
- **Dependencies:** Gettext + plugin msgids.
- **Integration role:** Slovak fallback for runtime errors in multimedia pipelines.
- **Risks:** Stale revision; at least one translation appears semantically copied/misaligned (`Cannot enumerate delivery systems...` line mirrors another message intent).
- **Study notes:** Run semantic review on DVB/frontend-related strings, not only syntax checks.

### `sl.po` (Slovenian)
- **Purpose:** Slovenian translations for `gst-plugins-bad`.
- **Important symbols/config:** `Project-Id-Version: 1.24.0`, POT 2024-11-03, revision 2024-08-05; plural rule with 4 forms.
- **Dependencies:** Gettext and upstream message extraction.
- **Integration role:** Near-current localization for Slovenian users.
- **Risks:** Revision date predates POT date, so newest template additions may be pending; some terminology (“frontend”) may be literal/awkward.
- **Study notes:** Check untranslated/fuzzy entries after next merge cycle.

### `sq.po` (Albanian)
- **Purpose:** Albanian locale catalog for plugin errors and status strings.
- **Important symbols/config:** Very old base (`Project-Id-Version: 0.10.7.2`), POT 2021-10-25, revision 2008-08-15; many empty `msgstr` and `#, fuzzy` markers.
- **Dependencies:** Gettext/GStreamer standard flow.
- **Integration role:** Currently partial coverage; many messages likely fall back to English.
- **Risks:** High incompleteness; fuzzy/empty entries can degrade UX and translation trust.
- **Study notes:** Treat as rehabilitation target: clear fuzzies, fill empties, then enforce `msgfmt --check`.

### `sr.po` (Serbian)
- **Purpose:** Serbian translation catalog for GStreamer bad plugins.
- **Important symbols/config:** `Project-Id-Version: 1.15.1`, POT 2023-01-11, revision 2020-04-01; 3-form plural rule; GNOME style metadata.
- **Dependencies:** Gettext + shared msgids.
- **Integration role:** Provides localized operational errors for Serbian deployments.
- **Risks:** Stale vs POT; obsolete strings retained; mixed quote/format style could drift from current source strings.
- **Study notes:** Update against latest POT and validate `%s` punctuation/quoting consistency.

### `sv.po` (Swedish)
- **Purpose:** Swedish localization for plugin-level diagnostics.
- **Important symbols/config:** `Project-Id-Version: 1.24.0`, POT 2024-11-03, revision 2024-03-07; modern maintainer metadata.
- **Dependencies:** Standard gettext chain.
- **Integration role:** Strong active locale likely close to upstream quality.
- **Risks:** POT is newer than revision; small delta likely exists; some legacy obsolete block still present.
- **Study notes:** Low-risk refresh candidate; mainly incremental merge and review.

### `tr.po` (Turkish)
- **Purpose:** Turkish translation file for runtime messages.
- **Important symbols/config:** `Project-Id-Version: 1.19.2`, POT/revision both 2021-era; plural rule `nplurals=1`.
- **Dependencies:** Gettext + GStreamer msgids.
- **Integration role:** Mid-age but broadly complete locale for Turkish users.
- **Risks:** A few phrasing/grammar issues and at least one likely semantic inversion (`Subpicture format... not configured` translated as configured before flow).
- **Study notes:** Perform focused linguistic QA on negation-sensitive error strings.

### `uk.po` (Ukrainian)
- **Purpose:** Ukrainian translations for plugin diagnostics.
- **Important symbols/config:** `Project-Id-Version: 1.15.1`, POT 2023-01-11, revision 2019-01-24; 3-form plural rule.
- **Dependencies:** Gettext and stable msgids.
- **Integration role:** Legacy locale coverage for core multimedia error paths.
- **Risks:** Age gap suggests untranslated newer strings and terminology lag.
- **Study notes:** Rebase with current POT, then review long technical strings for readability.

### `vi.po` (Vietnamese)
- **Purpose:** Vietnamese message catalog for `gst-plugins-bad`.
- **Important symbols/config:** `Project-Id-Version: 1.10.0`, POT 2021-10-25, revision 2016-11-02; first key (`No URL set.`) is untranslated in snippet.
- **Dependencies:** Gettext + upstream keys.
- **Integration role:** Partially effective locale; falls back to English where missing.
- **Risks:** Very stale; missing translations and older terminology/typos likely.
- **Study notes:** High-priority modernization candidate after Albanian; start with currently active msgids only.

### `zh_CN.po` (Simplified Chinese)
- **Purpose:** Simplified Chinese localization for plugin messages.
- **Important symbols/config:** `Project-Id-Version: 1.21.90`, POT 2023-01-23, revision 2023-01-21; actively maintained compared to many peers.
- **Dependencies:** Gettext + same message domain.
- **Integration role:** Strong primary locale for Chinese users; broad coverage appears complete in active section.
- **Risks:** Some nuanced wording may shift semantics slightly; obsolete fuzzy backlog exists in historical block.
- **Study notes:** Mostly maintenance QA; verify high-impact error strings for precise meaning.

### `zh_TW.po` (Traditional Chinese)
- **Purpose:** Traditional Chinese localization of `gst-plugins-bad` diagnostics.
- **Important symbols/config:** `Project-Id-Version: 1.15.1`, POT 2023-01-11, revision 2021-05-09; plural rule `nplurals=1`.
- **Dependencies:** Gettext and upstream msgids.
- **Integration role:** Provides localized runtime errors for `zh_TW`; generally complete for shown active keys.
- **Risks:** Potential drift from 2023 template additions due older revision date.
- **Study notes:** Run merge/update pass and keep terminology aligned with current GStreamer docs (`frontend`, `subpicture`, `preroll`).

