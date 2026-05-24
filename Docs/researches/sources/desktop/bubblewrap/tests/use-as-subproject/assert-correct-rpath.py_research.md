# Research: sources/desktop/bubblewrap/tests/use-as-subproject/assert-correct-rpath.py

Source group: `group-009645-331ff0b67554`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/bubblewrap/tests/use-as-subproject/.gitignore`

- **Purpose**: Keeps test workspace artifacts out of version control.
- **Important entries**:
  - `/_build/`: Meson/Ninja build output directory.
  - `/subprojects/`: Local fetched/expanded subproject sources and wraps.
- **Dependencies**: Implicitly tied to Meson’s common directory layout for subprojects/build trees.
- **Integration role**: Supports reproducible test runs without polluting git status.
- **Risks**: If Meson output paths change, ignored paths might become incomplete.
- **Study notes**: Confirms this scenario is intended to run in-tree with ephemeral generated content.

## FILE: `sources/desktop/bubblewrap/tests/use-as-subproject/README`

- **Purpose**: States the test intent: verify bubblewrap builds correctly as a Meson subproject.
- **Important context**: Explicitly links this to Flatpak’s likely consumption pattern.
- **Dependencies**: Conceptual dependency on Meson subproject behavior and bubblewrap’s Meson packaging.
- **Integration role**: Human-facing rationale for why this test exists in bubblewrap’s suite.
- **Risks**: Scope is narrowly “can build”; it does not claim runtime/functional validation.
- **Study notes**: Treat this as a smoke/integration fixture for build-system compatibility.

## FILE: `sources/desktop/bubblewrap/tests/use-as-subproject/assert-correct-rpath.py`

- **Purpose**: Post-build assertion script that validates embedded runtime library search path metadata.
- **Important symbols/configuration**:
  - Runs `objdump -T -x <binary>` via `subprocess.run`.
  - Scans output lines for `RPATH` or `RUNPATH`.
  - Requires exactly two tokens and exact value `${ORIGIN}/../lib`.
  - `seen_rpath` must become `True` (asserts presence of one of those tags).
- **Dependencies**:
  - Python 3.
  - External tool: `objdump` available in PATH.
  - ELF-style metadata output format expected from `objdump`.
- **Integration role**: Verifies `install_rpath` option from Meson subproject setup is actually reflected in built artifacts.
- **Risks**:
  - Brittle to platform/toolchain differences (`objdump` output shape, non-ELF targets).
  - Hard assertion on token count may fail on formatting changes.
  - Fails if neither `RPATH` nor `RUNPATH` is emitted even if loader behavior is otherwise acceptable.
- **Study notes**: This is strict by design; it enforces packaging/runtime-path expectations rather than merely checking build success.

## FILE: `sources/desktop/bubblewrap/tests/use-as-subproject/config.h`

- **Purpose**: Sentinel header that intentionally hard-fails compilation if included.
- **Important symbols/configuration**: Single `#error` directive.
- **Dependencies**: C preprocessor behavior.
- **Integration role**: Guards against accidental inclusion of the superproject’s `config.h` while compiling bubblewrap subproject code.
- **Risks**: If include paths are misconfigured, build fails immediately (intended signal).
- **Study notes**: Negative test mechanism for include-isolation correctness.

## FILE: `sources/desktop/bubblewrap/tests/use-as-subproject/dummy-config.h.in`

- **Purpose**: Template used to generate a superproject `config.h` that also hard-fails if consumed.
- **Important symbols/configuration**: `#error` message in `.in` template form.
- **Dependencies**: Meson `configure_file()` processing.
- **Integration role**: Ensures even generated config headers in the parent project cannot be silently used by bubblewrap.
- **Risks**: Same intentional fail-fast behavior as above; useful but strict.
- **Study notes**: Complements static `config.h` to cover generated-header path specifically.

## FILE: `sources/desktop/bubblewrap/tests/use-as-subproject/meson.build`

- **Purpose**: Defines a minimal Meson project that consumes bubblewrap as a subproject and constrains key options.
- **Important symbols/configuration**:
  - `project('use-bubblewrap-as-subproject', 'c', version: '0', meson_version: '>=0.49.0')`.
  - `configure_file(...)` generates `config.h` from `dummy-config.h.in`.
  - `subproject('bubblewrap', default_options: [...])` sets:
    - `install_rpath=${ORIGIN}/../lib`
    - `program_prefix=not-flatpak-`
- **Dependencies**:
  - Meson (>=0.49.0).
  - Availability of `bubblewrap` as a Meson subproject (wrap/subprojects mechanism).
- **Integration role**:
  - Core integration fixture for “bubblewrap as dependency”.
  - Drives both naming (`program_prefix`) and runtime path (`install_rpath`) expectations later asserted by tests.
- **Risks**:
  - Sensitive to upstream Meson option names/semantics in bubblewrap.
  - Subproject resolution/fetch behavior can vary across environments.
- **Study notes**: Key artifact for understanding how downstream projects (e.g., Flatpak-like consumers) parameterize bubblewrap during embedded builds.

