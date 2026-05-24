# Research: sources/multimedia/gstreamer/subprojects/gstreamer/po/ru.po

Source group: `group-025279-1242f0d13ae9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/po/ro.po`
- **Purpose:** Romanian localization catalog for core GStreamer runtime/CLI messages (errors, pipeline diagnostics, plugin/registry options, metadata tag labels).
- **Key symbols/config:** Standard gettext PO headers; `Project-Id-Version: 1.27.90`, `POT-Creation-Date: 2026-01-25`, `PO-Revision-Date: 2026-01-06`, `Plural-Forms: nplurals=3...`; extensive `#, c-format` entries; plural blocks (`msgid_plural`); translator comments with rationale history.
- **Dependencies:** GNU gettext tooling (`msgfmt`, `msgmerge`), locale selection at runtime, source msgids from GStreamer core/tools.
- **Integration role:** Provides `ro` UI/console text for gst tools and core error domains; includes metadata/tag key descriptions used by inspect/discovery output.
- **Risks:** Some semantic drift in technical terms (notably translating `caps` as “majuscule” in several strings), occasional awkward/typo text; could mislead users in debugging contexts despite high coverage.
- **Study notes:** Treat as actively maintained; focus QA on technical terminology consistency (`caps`, `pad`, pipeline verbs) and `c-format` safety.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/po/ru.po`
- **Purpose:** Russian localization for the same GStreamer core/tooling message surface.
- **Key symbols/config:** Header shows `Project-Id-Version: 1.24.0`, `POT-Creation-Date: 2026-01-05`, `PO-Revision-Date: 2024-11-23`; Russian plural rule (`nplurals=3...`); many `#, fuzzy`; some untranslated `msgstr ""` (e.g., `ERROR: %s\n`, `Details:\n%s\n`).
- **Dependencies:** gettext runtime and PO build pipeline; strict placeholder compatibility for `c-format`.
- **Integration role:** Supplies `ru` strings for command options, runtime status, errors, tag/schema labels.
- **Risks:** Version lag vs POT plus fuzzy/untranslated entries means mixed Russian/English output; fuzzy matches around replaygain/flags may be semantically stale.
- **Study notes:** High-value cleanup targets: remove `fuzzy`, fill empty `msgstr`, run `msgfmt --check --check-format`, refresh via `msgmerge` against current POT.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/po/rw.po`
- **Purpose:** Kinyarwanda localization file, historically seeded from very old translations.
- **Key symbols/config:** Header is very stale (`Project-Id-Version: 0.8.8`, `PO-Revision-Date: 2005`), while POT date is 2026; large volume of `#, fuzzy`, many empty translations, many legacy/rough strings.
- **Dependencies:** gettext pipeline; plural config `nplurals=2`.
- **Integration role:** Intended `rw` locale provider, but currently functions as an incomplete/legacy catalog.
- **Risks:** Very high localization quality risk: outdated baseline, incomplete coverage, likely incorrect technical wording, and potential user confusion from mixed/blank outputs.
- **Study notes:** This is the highest-priority remediation file; likely needs partial retranslation rather than incremental polish.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/po/sk.po`
- **Purpose:** Slovak localization for GStreamer options/errors/metadata descriptors.
- **Key symbols/config:** `Project-Id-Version: 1.7.90`, `PO-Revision-Date: 2016-05-20`, POT is 2026; Slovak plural rule (`nplurals=3...`); several `fuzzy` entries and some untranslated modern strings.
- **Dependencies:** gettext + format-string correctness; catalog synced to evolving msgids.
- **Integration role:** `sk` output for gst-launch/gst-inspect style messaging and metadata field names.
- **Risks:** Maintenance lag introduces semantic drift and occasional mistranslations (including copied/wrong-target texts in some file-operation strings), reducing trust in diagnostics.
- **Study notes:** Medium-high priority update; run systematic QA for fuzzy lines, empty strings, and technical glossary normalization.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/po/sl.po`
- **Purpose:** Slovenian localization catalog for current GStreamer.
- **Key symbols/config:** Up-to-date header (`Project-Id-Version: 1.27.90`, `PO-Revision-Date: 2026-01-07`, POT 2026-01-25), plural rule with 4 forms (`nplurals=4...`), broad coverage, proper `c-format` usage.
- **Dependencies:** gettext runtime/build integration; locale-aware plural handling.
- **Integration role:** Primary `sl` message source for runtime errors, debug output, CLI options, and media tag semantics.
- **Risks:** Generally low; remaining risk is terminology choices in niche technical strings (`caps`/linking vocabulary) rather than coverage.
- **Study notes:** Good reference-quality locale among this group; use as a comparison baseline when harmonizing neighboring Slavic locales.

