# Research: sources/base-system/polkit/test/data/usr/share/polkit-1/rules.d/10-testing.rules

Source group: `group-004350-b24142857b50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/polkit/test/data/usr/share/polkit-1/rules.d/10-testing.rules`

- **Purpose**
  - Test fixture for polkit JavaScript rule evaluation, explicitly marked as the `/usr/share/polkit-1/rules.d` variant.
  - Intended to support `test/polkitbackend/test-polkitbackendjsauthority.c` scenarios around rule ordering/precedence.

- **Important symbols / configuration**
  - `polkit.addRule(function(action, subject) { ... })` registers rule callbacks.
  - Checks `action.id` for:
    - `net.company.order0` → `polkit.Result.NO` (comment says an earlier rule should win)
    - `net.company.order1` → `polkit.Result.YES`
  - `subject` is present but unused.
  - JS formatting header indicates 4-space indent, no tabs.

- **Dependencies**
  - polkit JS rules runtime (availability of global `polkit`, `Result`, and callback API).
  - Action IDs defined in test inputs elsewhere.

- **Integration role**
  - Participates in deterministic authorization outcome tests by returning explicit YES/NO for specific action IDs.
  - Serves as one layer in multi-file rule-order tests (`10-...` vs later-numbered files).

- **Risks**
  - Behavior is order-sensitive; changes in file load order semantics can invalidate test expectations.
  - Hard-coded action IDs make fixture tightly coupled to matching test cases.

- **Study notes**
  - Compare with adjacent rule files to confirm expected “earlier rule wins” behavior for overlapping IDs.
  - Note this file uniquely returns `YES` for `order1`, which likely distinguishes precedence assertions.

---

## `sources/base-system/polkit/test/data/usr/share/polkit-1/rules.d/20-testing.rules`

- **Purpose**
  - Companion test fixture for the same polkit backend JS authority tests, focused on later rule file behavior.

- **Important symbols / configuration**
  - Three `polkit.addRule(...)` callbacks:
    - `net.company.order0` → `polkit.Result.NO`
    - `net.company.order1` → `polkit.Result.NO` (comment: earlier rule should win)
    - `net.company.order2` → `polkit.Result.NO` (comment: earlier rule should win)
  - Same JS style header as other fixture.
  - `subject` parameter unused throughout.

- **Dependencies**
  - Same polkit JS rule engine interfaces.
  - Matching action IDs in test harness.

- **Integration role**
  - Provides a later-numbered rules file (`20-...`) to validate precedence across files and potentially across rule directories.
  - Overlapping IDs (`order0`, `order1`) with other fixtures make it suitable for “first matching rule” assertions.

- **Risks**
  - Test fragility if loader ordering, merge behavior, or directory precedence changes.
  - Uniform `NO` responses may mask subtle logic regressions unless paired with complementary fixtures.

- **Study notes**
  - Key discriminator is overlap with other files (`order1` especially) to verify that this file does *not* override earlier expected outcomes.
  - `order2` appears unique here, useful for confirming fallback to later files when no earlier match exists.

