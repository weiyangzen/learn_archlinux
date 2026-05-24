# Research: sources/desktop/qtbase/tests/squish/qlayout_testsetup/suite_qlayout/shared/scripts/names.js

Source group: `group-017431-d31f7ddf0929`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/squish/qlayout_testsetup/suite_qlayout/shared/scripts/names.js`

- **Purpose**
  - Central Squish object map for the `suite_qlayout` test setup.
  - Exports reusable locator objects for widgets in a `MainWindow`, so test scripts can reference stable names instead of repeating raw selector maps.

- **Important symbols / configuration**
  - `mainWindow`: root selector (`type: "MainWindow"`, `unnamed`, `visible`).
  - Most exports are widget selectors constrained by `window: mainWindow` plus `type`, optional `text`, `occurrence`, and relative-position keys.
  - Positional/relationship selectors used heavily:
    - `aboveWidget`, `leftWidget`, `parentWidget`.
  - Disambiguation strategy:
    - `occurrence` for repeated widget types (e.g., `qComboBox`, `qComboBox_3`).
    - Same-name line edits separated by `occurrence` (`qtSpinboxLineeditQLineEdit`, `_2`).

- **Dependencies**
  - Imports `{ RegularExpression, Wildcard }` from `objectmaphelper.js`; in this snippet they are not used directly.
  - Depends on Squish object map semantics and Qt widget class names (`QLabel`, `QLineEdit`, `QComboBox`, etc.).

- **Integration role**
  - Shared script layer consumed by Squish test cases in this suite.
  - Provides a single source of truth for UI element identification during layout-related UI automation.

- **Risks / fragility**
  - `occurrence`-based selectors are brittle if widget creation/order changes.
  - Relative selectors (`aboveWidget`, `leftWidget`) can break on layout refactors or platform-specific geometry differences.
  - Potential type inconsistencies that may indicate mapping mistakes:
    - `o123QDateTimeEdit` has `type: "QCheckBox"`.
    - `o123QSpinBox` has `type: "QPushButton"`.
  - `text: 123`-anchored selectors are fragile if UI text/localization changes.

- **Study notes**
  - Verify whether the two apparent type mismatches are intentional legacy aliases or real defects.
  - Prefer semantic identifiers (`name`, objectName) over `occurrence` where possible for long-term stability.
  - Check downstream tests to see which exports are actually used; unused/incorrect entries can silently accumulate and mislead maintenance.

