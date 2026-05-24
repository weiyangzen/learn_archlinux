# Research: sources/desktop/kwin/doc/windowspecific/kwin-rules-main-n-akregator.png

Source group: `group-010933-1b2a106c4976`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/doc/windowspecific/kwin-rule-editor.png`
- **Purpose:** UI screenshot asset for the KWin Windows-Specific docs, likely showing the Rule Editor dialog.
- **Important symbols/configuration:** No code symbols; this is a binary PNG (`IHDR`/`IDAT`/`IEND` chunks visible in dump).
- **Dependencies:** Likely referenced by nearby documentation source files in `doc/windowspecific` (image include links).
- **Integration role:** Visual aid for rule-editing workflow explanation.
- **Risks:** Screenshot drift vs current UI, binary-diff opacity in review, possible oversized asset.
- **Study notes:** Confirm usage with `rg "kwin-rule-editor.png" sources/desktop/kwin/doc`.

### `sources/desktop/kwin/doc/windowspecific/kwin-rules-main-n-akregator.png`
- **Purpose:** Screenshot for the “rules main” view using Akregator as an example window/app context.
- **Important symbols/configuration:** Binary PNG only; no programmable interfaces.
- **Dependencies:** Documentation page(s) that demonstrate rule matching/examples for a concrete app.
- **Integration role:** Example-driven illustration (likely helps explain per-app rules behavior).
- **Risks:** Example app name/UI may age poorly; screenshot can become misleading after UI updates.
- **Study notes:** Verify caption/text context where referenced to ensure Akregator example still matches behavior.

### `sources/desktop/kwin/doc/windowspecific/kwin-rules-main.png`
- **Purpose:** Core screenshot for the main KWin Rules dialog/page.
- **Important symbols/configuration:** Binary PNG asset; structural PNG chunks only.
- **Dependencies:** Same docs section as above, likely the primary image for rule configuration overview.
- **Integration role:** Baseline visual reference before drilling into subdialogs/options.
- **Risks:** If this is the anchor screenshot, staleness here impacts multiple explanations.
- **Study notes:** Check whether this file is reused in multiple pages and whether a single refresh can update all references.

### `sources/desktop/kwin/doc/windowspecific/kwin-rules-ordering.png`
- **Purpose:** Screenshot illustrating ordering/prioritization of rules.
- **Important symbols/configuration:** Binary PNG (non-code).
- **Dependencies:** Rule-precedence/order explanation text in docs.
- **Integration role:** Clarifies conflict resolution or evaluation sequence visually.
- **Risks:** High semantic risk if ordering UI changed (users may misunderstand precedence logic).
- **Study notes:** Cross-check with current behavior docs/tests to ensure ordering semantics in image still match runtime.

### `sources/desktop/kwin/doc/windowspecific/kwin-window-attributes.png`
- **Purpose:** Screenshot for window attributes panel/options in KWin rules.
- **Important symbols/configuration:** Binary PNG only.
- **Dependencies:** Attributes-focused subsection in windowspecific documentation.
- **Integration role:** Supports field-by-field explanation of configurable attributes.
- **Risks:** Attribute names/options may differ by version/theme/localization.
- **Study notes:** Validate against current UI labels; if docs are translated, ensure screenshot language aligns with page expectations.

**Group-level note:** All 5 files are documentation image assets (not source code). The main maintenance concern is **UI screenshot freshness and discoverability of binary changes**, not API correctness.

