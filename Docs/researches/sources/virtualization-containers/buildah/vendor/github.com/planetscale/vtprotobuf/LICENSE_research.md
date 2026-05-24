# Research: sources/virtualization-containers/buildah/vendor/github.com/planetscale/vtprotobuf/LICENSE

Source group: `group-027817-254914674729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/planetscale/vtprotobuf/LICENSE`

### Purpose
Defines the redistribution and liability terms for vendored `vtprotobuf` code in this repository’s Buildah dependency tree.

### Important symbols / configuration
No code symbols or runtime configuration are present.  
Key legal conditions are:
- Source redistributions must retain copyright + conditions + disclaimer.
- Binary redistributions must reproduce the same notices in docs/materials.
- Names of Google/contributors cannot be used for endorsement without permission.

### Dependencies
No technical dependencies.  
Legal provenance references multiple upstream rights holders:
- PlanetScale Inc. (2021)
- GoGo Authors (2013)
- Go Authors (2018)

### Integration role
Acts as required third-party license metadata inside `vendor/`, supporting compliant distribution of container/virtualization tooling that includes this package.

### Risks
- Compliance risk if license text is removed or not propagated in binary distributions.
- Marketing/legal risk if restricted names are used for endorsement claims.
- Standard “AS IS” disclaimer means no warranty or liability coverage from upstream authors.

### Study notes
- This is BSD-3-Clause-style licensing language.
- For audits/SBOM work, map this file to the vendored module `github.com/planetscale/vtprotobuf`.
- Verify release packaging includes third-party notices for vendored dependencies.

