# Research: sources/arch-packaging/devtools/test/fixture/version/setup/opt-url/nvchecker.assert.toml

## Purpose
This is a **test assertion fixture** for nvchecker configuration/output in the `devtools` version setup path `opt-url`. It encodes expected nvchecker metadata rather than executable package logic.

## Important symbols and config
- Section key: `[git-smash]`.
- `source = "cratesio"`: asserts that the selected nvchecker source backend is crates.io.
- `cratesio = "shotgun"`: asserts the crate identifier to query.

## Dependencies
- Depends on nvchecker TOML schema conventions (`source`, backend-specific key).
- Coupled semantically to the adjacent fixture PKGBUILD and the test harness that compares generated vs expected TOML.

## Integration role
Serves as the expected-output side of a fixture pair: test code likely generates/normalizes nvchecker config from package metadata and checks it against this file. The file’s tiny size and direct key-value structure support strict deterministic comparison.

## Risks and edge cases
- `git-smash` section paired with `cratesio = "shotgun"` is a deliberate-looking name mismatch; if accidental, it would mask fixture correctness and cause confusing failures.
- Because this file is minimal, schema extensions (extra required keys in future tooling) could break compatibility.
- Assertion fixtures can become stale if generation rules evolve but fixture updates lag.

## Study notes
- Treat this as a golden-file contract for test behavior, not as authoritative upstream package metadata.
- Compare with related fixtures in sibling `version/setup/*` directories to infer how source selection heuristics are expected to behave.
