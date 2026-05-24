# Research: sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/data/usage.out

Source group: `group-004789-2785b62f49a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/data/usage.out`

- **Purpose**
  - Golden output fixture for a `chsh` test case validating behavior on an invalid CLI option (`-Z`).
  - Confirms two expected parts of stderr/stdout text: the specific error line and the usage/help block.

- **Important symbols / configuration**
  - Error string: `chsh: invalid option -- 'Z'`
  - Usage signature: `Usage: chsh [options] [LOGIN]`
  - Documented options in this fixture:
    - `-h, --help`
    - `-R, --root CHROOT_DIR`
    - `-s, --shell SHELL`
  - Formatting (blank lines, spacing, alignment) is part of what tests often match.

- **Dependencies**
  - Consumed by the surrounding test harness under `tests/chsh/03_chsh_usage_invalid_option/`.
  - Indirectly depends on the exact `chsh` help/usage text emitted by the built `shadow` package binary (and possibly gettext/locale behavior if locale is not fixed).

- **Integration role**
  - Acts as an expected-output oracle for regression testing CLI UX and argument parsing.
  - Helps ensure invalid-option handling remains user-visible and stable across changes.

- **Risks / fragility**
  - **High brittleness** to cosmetic text changes (wording, spacing, option order, trailing blank lines).
  - Potential locale-related mismatch if tests run outside a fixed `C`/English locale.
  - If option set evolves, this fixture must be updated with intentional review.

- **Study notes**
  - Treat this file as contract text for one negative-path CLI scenario.
  - When investigating failures, compare:
    1. option parser behavior (does it still reject unknown flags),
    2. usage generator output ordering/format,
    3. environment locale and line-ending normalization.

