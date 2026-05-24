# Research: sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory2.tab-backward

Source group: `group-010764-af24aadfd59d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/basic.left`
- **Purpose:** Expected focus traversal sequence for `Left` key navigation in the basic fixture.
- **Important symbols/config:**  
  - `entry2 GtkText` then `entry1 GtkText`  
  - `STOP` indicates traversal should terminate (no wrap).
- **Dependencies:** Depends on widget IDs and focusability defined in `basic.ui`.
- **Integration role:** Golden-output file consumed by focus-chain test logic to assert leftward traversal order.
- **Risks:** Fragile to UI reorder/renaming in `basic.ui`; any focus policy changes will break expected output.
- **Study notes:** `GtkText` appears to denote text-editing focus context for `GtkEntry`.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/basic.right`
- **Purpose:** Expected `Right` key focus order for the same basic fixture.
- **Important symbols/config:** `entry1 GtkText` → `entry2 GtkText` → `STOP`.
- **Dependencies:** `basic.ui` entry order and directional navigation behavior.
- **Integration role:** Symmetric counterpart to `basic.left` validating directional focus consistency.
- **Risks:** Same brittleness as `basic.left` around widget order/focus flags.
- **Study notes:** Demonstrates directional inversion relative to `.left`.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/basic.tab`
- **Purpose:** Expected forward keyboard tab-chain for the basic fixture.
- **Important symbols/config:** `entry1 GtkText` → `entry2 GtkText` → `WRAP`.
- **Dependencies:** Focus-chain/tab-order semantics in GTK for `GtkEntry`.
- **Integration role:** Validates cyclic tab traversal (wrap behavior) in minimal layout.
- **Risks:** `WRAP` expectation may change if focus loop policy is altered.
- **Study notes:** Distinguishes tab behavior (`WRAP`) from arrow behavior (`STOP`).

