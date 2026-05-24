# Research: sources/multimedia/gstreamer/subprojects/gstreamer/po/el.po

Source group: `group-025274-ddb45ca3447a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/ca.po`
- **Purpose:** Catalan gettext catalog for GStreamer core/library + CLI/runtime messages (errors, pipeline state, plugin loading, metadata tag labels).
- **Important symbols/config:** Standard PO header; `Language: ca`; `Plural-Forms: nplurals=2; plural=n!=1;`; many `#, fuzzy`, `#, c-format`, `msgid_plural/msgstr[n]`, and `#~` obsolete entries.
- **Dependencies:** GNU gettext toolchain (`msgfmt/msgmerge`), GStreamer message domains and code paths emitting these `msgid`s.
- **Integration role:** Localizes user-visible text from tools like `gst-launch`/`gst-inspect` and core error/tag reporting.
- **Risks:** Very old translation base (`PO-Revision-Date: 2010-11-04`, `Project-Id-Version: 0.10.30.3`) with many fuzzy/untranslated `msgstr ""`; elevated risk of English fallback, terminology drift, and format-string mismatch regressions.
- **Study notes:** Prioritize fuzzy/empty entries for new options/messages (URI handling, pipeline diagnostics, TOC/progress outputs), then run format/plural validation.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/cs.po`
- **Purpose:** Czech localization catalog for the same GStreamer core/CLI string set.
- **Important symbols/config:** `Language: cs`; `Plural-Forms: nplurals=3; plural=(n==1)?0:(n>=2&&n<=4)?1:2;`; extensive pluralized entries and `c-format` messages; some fuzzy/untranslated records remain.
- **Dependencies:** gettext runtime + build-time merge/check; tied to evolving upstream POT template.
- **Integration role:** Provides Czech UI/terminal diagnostics and metadata vocabulary in media pipelines.
- **Risks:** Mid-aged catalog (`PO-Revision-Date: 2017-09-13`) with partial gaps (`msgstr ""` for some newer strings like `Invalid URI`/new CLI text), so mixed-language output is possible.
- **Study notes:** Keep Czech plural forms intact during updates; verify `%` placeholders and argument reordering in translated `c-format` strings.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/da.po`
- **Purpose:** Danish translation file for GStreamer runtime, tooling, and metadata terms.
- **Important symbols/config:** `Language: da`; `Plural-Forms: nplurals=2; plural=(n != 1);`; includes translator rationale comments (e.g., “conductor”), fuzzy markers, plural and format entries.
- **Dependencies:** gettext catalogs merged from POT; consumed by GStreamer i18n hooks.
- **Integration role:** Danish-facing logs/help/errors and tag/TOC/property text in command-line workflows.
- **Risks:** Some untranslated/fuzzy newer strings (`container-specific-track-id`, `Invalid URI`, etc.) and occasional terminology inconsistency (“caps” rendered variably), which may reduce UX consistency.
- **Study notes:** Good candidate for focused completion pass on blank/fuzzy entries plus terminology normalization for technical terms (`caps`, `pipeline`, `TTY`-related options).

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/de.po`
- **Purpose:** German localization for GStreamer with broad coverage across core errors, CLI options, and metadata labels.
- **Important symbols/config:** `Language: de`; `Plural-Forms: nplurals=2; plural=(n != 1);`; recent header (`POT-Creation-Date: 2026-01-25`, `PO-Revision-Date: 2026-01-22`), rich `c-format` handling, minimal fuzzy residue.
- **Dependencies:** gettext pipeline; aligned closely with current upstream template/messages.
- **Integration role:** Likely reference-quality locale for current branches; covers most modern options and diagnostics.
- **Risks:** Lower translation staleness risk than other files, but still sensitive to placeholder correctness and nuanced terminology (some literal keys like `interpreted-by` kept untranslated).
- **Study notes:** Use as quality baseline when reconciling older locales; compare msgid coverage deltas against this file.

### `sources/multimedia/gstreamer/subprojects/gstreamer/po/el.po`
- **Purpose:** Greek translation catalog for GStreamer core and CLI-visible strings.
- **Important symbols/config:** `Language: el`; `Plural-Forms: nplurals=2; plural=(n!= 1)`; many fuzzy/untranslated entries; includes legacy-style translations and obsolete `#~` lines.
- **Dependencies:** gettext merge/check flow and GStreamer message catalogs.
- **Integration role:** Greek localization of pipeline lifecycle logs, error messages, plugin/URI handling, and metadata field names.
- **Risks:** Highly stale (`PO-Revision-Date: 2010-11-29`, old project version) with numerous blank/fuzzy translations; high chance of partial English output and outdated wording for newer features.
- **Study notes:** Needs substantial refresh via `msgmerge` + translator pass; prioritize empty `msgstr`, fuzzy records, and all `c-format`/plural-sensitive entries first.

