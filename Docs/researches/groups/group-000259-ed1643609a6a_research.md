## Group
`group-000259-ed1643609a6a`

## Scope Summary
This group covers two small Arch devtools test fixtures under the npm registry setup path:
- A metadata-only `PKGBUILD` for `node-gyp` with npm tarball source wiring and pinned checksum.
- A matching `nvchecker.assert.toml` mapping `node-gyp` to nvchecker’s npm source.

Together they form a coherent test pair for version-source behavior validation rather than full package build behavior.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/registry.npmjs.org/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/registry.npmjs.org/nvchecker.assert.toml_research.md`

## Notes
- All manifest files were readable text; no binary/provenance-only reports were needed.
- Output paths preserve the source tree shape as required.
