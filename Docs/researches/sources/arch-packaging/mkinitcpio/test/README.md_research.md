# Research: sources/arch-packaging/mkinitcpio/test/README.md

## Purpose
This file documents a manual workflow for running a single Bats test case in the mkinitcpio test suite using Meson-created build/devenv context. It exists to cover a limitation in Meson's built-in test runner filtering behavior.

## Important Symbols / Config
- `meson setup build`: prepares build directory.
- `meson devenv -C build`: enters Meson-provided environment.
- `bats --verbose-run ../test/cases/mkinitcpio.bats --filter "some test"`: runs one targeted Bats test by filter.
- Core note: Meson test invocation is not used for filtering because filtering instrumentation is not available in that path.

## Dependencies
- Meson CLI (`meson`).
- Bats CLI (`bats`).
- Existing test case files under `test/cases/*.bats`.

## Integration Role
Acts as human-facing operational guidance for developers debugging or iterating on one specific test without launching the full suite. Complements, rather than replaces, the formal test registration in `test/meson.build`.

## Risks
- Relative path usage (`../test/cases/...`) assumes invocation from a specific directory context after `meson devenv`; misuse can lead to file-not-found confusion.
- Example filter string (`"some test"`) is placeholder-level and can be misread as literal.
- If Meson behavior changes, this workaround note may become stale.

## Study Notes
- The file is short and intentionally procedural.
- It explains developer workflow rationale in one sentence: Meson cannot provide required filtered test instrumentation in this setup.
