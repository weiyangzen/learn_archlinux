# Research: sources/virtualization-containers/skopeo/vendor/github.com/sylabs/sif/v2/LICENSE.md

Source group: `group-037419-a138b9cba70d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sylabs/sif/v2/LICENSE.md`

### Purpose
Defines the redistribution and liability terms for vendored `github.com/sylabs/sif/v2` code used by this repository (BSD 3-Clause style license text).

### Important symbols / configuration
No code symbols or runtime configuration.  
Key legal clauses:
1. Source redistributions must retain copyright + license text.
2. Binary redistributions must reproduce license text in docs/materials.
3. Contributor/copyright names cannot be used for endorsement without permission.

### Dependencies
No technical dependencies; this is legal metadata tied to the vendored SIF library.

### Integration role
Acts as compliance documentation for third-party code under `vendor/`.  
Relevant for packaging, redistribution, and downstream legal review when shipping binaries/source bundles that include this dependency.

### Risks
- Compliance risk if license text is omitted in redistributed binaries/source.
- Branding/legal risk if Sylabs/contributor names are used in marketing without written permission.
- Standard “AS IS” warranty disclaimer means no upstream liability coverage.

### Study notes
- Treat this as BSD-3-Clause equivalent obligations in compliance checklists.
- Ensure build/release artifacts include third-party notices referencing this license.
- No architectural/runtime behavior implications; impact is distribution/legal only.