## `sources/desktop/gtk/testsuite/gtk/focus-chain/basic.tab-backward`
- **Purpose:** Expected reverse tab traversal (`Shift+Tab`) for basic fixture.
- **Important symbols/config:** `entry2 GtkText` → `entry1 GtkText` → `WRAP`.
- **Dependencies:** Same UI and focus-loop assumptions as `basic.tab`.
- **Integration role:** Ensures backward tab order is exact reverse of forward order.
- **Risks:** Any explicit `focus-chain` override in UI/container would invalidate this baseline.
- **Study notes:** Good minimal reference for understanding expected file format.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/basic.ui`
- **Purpose:** Minimal GtkBuilder UI fixture with two entries inside a `GtkBox` in a `GtkWindow`.
- **Important symbols/config:** `id="entry1"`, `id="entry2"`, each with `name` property set.
- **Dependencies:** GTK Builder XML parser; focus-chain tests that load this UI.
- **Integration role:** Source UI whose focus behavior is asserted by the `basic.*` expectation files.
- **Risks:** Small structural edits (child order, sensitivity, focusable properties) directly affect expected chains.
- **Study notes:** Simple controlled fixture used to isolate traversal behavior.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory.down`
- **Purpose:** Expected focus movement for `Down` navigation in widget-factory fixture.
- **Important symbols/config:** `GtkScale` ×3 → `GtkNotebook` → `STOP`.
- **Dependencies:** Focusable widget subset present/active in `widget-factory.ui`.
- **Integration role:** Directional traversal golden file for a dense real-world-like UI.
- **Risks:** Sensitive to platform/theme/input-controller differences if directional focus heuristics vary.
- **Study notes:** Repeated class names imply multiple instances traversed in sequence, not unique IDs.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory.left`
- **Purpose:** Expected `Left` traversal result in widget-factory fixture.
- **Important symbols/config:** `GtkNotebook` then `WRAP`.
- **Dependencies:** Notebook focus behavior and left-direction handling in current focused context.
- **Integration role:** Validates one-step left traversal with wrap in this scenario.
- **Risks:** Highly context-dependent; if initial focus anchor changes, this output may no longer hold.
- **Study notes:** Minimal chain suggests constrained directional movement path for this key in this fixture state.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory.right`
- **Purpose:** Expected `Right` directional traversal sequence for widget-factory fixture.
- **Important symbols/config:** `GtkEntry GtkText` → `GtkToggleButton` → `GtkButton` → `GtkScale` → `GtkTextView` → `STOP`.
- **Dependencies:** Composite focus contexts (`GtkEntry` + text context marker), and ordered focus candidates from `widget-factory.ui`.
- **Integration role:** Checks richer directional focus path across mixed control types.
- **Risks:** Breaks on widget sensitivity/focusability changes (many controls in UI are disabled).
- **Study notes:** Type-only expectations indicate matcher likely checks class path rather than IDs.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory.tab`
- **Purpose:** Expected full forward tab-chain through the widget-factory fixture.
- **Important symbols/config:** Long ordered list across entries, toggles, spin/check/buttons, scales, tree/text views, notebooks, ending `WRAP`.
- **Dependencies:** Focusable-state filtering, container tab order, internal child focus behavior.
- **Integration role:** Primary regression oracle for forward keyboard accessibility traversal in complex UI.
- **Risks:** Very brittle to any UI edits; even non-visual changes (`sensitive`, `can-focus`, child insertion) can reorder chain.
- **Study notes:** Includes both data widgets (`GtkTreeView`, `GtkTextView`) and structural widgets (`GtkNotebook`) in sequence.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory.tab-backward`
- **Purpose:** Expected reverse tab-chain for widget-factory fixture.
- **Important symbols/config:** Reverse-ordered long list ending in `WRAP`.
- **Dependencies:** Same as forward tab file, plus reverse traversal semantics.
- **Integration role:** Ensures backward traversal symmetry and no skipped/extra focus stops.
- **Risks:** Mismatch with forward file can reveal subtle focus-cycle bugs; both must be kept in sync with fixture evolution.
- **Study notes:** Useful for spotting non-symmetric focus anomalies if compared programmatically to forward list.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory.ui`
- **Purpose:** Large GtkBuilder fixture (sanitized copy of Widget Factory) used to stress-test focus traversal across many widget types and containers.
- **Important symbols/config:**  
  - Declares many `GtkAdjustment`, models (`GtkListStore`, `GtkTreeStore`), text buffers/tags, menus/popovers/dialogs.  
  - Main window: `GtkApplicationWindow id="window"` with `GtkStack` pages and extensive nested controls (entries, toggles, scales, list/tree/text views, notebooks, action bars, dialogs, etc.).  
  - Comment notes custom classes/callbacks removed for pure GtkBuilder loadability.
- **Dependencies:** GTK4 Builder XML, menu/action wiring (`action` attributes), icon/theme availability, and test harness selecting the relevant focus context.
- **Integration role:** Canonical complex fixture backing `widget-factory.*` and likely `widget-factory2.*` expected focus-chain files.
- **Risks:**  
  - Extremely high maintenance cost: tiny structural edits can invalidate many expectation files.  
  - Mixed sensitive/insensitive widgets increase risk of subtle traversal changes across GTK versions.  
  - Duplicate or dense widget patterns can obscure which instance caused a mismatch.
- **Study notes:** For debugging focus test failures, map expected class sequences to specific pages/containers and filter out `sensitive=0` controls first.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory.up`
- **Purpose:** Expected `Up` directional traversal sequence in widget-factory fixture.
- **Important symbols/config:** `GtkNotebook` → `GtkScale` ×3 → `STOP`.
- **Dependencies:** Same directional-focus engine as `.down`, but reversed path from current context.
- **Integration role:** Complements `.down` to verify vertical navigation consistency.
- **Risks:** Susceptible to focus-anchor/context shifts; class-only matching may hide instance-level ambiguity.
- **Study notes:** Sequence is inverse-shaped relative to `.down` (not necessarily strict reverse ordering, but same widget classes involved).

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory2.tab`
- **Purpose:** Expected forward tab-chain for an alternate widget-factory focus scenario (`widget-factory2`).
- **Important symbols/config:** Traversal includes spin/toggle/text/listbox-row/switch/scale/calendar/iconview/expander/button-heavy path, ending `WRAP`.
- **Dependencies:** Same underlying `widget-factory.ui` widget graph (or a scenario-specific subset chosen by test harness).
- **Integration role:** Adds coverage for a different page/region/focus root than `widget-factory.tab`.
- **Risks:** Context ambiguity (without harness code) makes failures harder to localize; listbox row focus behavior can vary with activatable/selectable config.
- **Study notes:** Presence of `GtkListBoxRow` and `GtkCalendar` suggests this scenario exercises page-2 style content areas.

## `sources/desktop/gtk/testsuite/gtk/focus-chain/widget-factory2.tab-backward`
- **Purpose:** Expected reverse tab-chain for `widget-factory2` scenario.
- **Important symbols/config:** Reverse list matching forward scenario’s focusable set, ending `WRAP`.
- **Dependencies:** Reverse traversal semantics and the exact same scenario context as `widget-factory2.tab`.
- **Integration role:** Confirms backward accessibility traversal for this alternate complex path.
- **Risks:** Divergence from forward file indicates regression or stale expectation update.
- **Study notes:** Compare against `widget-factory2.tab` to verify approximate reverse parity and detect missing stops.

