# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/pt_BR.po

Source group: `group-024822-264a2a63f437`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/pt_BR.po`
- **Purpose:** Brazilian Portuguese gettext catalog for `gst-plugins-base` runtime/UI/error strings (pipeline errors, codec names, CLI help, metadata labels).
- **Important symbols/config:** Standard PO header (`Project-Id-Version: 1.27.90`, `PO-Revision-Date: 2026-02-08`), `Plural-Forms: nplurals=2; plural=(n > 1);`, many `#, c-format` entries requiring placeholder fidelity.
- **Dependencies:** Consumed via gettext by GStreamer core/plugins/tools; depends on msgid stability from upstream POT.
- **Integration role:** Supplies localized messages for playback/recording diagnostics and tool UX (e.g., interactive keybind help, plugin-install outcomes).
- **Risks:** At least one `#, fuzzy` remains (`capturing light source` description); terminology consistency risk across technical terms (`sink`, `pad`, `handler` mapped with custom glossary).
- **Study notes:** Appears current and largely complete; good candidate baseline for comparing newer msgids introduced post-1.24.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/ro.po`
- **Purpose:** Romanian localization for the same `gst-plugins-base` message surface.
- **Important symbols/config:** Header is current (`PO-Revision-Date: 2026-01-06`, `Project-Id-Version: 1.27.90`), complex Romanian plural rule (`nplurals=3`), many translator comments documenting wording decisions.
- **Dependencies:** gettext + upstream POT churn; formatting safety required for `c-format` entries.
- **Integration role:** End-user diagnostics and CLI text for Romanian locale.
- **Risks:** Contains `#, fuzzy` entry for light-source metadata; some wording drift/inconsistency in RTP “depayloader/payloader” terminology may confuse technical users.
- **Study notes:** High coverage and active maintenance; reviewer should focus on semantic consistency, not missing-string volume.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/ru.po`
- **Purpose:** Russian translation catalog for gst-plugins-base.
- **Important symbols/config:** `PO-Revision-Date: 2024-03-27` while POT date is 2026; plural form is set correctly for Russian (`nplurals=3`).
- **Dependencies:** gettext pipeline and upstream msgid updates.
- **Integration role:** Russian UX for playback/recording, pipeline, metadata, and CLI interactions.
- **Risks:** Clear lag vs current POT; multiple untranslated `msgstr ""` entries (notably plugin-installation status block and some newer metadata strings), plus several `#, fuzzy` markers.
- **Study notes:** Needs sync pass against 2026 template; prioritize empty strings and fuzzy entries before stylistic cleanup.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/sk.po`
- **Purpose:** Slovak localization file.
- **Important symbols/config:** Very old header (`PO-Revision-Date: 2016-05-20`, `Project-Id-Version: 1.7.90`) against 2026 POT; plural-forms line appears malformed (`\\n;` artifact).
- **Dependencies:** gettext tooling, POT merge quality.
- **Integration role:** Slovak output for core playback and tool messages, but currently partial.
- **Risks:** Many untranslated strings (`msgstr ""`), many fuzzy flags, stale terminology, and visible typos; high probability of fallback-to-English in runtime.
- **Study notes:** This file needs substantial modernization (header, plural rule validation, bulk translation completion, technical term normalization).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/sl.po`
- **Purpose:** Slovenian translation catalog for gst-plugins-base.
- **Important symbols/config:** Current metadata (`PO-Revision-Date: 2026-01-05`, `Project-Id-Version: 1.27.90`), plural rule for Slovenian (`nplurals=4`), broad `c-format` usage.
- **Dependencies:** gettext and stable placeholder handling.
- **Integration role:** Full Slovenian localization for errors, codec/type labels, and CLI option/help text.
- **Risks:** Mostly complete, but at least one `#, fuzzy` remains (light-source description) and there are isolated semantic inconsistencies (some autoaudio/autovideo term mismatches).
- **Study notes:** Near production-ready; best effort now is targeted QA on inconsistent terms and fuzzy cleanup.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/sq.po`
- **Purpose:** Albanian translation file, historically for old `gst-plugins`.
- **Important symbols/config:** Extremely old header (`Project-Id-Version: 0.8.3`, `PO-Revision-Date: 2004-08-07`), no modern plural metadata visible, many `fuzzy` carry-overs.
- **Dependencies:** gettext merge process, but file appears largely unmaintained.
- **Integration role:** Intended Albanian localization, currently mostly non-functional due to sparse coverage.
- **Risks:** Large volume of empty `msgstr`, obsolete project lineage, stale/incorrect fuzzy mappings; strong fallback-to-English behavior expected.
- **Study notes:** Treat as rebuild candidate rather than incremental fix; run full `msgmerge` + retranslation workflow.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/sr.po`
- **Purpose:** Serbian localization for gst-plugins-base.
- **Important symbols/config:** Up-to-date header (`PO-Revision-Date: 2026-01-14`, `Project-Id-Version: 1.27.90`), Serbian plural formula (`nplurals=3`), extensive coverage across runtime and CLI strings.
- **Dependencies:** gettext and upstream msgid stability.
- **Integration role:** Supplies Serbian UI/diagnostic text for playback stack and related tools.
- **Risks:** Mostly complete; residual `#, fuzzy` (light-source description) and some wording/typo quality issues in technical phrasing.
- **Study notes:** Maintenance is active; needs focused QA pass rather than structural overhaul.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/sv.po`
- **Purpose:** Swedish translation catalog for gst-plugins-base.
- **Important symbols/config:** Current and aligned (`PO-Revision-Date: 2026-02-22`, POT also 2026), high-coverage file with consistent `c-format` handling.
- **Dependencies:** gettext runtime and build-time merge checks.
- **Integration role:** Swedish localization for pipeline diagnostics, media type names, and gst-play option/help output.
- **Risks:** Minimal; one `#, fuzzy` remains around light-source description, otherwise coverage is strong.
- **Study notes:** Good reference-quality locale; useful comparator for terminology and completeness audits.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/po/tr.po`
- **Purpose:** Turkish localization file for gst-plugins-base.
- **Important symbols/config:** Stale header (`PO-Revision-Date: 2021-10-04`, `Project-Id-Version: 1.19.2`) versus 2026 POT; plural rule fixed to single form (`nplurals=1`) which is expected for Turkish.
- **Dependencies:** gettext merge/update path and translator maintenance.
- **Integration role:** Turkish-facing errors, codec labels, metadata descriptors, and CLI text.
- **Risks:** Multiple untranslated `msgstr ""` blocks (notably missing-plugin-install flow and newer strings), plus fuzzy entries and some grammatical/terminology drift.
- **Study notes:** Requires refresh to current POT and targeted cleanup of empty/fuzzy entries before style refinements.

