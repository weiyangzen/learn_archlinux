# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/LICENSE

Source group: `group-035422-4540d2de5c06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/LICENSE`

**Purpose**
- Defines the legal terms for using, modifying, and redistributing vendored `runc` code under Apache License 2.0.

**Important symbols / configuration**
- No code symbols; key legal constructs: `License`, `Licensor`, `Contributor`, `Contribution`, `Derivative Works`.
- Core operative sections:
  - Copyright grant (Section 2)
  - Patent grant + patent-termination trigger on litigation (Section 3)
  - Redistribution conditions (Section 4: include license, mark modified files, retain notices, propagate `NOTICE` content where applicable)
  - Warranty disclaimer / liability limitation (Sections 7–8)
- Includes copyright/licensing footer attributed to Docker, Inc. (2014).

**Dependencies**
- Legal dependency on Apache 2.0 compliance workflow in downstream packaging/distribution.
- Ties directly to presence and handling of the companion `NOTICE` file.

**Integration role**
- Acts as the governing license artifact for this vendored component inside Podman’s source tree.
- Drives what maintainers must preserve during vendoring updates and binary/source redistribution.

**Risks**
- Compliance risk if redistributed builds omit license text or required notices.
- Legal exposure if modified files are not clearly marked.
- Patent-license loss risk if a distributing party initiates qualifying patent litigation.

**Study notes**
- Treat this file as policy, not implementation.
- For audits, cross-check with packaging scripts and release artifacts to confirm Apache-2.0 + `NOTICE` propagation.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/NOTICE`

**Purpose**
- Provides required attribution and legal notice text accompanying Apache-licensed `runc` distribution.

**Important symbols / configuration**
- No executable symbols/config.
- Contains:
  - Project attribution (`runc`, Docker copyright years)
  - Source attribution statement
  - Export-control caution language referencing U.S. restrictions and BIS guidance URLs.

**Dependencies**
- Depends on Apache 2.0 Section 4(d) behavior: when redistributing derivative works, relevant `NOTICE` attributions must be included in accepted locations.

**Integration role**
- Companion compliance document to `LICENSE` for vendored `runc`.
- Should be preserved/propagated in downstream source or documentation where redistribution rules require it.

**Risks**
- Missing or altered notice can create attribution/compliance defects.
- Export-control warning is informational, but ignoring it may create operational/legal risk for cross-border distribution.

**Study notes**
- Verify release pipelines don’t strip third-party `NOTICE` files.
- Keep attribution text intact unless legal review authorizes changes.

