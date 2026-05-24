# Research: sources/input/libxkbcommon/changes/keymap-text-format/+redirect-key-auto-keycode.breaking.md

Source group: `group-022722-2aa20bf1c15d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/changes/keymap-text-format/+redirect-key-auto-keycode.breaking.md`

- **Purpose**: Documents a breaking behavior change in keymap text format for `RedirectKey()`.
- **Important symbols/config**:
  - `RedirectKey()`
  - `keycode` parameter default
  - new special value `auto` (`[auto](@ref redirect-key-auto)`)
- **Dependencies**:
  - Depends on the `auto` keycode feature being defined and resolvable.
  - Cross-references internal docs via `@ref redirect-key-auto`.
- **Integration role**:
  - Signals downstream parsers/config authors that omitted `keycode` no longer means “invalid”; it now implies contextual resolution.
- **Risks**:
  - Behavioral drift in existing keymaps/tests that assumed omission produced an invalid/unset keycode.
  - Potential silent changes if tooling relied on previous invalid-default semantics.
- **Study notes**:
  - Treat this as both a doc update and compatibility boundary.
  - Verify parser/runtime handling for omitted `keycode` in `RedirectKey()` call sites.

---

### `sources/input/libxkbcommon/changes/keymap-text-format/+redirect-key-auto-keycode.feature.md`

- **Purpose**: Introduces the `auto` default for `RedirectKey(keycode=...)` and explains resolution semantics.
- **Important symbols/config**:
  - `RedirectKey(...)`
  - `keycode=auto` (implicit or explicit)
  - Example resolution: action on `<AB01>` resolves to `keycode=<AB01>`.
- **Dependencies**:
  - Requires action-location context (the containing key) at parse/resolve time.
  - Linked reference: `@ref redirect-key-auto`.
- **Integration role**:
  - Defines canonical behavior that supports simpler keymap authoring (implicit parameter).
  - Likely foundational for the breaking-note file and parser/action resolver logic.
- **Risks**:
  - Resolver bugs could map to wrong key in transformed/generated keymaps.
  - Ambiguity risk in edge contexts (not shown here) where action location may be indirect.
- **Study notes**:
  - Confirm whether resolution happens at parse time vs later normalization.
  - Add/inspect tests for implicit vs explicit `keycode=auto` equivalence.

---

### `sources/input/libxkbcommon/changes/keymap-text-format/.gitignore`

- **Purpose**: Repository hygiene file for this changelog subdirectory.
- **Important symbols/config**:
  - No content provided in snippet.
- **Dependencies**:
  - None visible from provided content.
- **Integration role**:
  - Likely intended to ignore generated/local artifacts for this subtree, but currently not observable.
- **Risks**:
  - Empty file may indicate no ignore rules; could allow accidental local artifact commits if artifacts are produced here.
- **Study notes**:
  - No substantive source semantics to analyze from current content.

---

### `sources/input/libxkbcommon/changes/keymap-text-format/124.feature.md`

- **Purpose**: Adds keymap format v2 support for additional overlay levels (`overlay3`–`overlay8`) and related controls.
- **Important symbols/config**:
  - `overlay3` … `overlay8` in key statements.
  - “corresponding keyboard controls”.
  - Overlap semantics via `@ref overlapping-overlays`.
  - Scope explicitly tied to `XKB_KEYMAP_FORMAT_TEXT_V2`.
- **Dependencies**:
  - Depends on keymap format v2 support path.
  - Depends on overlay conflict/overlap handling rules.
- **Integration role**:
  - Expands expressiveness of key definitions and control-plane configuration for complex overlay setups.
- **Risks**:
  - Overlay overlap can introduce precedence/conflict complexity.
  - Backward compatibility risk for consumers not fully v2-aware.
- **Study notes**:
  - Review how overlap is resolved (priority/order) in referenced docs/code.
  - Check parser and control validation paths for new overlay indices.

---

### `sources/input/libxkbcommon/changes/keymap-text-format/798.feature.md`

- **Purpose**: Adds `First`/`Last` group indices and masks, enabling direct handling of symbols like `ISO_Last_Group`.
- **Important symbols/config**:
  - `First`, `Last` group selectors.
  - Example interpretation:
    - `interpret ISO_Last_Group { action=LockGroup(group=Last); };`
  - `LockGroup(...)` action usage with symbolic group target.
- **Dependencies**:
  - Interpretation/action machinery for group lock behavior.
  - Group index/mask parser and evaluator updates.
- **Integration role**:
  - Improves standards-aligned keysym interpretation by allowing symbolic boundary groups instead of only numeric/group-specific forms.
- **Risks**:
  - Off-by-one or boundary bugs in group resolution.
  - Inconsistent behavior between index and mask paths if implemented separately.
- **Study notes**:
  - Validate both index and mask handling for `First`/`Last`.
  - Check interaction with existing group switching/locking semantics and tests.

