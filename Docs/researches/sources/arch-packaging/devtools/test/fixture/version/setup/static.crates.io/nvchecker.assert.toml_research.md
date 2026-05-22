# Research: sources/arch-packaging/devtools/test/fixture/version/setup/static.crates.io/nvchecker.assert.toml

## Purpose
This fixture assertion file defines nvchecker source mapping for `shotgun`, used to validate that version lookup from crates.io matches expectations in the devtools version-test fixture.

## Important Symbols / Config
- `[shotgun]`: table key aligning assertion entry with fixture package identity.
- `source = "cratesio"`: explicitly selects nvchecker crates.io backend.
- `cratesio = "shotgun"`: sets upstream crate identifier to resolve versions.

## Dependencies
- Depends on nvchecker config schema (`source` selector + backend-specific key).
- Functionally coupled to sibling `PKGBUILD` where `pkgname/pkgver` and crates.io source URL reference the same crate name.

## Integration Role
Serves as the expected lookup instruction for test harnesses under `devtools/test/fixture/version/setup/static.crates.io/`, enabling deterministic comparison between parsed package version context and nvchecker upstream resolution path.

## Risks
- If crate rename/yank behavior changes upstream, assertions may drift from fixture assumptions.
- Very small config surface means any typo (`cratesio`, table name) can fully invalidate test behavior.

## Study Notes
- This file is intentionally minimal; completeness is achieved only when interpreted together with the paired PKGBUILD fixture.
- For troubleshooting, verify table key consistency and backend key names before deeper test debugging.
