# Group Research: `group-000256-90f542ae2aad`

## Scope Summary
This group covers one devtools version-test fixture directory: `pkgbase-with-dot`. Together, the files model version resolution for a package name containing a dot (`git.smash`) across Arch PKGBUILD metadata and nvchecker assertion configuration.

## Cross-File Integration
- `PKGBUILD` establishes package identity/version and realistic packaging metadata.
- `nvchecker.assert.toml` provides version-source lookup rules with a quoted dotted key and `v` tag prefix stripping.
- Combined, they exercise parser correctness for dotted identifiers in both shell packaging variables and TOML table keys.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/pkgbase-with-dot/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/pkgbase-with-dot/nvchecker.assert.toml_research.md`

## Group Risks / Notes
- Fixtures depend on upstream URL/tag/key conventions that may drift.
- Test intent is metadata/version parsing, not full package build behavior.
