# Research: sources/virtualization-containers/moby/vendor/github.com/in-toto/attestation/LICENSE

Source group: `group-033499-c9ccc952b8d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/in-toto/attestation/LICENSE`

- **Purpose**
  - Declares that the vendored `in-toto/attestation` code is licensed under **Apache License 2.0** (copyright 2021 in-toto Developers).
  - Provides the standard legal terms for use, modification, and redistribution.

- **Important symbols / configuration**
  - No code symbols or runtime configuration.
  - Key legal reference: `http://www.apache.org/licenses/LICENSE-2.0`.
  - Includes standard Apache-2.0 “AS IS” warranty disclaimer and liability limitation language.

- **Dependencies**
  - No technical dependencies.
  - Legal dependency on compliance with Apache-2.0 obligations (e.g., preserving notices/license text in redistribution contexts).

- **Integration role**
  - Acts as a compliance artifact for vendored third-party source inside Moby’s dependency tree.
  - Supports downstream license auditing and distribution packaging.

- **Risks**
  - Main risk is **compliance drift**: removing or failing to carry this notice in redistributed bundles.
  - Potential governance risk if license metadata in higher-level manifests/SBOM does not match this file.

- **Study notes**
  - Treat as canonical license evidence for this vendored subtree.
  - Cross-check with repository-level NOTICE/SBOM tooling to ensure Apache-2.0 attribution is preserved.

