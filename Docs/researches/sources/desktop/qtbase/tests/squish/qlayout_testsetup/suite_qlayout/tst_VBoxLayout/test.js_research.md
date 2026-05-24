# Research: sources/desktop/qtbase/tests/squish/qlayout_testsetup/suite_qlayout/tst_VBoxLayout/test.js

Source group: `group-017434-05816d208db8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qlayout_testsetup/suite_qlayout/tst_VBoxLayout/test.js`

### Purpose
Validates that selecting **“VBox Layout”** in the `qlayout` test app produces vertically ordered widgets, using Squish UI automation and geometric `y`-position checks.

### Important symbols and configuration
- `import * as names from 'names.js';`
Uses shared symbolic object names from the Squish object map module.
- `startApplication("qlayout");`
Launches the target Qt layout demo/test binary.
- `mouseClick(waitForObject(...))` and `waitForObjectItem(...)`
Drives the layout-type combobox to choose `"VBox Layout"`.
- `waitForObjectExists(...).geometry.y`
Captures vertical coordinates for six widgets:
  - `o123QLineEdit`
  - `qComboBox`
  - `qComboBox_3`
  - `o123QDateTimeEdit`
  - `o123QDateTimeEdit_2`
  - `o123QSpinBox_2`
- `test.compare((a < b), true);`
Asserts strict increasing `y` values across adjacent widgets.

### Dependencies
- Squish runtime APIs (`startApplication`, `waitForObject`, `waitForObjectItem`, `waitForObjectExists`, `mouseClick`, `test.compare`).
- Qt object-name mapping in `names.js`.
- A runnable `qlayout` app with expected widgets and combobox entries.

### Integration role
This is a focused GUI regression test in the `suite_qlayout` Squish suite, specifically covering VBox behavior by checking concrete positional ordering rather than visual snapshots.

### Risks and limitations
- Uses implicit globals (`first`, `second`, etc. without `let/const`), which can leak state in JS and reduce isolation.
- Asserts only relative ordering, not spacing/alignment/margins; significant layout defects could still pass.
- Sensitive to object-map/name drift (`names.js`) and UI text changes (`"VBox Layout"`).
- Relies on coordinate geometry at runtime; async rendering/timing issues could cause flakes if widgets are not fully settled.

### Study notes
- This test encodes VBox semantics as monotonic `y` ordering.
- Good candidate for hardening with explicit variable declarations and optional checks for non-overlap/minimum spacing.
- Companion tests for HBox/Grid likely follow a similar pattern and are useful for cross-comparison of test strategy.

