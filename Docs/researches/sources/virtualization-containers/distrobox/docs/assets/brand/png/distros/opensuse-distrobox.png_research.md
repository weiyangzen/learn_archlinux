# Research: sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/opensuse-distrobox.png

Source group: `group-029501-de065eb85c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/opensuse-distrobox.png`

- **Purpose**: Brand/logo raster asset for the openSUSE distro variant in Distrobox docs/UI.
- **Important symbols/config**:
  - PNG signature + `IHDR` indicates **285×285**, **8-bit RGBA** (color type 6), non-interlaced.
  - Ancillary chunks present: `iCCP` (embedded ICC profile), `bKGD`, `pHYs`, `tIME`, `IDAT`, `IEND`.
  - File size: **32,898 bytes** (largest among the 5 in this batch).
  - Embedded `tIME`: **2023-03-26 17:17:10 UTC**.
  - SHA-256: `a5c19ffe5aeb0c818f37d89950108ac67330ca336d3acdd58ea15b600c65fdbf`.
- **Dependencies**: Any docs/site path that references this exact filename; PNG/ICC-capable renderer in browsers/doc tooling.
- **Integration role**: One keyed icon in a distro icon set; likely selected by distro slug/name mapping.
- **Risks**:
  - Binary asset diffs are opaque in PR review.
  - Filename/path coupling can break docs images if renamed.
  - Trademark/branding correctness depends on keeping canonical logo versions.
- **Study notes**: If updated, verify dimensions/alpha/profile parity with peer distro icons and re-check references.

## FILE: `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/redhat-distrobox.png`

- **Purpose**: Red Hat distro brand icon asset.
- **Important symbols/config**:
  - PNG, **285×285**, **8-bit RGBA**, non-interlaced.
  - Chunks: `IHDR`, `iCCP`, `bKGD`, `pHYs`, `tIME`, `IDAT`, `IEND`.
  - File size: **15,372 bytes**.
  - Embedded `tIME`: **2023-03-26 17:11:51 UTC**.
  - SHA-256: `3344d47000af266187f054ab91810eb4e321d100b4d552b09660f89c1aedfb8f`.
- **Dependencies**: Static docs/image linking and PNG decode path.
- **Integration role**: Red Hat entry in distro-specific visual catalog.
- **Risks**:
  - Opaque binary changes.
  - Potential drift against branding guidelines if replaced ad hoc.
- **Study notes**: Keep export settings aligned with sibling assets to avoid inconsistent rendering quality.

## FILE: `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/rocky-distrobox.png`

- **Purpose**: Rocky Linux distro brand icon asset.
- **Important symbols/config**:
  - PNG, **285×285**, **8-bit RGBA**, non-interlaced.
  - Same ancillary chunk pattern (`iCCP`/`bKGD`/`pHYs`/`tIME`), indicating shared export pipeline.
  - File size: **14,917 bytes** (smallest in this set).
  - Embedded `tIME`: **2023-03-26 17:19:54 UTC**.
  - SHA-256: `b2b8f9e284343d394737be35a7507a34d33b44f8c6a5d81d923dc6bc4a7262ca`.
- **Dependencies**: File-path reference in docs/assets manifest and browser PNG support.
- **Integration role**: Rocky icon in distro matrix/list/cards.
- **Risks**:
  - Path/name mismatch breaks icon lookup.
  - Hard to semantically review visual changes in text diff.
- **Study notes**: Prefer deterministic export and hash checks in asset update workflows.

## FILE: `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/ubuntu-distrobox.png`

- **Purpose**: Ubuntu distro brand icon asset.
- **Important symbols/config**:
  - PNG, **285×285**, **8-bit RGBA**, non-interlaced.
  - Includes `iCCP` ICC profile and standard metadata chunks (`bKGD`, `pHYs`, `tIME`).
  - File size: **22,390 bytes**.
  - Embedded `tIME`: **2023-03-26 17:08:20 UTC**.
  - SHA-256: `4e6ca17f096f0169e3130ca0d6c519bdae400cb97d6c64b7154fa5cb08d77bc0`.
- **Dependencies**: Docs/site references and raster rendering pipeline.
- **Integration role**: Ubuntu visual identity node in docs branding assets.
- **Risks**:
  - Brand color/profile mismatches if edited with different tooling.
  - Silent regressions in transparency edges are hard to detect without visual QA.
- **Study notes**: Validate in light/dark backgrounds after replacement due to RGBA edge behavior.

## FILE: `sources/virtualization-containers/distrobox/docs/assets/brand/png/distros/void-distrobox.png`

- **Purpose**: Void Linux distro brand icon asset.
- **Important symbols/config**:
  - PNG, **285×285**, **8-bit RGBA**, non-interlaced.
  - Chunk pattern matches peers (`IHDR`, `iCCP`, `bKGD`, `pHYs`, `tIME`, `IDAT`, `IEND`).
  - File size: **21,089 bytes**.
  - Embedded `tIME`: **2023-03-26 17:28:44 UTC**.
  - SHA-256: `434efa78a9036797a7fedf5dddc6877a59d262e06b0263eb5d597f6ecf5e373e`.
- **Dependencies**: Exact path/filename consumers in docs themes/pages/components.
- **Integration role**: Void distro icon in the same brand asset family.
- **Risks**:
  - Binary-only review friction.
  - Trademark/logo compliance risk if unofficial variants are introduced.
- **Study notes**: Treat these 5 files as a cohesive pack; if one is regenerated, consider regenerating all with the same toolchain for consistency.

