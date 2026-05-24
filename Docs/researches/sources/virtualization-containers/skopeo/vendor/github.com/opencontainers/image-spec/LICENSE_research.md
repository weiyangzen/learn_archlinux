# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/LICENSE

Source group: `group-037368-2b7e683ebddd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/LICENSE`

**Purpose**
- Declares the licensing terms for vendored `opencontainers/image-spec` code: Apache License 2.0.
- Establishes rights to use, modify, and redistribute, plus patent grant and liability disclaimers.

**Important symbols / configuration**
- No code symbols or runtime configuration.
- Key legal constructs defined in text: `License`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Operationally important clauses:
  - Section 2: copyright license grant.
  - Section 3: patent license grant + patent-litigation termination trigger.
  - Section 4: redistribution obligations (`LICENSE` inclusion, modification notices, NOTICE handling).
  - Sections 7–8: warranty disclaimer and limitation of liability.

**Dependencies**
- Legal dependency on Apache-2.0 compliance process in the parent project.
- May require accompanying `NOTICE` handling if upstream distribution includes one (per Section 4d).

**Integration role in repository**
- Provides licensing provenance for this vendored subtree under `skopeo/vendor/...`.
- Supports distro/compliance workflows (SBOM/license scans, packaging, redistribution documentation).

**Risks**
- Compliance risk if redistributed binaries/sources omit required license/attribution text.
- Patent-risk governance: patent license can terminate for a party that initiates qualifying patent litigation.
- Process risk if vendor updates occur without preserving associated license/notice files.

**Study notes**
- Treat this file as compliance-critical metadata, not executable source.
- When auditing vendored deps, pair this with any `NOTICE` and module metadata to confirm attribution completeness.
- For repo-wide research, classify as “third-party license artifact (Apache-2.0, Linux Foundation copyright 2016).”

