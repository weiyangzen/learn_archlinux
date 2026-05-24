# Research: sources/multimedia/gstreamer/subprojects/gstreamer/po/zh_CN.po

Source group: `group-025281-571ecaf412cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/po/vi.po`

- **Purpose**: Vietnamese gettext catalog for GStreamer core/library/tool messages (CLI options, runtime errors, pipeline diagnostics, metadata/tag labels).
- **Important symbols/config**:
  - PO header metadata drives locale behavior: `Language: vi`, `Plural-Forms: nplurals=1; plural=0;`.
  - `#, c-format` entries require placeholder fidelity (`%s`, `%d`, `%u`, etc.).
  - `#, fuzzy` marks uncertain translations; `#~` marks obsolete strings.
  - Several new msgids in this chunk are still untranslated (`msgstr ""`).
- **Dependencies**: GNU gettext PO/MO workflow; GStreamer sources that emit these msgids; build/install locale packaging for `vi`.
- **Integration role**: User-facing text layer for gst tools and core runtime diagnostics; affects UX, supportability, and local debugging quality.
- **Risks**:
  - **High staleness**: `PO-Revision-Date` is 2017 while POT is 2026, so drift is significant.
  - **Coverage gaps**: untranslated entries (for example `container-specific-track-id`, `Invalid URI`, `No such property`, pipeline validation strings) cause English fallback.
  - **Quality drift**: many `fuzzy` entries and older wording increase ambiguity in troubleshooting output.
  - **Formatting risk**: any c-format mismatch can break/garble runtime messages.
- **Study notes**:
  - Prioritize resolving untranslated + fuzzy entries introduced after older revisions.
  - Run `msgfmt --check --check-format` to catch placeholder/format issues.
  - Build a term glossary for core terms (`caps`, `pad`, `pipeline`, `preset`) and normalize across all Vietnamese strings.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/po/zh_CN.po`

- **Purpose**: Simplified Chinese localization for the same GStreamer message surface (options, errors, pipeline state logs, tags/metadata vocabulary).
- **Important symbols/config**:
  - Header is recent and aligned with modern tree (`Project-Id-Version: 1.27.90`, 2026 dates).
  - Uses `nplurals=1; plural=0;` and extensive `c-format` messages.
  - Contains active and obsolete (`#~`) entries, indicating ongoing maintenance.
- **Dependencies**: gettext tooling, msgid stability in upstream GStreamer, locale packaging for `zh_CN`.
- **Integration role**: Primary Chinese UX for gst command-line tools and runtime error output; also localizes media tag names used by inspection/tagging paths.
- **Risks**:
  - Semantic mistranslations exist despite good coverage (example: `"%s" is a directory.` translated as “不是目录”, inverted meaning).
  - Terminology inconsistency in some metadata labels (`episode number`, `preview image`, some `caps` wording) may confuse operators.
  - Minor textual defects (parenthesis/type wording in datetime description) can reduce precision in docs/help output.
- **Study notes**:
  - Do a targeted semantic QA pass on high-impact diagnostics and file/URI errors.
  - Validate `%` placeholders and positional formats (`%2$s`) with `msgfmt --check-format`.
  - Compare with English source for strings that can invert operational meaning.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/po/zh_TW.po`

- **Purpose**: Traditional Chinese localization for GStreamer messages, with translator-side terminology guidance embedded in comments.
- **Important symbols/config**:
  - Header shows language config (`zh_TW`, single plural form) but older `PO-Revision-Date` (2021) against 2026 POT.
  - Rich translator notes define term policy (keep certain GStreamer technical terms untranslated).
  - Many `fuzzy` and multiple empty `msgstr` entries in this chunk.
- **Dependencies**: gettext lifecycle, terminology consistency with team glossary/comments, GStreamer msgid updates, locale packaging for `zh_TW`.
- **Integration role**: Traditional Chinese output path for gst runtime/tooling; translator comments indicate this file doubles as a terminology reference for maintainers.
- **Risks**:
  - **Update lag**: likely missing/unfinished coverage for newer msgids.
  - Untranslated and fuzzy entries create mixed-language runtime output.
  - Some semantic/terminology issues (example: “Colon-separated paths” rendered as “以分號分隔”) can mislead config usage.
  - Inconsistent translation style (technical English retained in places, localized elsewhere) may reduce readability.
- **Study notes**:
  - First pass: clear empty `msgstr` + fuzzy items for newly added strings.
  - Second pass: reconcile delimiter/option semantics and command-help accuracy.
  - Preserve intended glossary policy, but enforce consistency and correctness with automated `msgfmt` checks and focused reviewer pass.

