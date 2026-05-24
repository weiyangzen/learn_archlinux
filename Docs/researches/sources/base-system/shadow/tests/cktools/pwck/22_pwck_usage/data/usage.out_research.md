# Research: sources/base-system/shadow/tests/cktools/pwck/22_pwck_usage/data/usage.out

Source group: `group-004997-051c9df2c293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/22_pwck_usage/data/usage.out`

- **Purpose**
  - Captures the expected `pwck` CLI usage/help text for a Shadow test case (`22_pwck_usage`), likely used as a golden output fixture for validating `--help`/usage behavior.

- **Important Symbols / Configuration**
  - Command form: `pwck [options] [passwd [shadow]]`
  - Documented options:
    - `-h, --help`: print help and exit
    - `-q, --quiet`: errors only
    - `-r, --read-only`: report issues without modifying files
    - `-R, --root CHROOT_DIR`: run under specified chroot
    - `-s, --sort`: sort entries by UID
  - Positional args imply optional override of passwd/shadow file paths.

- **Dependencies**
  - Tied to the `pwck` binary’s exact help formatting and option set.
  - Test harness likely performs text comparison against this fixture (line breaks/spacing included).

- **Integration Role**
  - Acts as a regression guard in the Shadow test suite: detects user-facing CLI changes (options, wording, formatting) that may be intentional or accidental.

- **Risks**
  - **Brittleness to formatting drift**: minor whitespace/wrapping changes can fail tests.
  - **Locale sensitivity**: if help output is localized, fixture may only be valid under a fixed locale (commonly `C`).
  - **Version coupling**: adding/removing options in `pwck` requires synchronized fixture updates.

- **Study Notes**
  - Verify whether matching is strict byte-for-byte or normalized.
  - Check surrounding test script for enforced locale and terminal width assumptions.
  - If updating `pwck` flags/help text, update this fixture and related usage tests together.

