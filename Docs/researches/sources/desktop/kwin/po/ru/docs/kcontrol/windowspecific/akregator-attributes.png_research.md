# Research: sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/akregator-attributes.png

Source group: `group-011140-3d9c4f8a1d1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/akgregator-info.png`

- **Purpose**: Screenshot asset for the RU translation of KWin Rules docs, used in the “Detect Window Properties” step for Akregator rule creation.
- **Important symbols/config**:
  - PNG, RGB, non-interlaced, `765x351`.
  - Referenced as `<imagedata fileref="akgregator-info.png" format="PNG"/>` in RU docbook (`index.docbook:1405`).
- **Dependencies**:
  - DocBook toolchain (`imagedata` lookup by relative `fileref`).
  - The surrounding translated instructional text in `index.docbook`.
- **Integration role**:
  - Visual proof for a specific workflow step; tightly coupled to the ordered list sequence in KWin rule setup.
  - Also part of the upstream English narrative flow (same filename used in `doc/windowspecific/index.docbook`).
- **Risks**:
  - Filename typo risk (`akgregator` vs `akregator`) is intentional here; renaming would break references.
  - Screenshot/UI drift risk: if KWin dialog layout changes, docs become stale while build still passes.
- **Study notes**:
  - Treat as immutable binary doc artifact unless you also update matching docbook references and translation context.
  - No safe semantic extraction from this chunk beyond metadata/usage; actual UI text inside image should be reviewed visually if needed.

---

### `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/akregator-attributes.png`

- **Purpose**: Screenshot for the RU guide step where rule attributes (Position/Size/Desktop) are enabled.
- **Important symbols/config**:
  - PNG, RGB, non-interlaced, `851x712`.
  - Referenced at RU `index.docbook:1455`.
- **Dependencies**:
  - Same DocBook image resolution path behavior.
  - Depends on matching workflow wording in nearby list item.
- **Integration role**:
  - Anchors the attribute-selection step in the tutorial sequence; likely one of the higher-information screenshots due to larger dimensions.
- **Risks**:
  - UI terminology drift (attribute names/parameter labels) can desync image and translated text.
  - Binary-only files are not diff-friendly in code review.
- **Study notes**:
  - If replacing, keep dimensions/aspect reasonable for generated HTML/PDF layout consistency.
  - Confirm both RU and upstream references if doing cross-locale cleanup.

---

### `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/akregator-fav.png`

- **Purpose**: Screenshot for initial Akregator window positioning/state before creating the rule.
- **Important symbols/config**:
  - PNG, RGB, non-interlaced, `1006x498`.
  - Referenced at RU `index.docbook:1317`.
- **Dependencies**:
  - DocBook rendering and chapter flow.
  - Adjacent instructional text describing desktop placement and sizing.
- **Integration role**:
  - Establishes the “before” state in the rule tutorial; prerequisite visual context for later detect/matching steps.
- **Risks**:
  - Larger width can impact narrow layouts if stylesheet handling changes.
  - Content can age quickly if Akregator theme/window decorations change.
- **Study notes**:
  - Keep in sync with the exact action order in ordered list; this asset is sequence-sensitive.

---

### `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/config-win-behavior.png`

- **Purpose**: Screenshot of titlebar context action path to open Window Manager settings.
- **Important symbols/config**:
  - PNG, RGB, non-interlaced, `749x496`.
  - Referenced at RU `index.docbook:1340`.
- **Dependencies**:
  - DocBook chapter/list structure and menu wording in translation.
- **Integration role**:
  - Connects GUI navigation step (“More Actions → Window Manager Settings…”) to visual confirmation.
- **Risks**:
  - Menu label or placement changes in KWin can make this misleading.
  - Translation mismatch risk if menu strings were updated but screenshot not refreshed.
- **Study notes**:
  - This screenshot is tightly tied to interaction affordance; prioritize refresh if UI action path changes.

---

### `sources/desktop/kwin/po/ru/docs/kcontrol/windowspecific/emacs-attribute.png`

- **Purpose**: Screenshot used in Emacs example rule section (ignore fullscreen request via geometry restriction setting).
- **Important symbols/config**:
  - PNG, RGB, non-interlaced, `852x716`.
  - Referenced at RU `index.docbook:2206`.
- **Dependencies**:
  - DocBook rendering and the Emacs-specific rule narrative.
- **Integration role**:
  - Demonstrates a different rule-use case than Akregator examples; broadens documentation coverage.
- **Risks**:
  - If rule option labels or behavior semantics change, screenshot may encode outdated guidance.
  - Binary localization assets duplicated across locales increase maintenance overhead.
- **Study notes**:
  - Useful checkpoint when auditing rule-parameter semantics across examples (`Force`, geometry restriction handling, etc.).
  - Keep an eye on consistency between this screenshot-driven step and the textual parameter explanation section.

