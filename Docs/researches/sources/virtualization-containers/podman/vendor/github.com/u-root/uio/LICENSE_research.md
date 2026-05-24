# Research: sources/virtualization-containers/podman/vendor/github.com/u-root/uio/LICENSE

Source group: `group-035507-2040a72d7b49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/u-root/uio/LICENSE`

**Purpose**
- Declares the upstream license terms for vendored `github.com/u-root/uio` code in this repository.
- Establishes legal conditions for redistribution/modification and warranty/liability limits.

**Important symbols / configuration**
- License type: **BSD 3-Clause**.
- Copyright notice: `Copyright (c) 2012-2021, u-root Authors`.
- Key operative clauses:
  - Must retain copyright + license text in source redistributions.
  - Must reproduce copyright + license text in binary redistributions/docs.
  - No endorsement using copyright holder/contributor names without permission.
- Disclaimer: software provided “AS IS” with broad warranty and liability disclaimers.

**Dependencies**
- No runtime/code dependencies; this is legal metadata.
- Compliance dependency: downstream packaging/release processes must carry license text appropriately.

**Integration role**
- Part of vendored third-party subtree for Podman-related sources.
- Supports repository-wide OSS compliance, attribution, and redistribution legality.

**Risks**
- If omitted from source/binary distributions, can create license non-compliance risk.
- If contributor names are used in marketing without permission, violates clause 3.
- Mixed-license stacks require ensuring BSD-3 terms are preserved alongside other notices.

**Study notes**
- Treat this as a permissive license with minimal obligations, but attribution propagation is mandatory.
- For audits/SBOM work, map this file to the vendored `u-root/uio` component and confirm inclusion in binary distribution notices.

