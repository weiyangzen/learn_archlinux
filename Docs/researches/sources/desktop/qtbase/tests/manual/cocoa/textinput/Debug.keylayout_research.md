# Research: sources/desktop/qtbase/tests/manual/cocoa/textinput/Debug.keylayout

Source group: `group-017069-aa7c799eef1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/qtbase/tests/manual/cocoa/textinput/Debug.keylayout](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/cocoa/textinput/Debug.keylayout)

- **Purpose**: Custom macOS keyboard layout used for Qt Cocoa manual text-input testing, specifically to trigger edge cases in modifier handling, dead-key state transitions, terminators, and control-character delivery.
- **Important symbols/configuration**:
  - Root `<keyboard>`: `name="Debug"`, `group="126"`, `id="-22336"`, `maxout="10"`.
  - `<layouts>` maps keyboard type ranges to `ANSI` vs `JIS` map sets.
  - `<modifierMap id="Modifiers" defaultIndex="6">` defines 12 modifier combinations (plain, Option, Shift, Command, Control, Caps, and combos).
  - `<keyMapSet id="ANSI">` has key maps `index 0..11` corresponding to modifier states; many keys are intentionally empty, while selected keys emit deterministic test strings (`a/aa/...`, `b/bb/...`, etc.) or actions.
  - Dead-key test actions: `Dead key without terminator`, `...with terminator`, `...with long terminator`, `...with modifier`.
  - `<actions>` encodes stateful outputs (e.g., `a` becoming `ä/â/ã/A` depending on dead-key state).
  - `<terminators>` defines explicit terminator outputs (`terminator`, `y`, `^`, or empty).
  - `<keyMapSet id="JIS">` mostly inherits ANSI maps and overrides key code `512`.
- **Dependencies**:
  - macOS keyboard layout format + `KeyboardLayout.dtd`.
  - Consumed by macOS input source system; authored with Ukelele (per comments).
  - Indirect dependency on Qt manual Cocoa text input test flow.
- **Integration role**: Acts as a deterministic input generator for manual QA/debugging of Qt’s Cocoa text input pipeline, helping verify event/state behavior under unusual keyboard conditions.
- **Risks/limitations**:
  - Manual test asset, not production layout; easy to misconfigure in host OS.
  - Highly platform-specific (macOS input source behavior).
  - Heavy use of control codes/non-printable outputs can make failures hard to interpret.
  - Coverage is broad but synthetic; may not reflect real-world locale layouts.
- **Study notes**:
  - Focus on mapping between `modifierMap` indices and each `keyMap index`.
  - Trace dead-key lifecycle: key press -> state change -> action resolution -> terminator output.
  - Compare ANSI vs JIS inheritance to understand minimal JIS deltas.

## FILE: [sources/desktop/qtbase/tests/manual/cocoa/textinput/README](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/cocoa/textinput/README)

- **Purpose**: Operator instructions for enabling the debug keyboard layout on macOS and brief rationale for its edge-case coverage.
- **Important symbols/configuration**:
  - Install path: `~/Library/Keyboard Layouts/`.
  - Must be added as an input source in macOS keyboard settings.
  - Notes provenance (Ukelele) and intent (modifier/dead-key corner cases).
- **Dependencies**:
  - macOS user keyboard-layout directory and input-source UI.
  - External tools referenced: Ukelele and keycode viewer site.
- **Integration role**: Bridges repository test asset to real test execution by documenting setup steps testers need before running manual Cocoa text-input checks.
- **Risks/limitations**:
  - Manual setup step can be skipped or done incorrectly.
  - README is brief; no explicit validation checklist after installation.
- **Study notes**:
  - Use this file first to prepare environment, then inspect `Debug.keylayout` for expected outputs/state behavior during manual tests.

