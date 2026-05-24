# Research: sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/LICENSE

Source group: `group-027852-f73635e27fe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/LICENSE`

### Purpose
Defines the redistribution and liability terms for vendored `github.com/vbatts/tar-split` code used in this repository.

### Important Symbols / Configuration
- No code symbols; this is a legal text file.
- License terms match the **3-clause BSD-style license**:
  1. Preserve copyright + license text in source redistributions.
  2. Preserve notice/disclaimer in binary redistributions (docs/materials).
  3. No endorsement using copyright holder/contributor names without permission.
- Includes standard “AS IS” warranty disclaimer and limitation of liability.

### Dependencies
- No runtime/build dependency impact directly.
- Compliance dependency: downstream packaging/distribution processes must carry required notices.

### Integration Role
- Part of vendored third-party dependency metadata under Buildah’s vendor tree.
- Supports legal provenance and reuse of `tar-split` within container/virtualization tooling.

### Risks
- Compliance risk if notices are removed from source or binary distributions.
- Branding/legal risk if contributor names are used in promotion without written permission.
- Operationally low technical risk (non-executable file), but high relevance for redistribution policy.

### Study Notes
- Treat as a license-governance artifact, not implementation logic.
- For audits: map this file to the specific vendored package and ensure distribution artifacts retain required text.

