# Research: sources/desktop/plasma-workspace/kcms/colors/ui/AccentColorUI.qml

Source group: `group-012549-eb5c959f4447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/colors/ui/AccentColorUI.qml`

- **Purpose:** Accent-color selector UI for the Colors KCM, with three modes: scheme-provided accent, wallpaper-derived accent, or custom accent.
- **Important symbols/configuration:**
  - `colorModeBox` (`QQC2.ComboBox`) drives mode switching using `currentIndex` mapped to `kcm.accentColor` + `kcm.accentColorFromWallpaper`.
  - `colorRepeater.model` is the built-in fixed palette (10 hex colors).
  - `ColorRadioButton` inline component customizes radio visuals/hover/focus for color swatches.
  - `Platform.ColorDialog` persists chosen color into `kcm.accentColor` and `kcm.lastUsedCustomAccentColor`.
  - `customColorIndicator` renders complementary background and hosts custom swatch + picker button.
- **Dependencies:**
  - QtQuick/Layouts/Controls/Templates, `Qt.labs.platform` (`ColorDialog`), Kirigami units/theme.
  - Strong runtime dependency on `kcm` context properties: `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`.
- **Integration role:**
  - Embedded in main KCM header; acts as the primary accent-color control that updates KCM state, which then re-tints previews in the scheme grid.
- **Risks/gotchas:**
  - Mode transitions mutate multiple backend properties; ordering matters (possible transient UI state if bindings/signals race).
  - Uses string `"transparent"` as sentinel for “no explicit accent”; this convention must stay aligned with backend semantics.
  - `isCustomColor` references `root.accentColor`; this is cross-context coupling to parent context and can be fragile if component reuse/context changes.
  - Manual rebinding in `onToggled` (`checked = Qt.binding(...)`) is subtle and easy to break during refactors.
- **Study notes:**
  - Verify backend contract for transparent sentinel and wallpaper mode precedence.
  - Trace who writes/reads `lastUsedCustomAccentColor` to confirm persistence behavior.
  - If debugging odd custom-color visibility, start with `isCustomColor` expression and context resolution for `root`.

## FILE: `sources/desktop/plasma-workspace/kcms/colors/ui/main.qml`

- **Purpose:** Full Colors KCM page: searchable/filterable grid of color schemes, accent controls, scheme preview rendering, install/delete/edit actions, and feedback messages.
- **Important symbols/configuration:**
  - Root type `KCM.GridViewKCM`; `view.model = kcm.filteredModel`, `view.currentIndex = selectedSchemeIndex`.
  - Two `Binding`s connect UI (`searchField`, `filterCombo`) to model query/filter.
  - `readonly property var accentColor` converts backend `transparent` sentinel to `undefined` for fallback expressions (`a || b` pattern).
  - Header includes `AccentColorUI`, search field, filter combo.
  - Delegate preview heavily uses `kcm.tinted(...)`, `kcm.accentBackground(...)`, `kcm.accentForeground(...)` to simulate tinted scheme.
  - Actions: install from file, KNewStuff fetch, edit, delete/undo per scheme.
  - `DropArea` and file dialog both route `.colors` install to `kcm.installSchemeFromFile`.
- **Dependencies:**
  - Qt modules (`QtCore`, `QtQuick`, `QtQuick.Controls`, dialogs/layouts/templates/QML), Kirigami, KCM utils, KNewStuff, private colors enum module.
  - Backend `kcm` API surface is broad: filtered model, save/edit/install/delete flow, tint helpers, warning/success/error signals.
- **Integration role:**
  - Central orchestrator between user interactions and backend color-scheme management.
  - Hosts the visual preview logic that reflects both scheme data and current accent mode/color.
- **Risks/gotchas:**
  - Complex delegate theming can hide regressions: many theme colors are conditionally tinted and depend on accent state.
  - Pending deletion is UI-local (`model.pendingDeletion`) until save/apply flow; user may misinterpret immediate persistence.
  - Multiple message surfaces (`notInstalledWarning`, `infoLabel`) require explicit visibility coordination.
  - Drag/drop and file dialog share install path; error handling consistency depends on backend signals.
- **Study notes:**
  - Read corresponding C++ KCM backend to map each called method/property/signal and confirm side effects.
  - Validate accent behavior by testing all three modes against preview rendering, especially titlebar/button/frame highlight paths.
  - For maintenance, isolate tinting rules first; they are the highest cognitive-load area and most likely regression source.

