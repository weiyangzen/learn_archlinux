# Research: sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/LICENSE

Source group: `group-037308-17e750a5f055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/LICENSE`

**Purpose**
- Declares the upstream license for vendored `github.com/google/go-containerregistry` code: Apache License 2.0 (January 2004).
- Establishes legal terms for use, modification, redistribution, contributions, patent rights, warranty disclaimer, and liability limits.

**Important Symbols / Configuration**
- No code symbols or runtime configuration; this is a legal text artifact.
- Key operative clauses to track:
  - Section 2: copyright grant.
  - Section 3: patent grant + patent-termination trigger on litigation.
  - Section 4: redistribution conditions (`LICENSE` copy, modification notices, retain notices, `NOTICE` handling if present).
  - Sections 7–8: warranty disclaimer and liability limitation.

**Dependencies**
- No technical/runtime dependencies.
- Compliance dependency on distribution process: packaging/release workflows must preserve required notices.

**Integration Role**
- Part of the vendored dependency tree under `skopeo/vendor/...`; documents the legal basis for including and redistributing `go-containerregistry`.
- Supports repository-wide third-party license attribution/audit.

**Risks**
- Compliance risk if redistributions omit required license/notice text or fail to mark modified files.
- Legal risk if internal teams assume warranties/indemnities contrary to Apache-2.0 default disclaimers.
- Patent risk edge case: initiating qualifying patent litigation can terminate granted patent rights for this work.

**Study Notes**
- Treat as immutable legal source; do not edit except when syncing vendor updates.
- For audits, pair with any adjacent `NOTICE` files in the same vendored package.
- In SBOM/license reports, record SPDX as `Apache-2.0` and map obligations to release checklist.

