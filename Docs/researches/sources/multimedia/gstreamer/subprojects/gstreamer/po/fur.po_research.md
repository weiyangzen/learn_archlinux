# Research: sources/multimedia/gstreamer/subprojects/gstreamer/po/fur.po

Source group: `group-025276-6faa10f1d049`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gstreamer/po/fur.po`
- **Purpose:** Friulian (`fur`) gettext catalog for GStreamer core/user-facing strings (CLI options, runtime errors, tag/metadata labels, pipeline status messages).
- **Key symbols/config:** PO header fields (`Project-Id-Version: 1.24.0`, `POT-Creation-Date: 2026-01-05`, `Plural-Forms: nplurals=2; plural=(n != 1);`), many `c-format` entries, some `#, fuzzy` entries, and some empty `msgstr` (e.g., `grouping`, `container-specific-track-id`, several runtime lines).
- **Dependencies:** GNU gettext PO tooling and GStreamer i18n extraction template (`msgid` set from core sources). Correct `%s/%d/%u` placeholder preservation is required.
- **Integration role:** Loaded when locale is Friulian; affects diagnostics/UX text in tools and core library error reporting.
- **Risks:** Translation lag vs POT date, unfinished/fuzzy entries, possible terminology drift, and typo-level quality issues that can degrade UX; `c-format` mismatch risk if edited incorrectly.
- **Study notes:** Good coverage breadth; prioritize fuzzy/empty entries and verify technical tokens (`caps`, `pipeline`, `EOS`, format placeholders) against current English template.

## `sources/multimedia/gstreamer/subprojects/gstreamer/po/gl.po`
- **Purpose:** Galician (`gl`) translation catalog for the same GStreamer core string domains.
- **Key symbols/config:** Very old catalog revision (`PO-Revision-Date: 2012-12-15`) vs `POT-Creation-Date: 2026-01-05`; many `#, fuzzy` and multiple empty `msgstr` for newer keys.
- **Dependencies:** Gettext PO pipeline; relies on stable `msgid` keys from GStreamer source extraction.
- **Integration role:** Provides Galician localization where available; falls back to source language for untranslated strings.
- **Risks:** High staleness risk, partial translations, outdated terminology, and possible inconsistent style across old/new strings.
- **Study notes:** This file is a strong candidate for refresh/merge from latest POT; fuzzy cleanup and placeholder audits should be first pass.

## `sources/multimedia/gstreamer/subprojects/gstreamer/po/hr.po`
- **Purpose:** Croatian (`hr`) localization for GStreamer core/tool messages.
- **Key symbols/config:** Recent and actively maintained (`Project-Id-Version: 1.27.90`, `POT-Creation-Date: 2026-01-25`, `PO-Revision-Date: 2026-01-07`), plural rule with 3 forms (`nplurals=3`), broad translation completeness, many `c-format` entries.
- **Dependencies:** Standard gettext handling; strict placeholder fidelity due to dense runtime/status formatting.
- **Integration role:** Likely near-complete Croatian UX for CLI/runtime diagnostics, metadata keys, and pipeline state traces.
- **Risks:** Lower completeness risk than others, but still sensitive to placeholder integrity and technical term consistency (e.g., `caps`, `pad`, `pipeline` semantics).
- **Study notes:** Useful reference baseline for newer message coverage and for checking which msgids are recently added in POT.

## `sources/multimedia/gstreamer/subprojects/gstreamer/po/hu.po`
- **Purpose:** Hungarian (`hu`) translation catalog for GStreamer messages.
- **Key symbols/config:** `PO-Revision-Date: 2022-10-18` with `POT-Creation-Date: 2026-01-05`; plural forms set to 2; contains fuzzy and untranslated entries (notably some newer keys near bottom).
- **Dependencies:** Gettext PO system and GStreamer message template evolution.
- **Integration role:** Supplies Hungarian UI/error text for translated keys, fallback for missing ones.
- **Risks:** Medium staleness, mixed completeness, and potential semantic drift in technical wording; placeholder safety remains critical.
- **Study notes:** Review fuzzy markers and empty `msgstr` first; then align newer operational strings (`PROGRAM-NAME`, `container-specific-track-id`, etc.) with current glossary conventions.

## `sources/multimedia/gstreamer/subprojects/gstreamer/po/id.po`
- **Purpose:** Indonesian (`id`) PO catalog for GStreamer command/runtime/metadata strings.
- **Key symbols/config:** Fairly recent revision (`PO-Revision-Date: 2024-03-07`) against POT `2026-01-05`; `Plural-Forms: nplurals=1; plural=0;`; mostly populated with some fuzzy markers.
- **Dependencies:** Gettext runtime/build integration; correct handling of formatted messages and technical tokens.
- **Integration role:** Indonesian localization layer for core tools and message output.
- **Risks:** Moderate update lag for newly added msgids, occasional wording quality issues, and potential mistranslations in technical terms (`caps`, `demultiplex/multiplex`, etc.).
- **Study notes:** Coverage is comparatively strong; prioritize 2026 POT delta sync and targeted QA on fuzzy/technical strings plus `%`-format correctness.

