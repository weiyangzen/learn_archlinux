# Research: README.md

## Purpose
Top-level repository charter describing goals, directory layout, submodule strategy, and operational constraints for studying Arch Linux internals.

## Important Symbols / Config
- Project intent: private source-study workspace, not full vendoring of upstream histories.
- Canonical structure callouts: `Docs/`, `sources/kernel-firmware/`, `sources/graphics/`, `sources/desktop/`, `sources/base-system/`, `sources/multimedia/`, `sources/gaming/`, `sources/virtualization-containers/`, `sources/arch-packaging/`.
- Clone policy command:
- `git submodule update --init --depth 1 --jobs 4`
- Explicit macOS case-sensitivity warning for Linux-related trees (`sources/kernel-firmware/linux`, `sources/kernel-firmware/linux-firmware`).
- Points to binary/proprietary policy document: `Docs/binary-proprietary-policy.md`.

## Dependencies
- Depends on `.gitmodules` for concrete submodule definitions.
- Policy alignment dependency with `.gitignore` and binary/proprietary handling docs.

## Integration Role
- Serves as onboarding and governance document for contributors/research workers.
- Defines the repo as a coordination layer around many submodule repos instead of a monolithic codebase.

## Risks
- README mentions kernel-firmware subtree explicitly; if submodule map diverges over time, docs can become stale.
- Shallow clone default improves speed but can block historical debugging unless users know to unshallow selectively.
- macOS case-sensitivity caveat is critical operational knowledge; easy to miss if users skip README.

## Study Notes
- Documentation strongly emphasizes separation of source research from artifact storage.
- The layout mirrors system-stack decomposition, useful for assigning scoped research tasks.
- Recommended workflow is performance-aware (shallow + parallel jobs), indicating large-repo pragmatism.
