# Research: sources/virtualization-containers/podman/vendor/github.com/moby/docker-image-spec/LICENSE

Source group: `group-035329-17f517c9c2e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/docker-image-spec/LICENSE`

**Purpose**
- Provides the legal terms for this vendored dependency under **Apache License 2.0**.
- Defines allowed use (copy, modify, distribute), obligations on redistribution, and liability/warranty limits.

**Important Symbols / Configuration**
- Not code symbols; key legal constructs are defined terms:
  - `Work`, `Derivative Works`, `Contribution`, `Contributor`, `Licensor`, `You`.
- Key operational clauses:
  - Copyright grant (Section 2).
  - Patent grant + patent-termination trigger on litigation (Section 3).
  - Redistribution conditions (Section 4), including preserving notices and shipping license text.
  - Trademark non-grant (Section 6).
  - Warranty disclaimer and liability limitation (Sections 7–8).

**Dependencies**
- Legal dependency on compliance artifacts:
  - Include Apache-2.0 license text when redistributing.
  - Preserve copyright/patent/trademark/attribution notices.
  - Include `NOTICE` content if upstream distribution has one.

**Integration Role in Repository**
- Serves as license provenance for vendored `github.com/moby/docker-image-spec` content under `podman/vendor/...`.
- Supports downstream packaging/compliance audits by documenting third-party licensing terms.

**Risks**
- Compliance risk if redistributed binaries/source omit:
  - License text,
  - Required notices,
  - Modification notices for changed files.
- Patent risk exposure if organization initiates patent litigation covered by Section 3 (patent license termination).
- Potential policy mismatch if internal distribution process does not track NOTICE obligations.

**Study Notes**
- Treat this file as governance metadata, not runtime behavior.
- For SBOM/legal review, pair this with any adjacent `NOTICE` and the vendored package content to verify attribution completeness.
- If modifying vendored files, ensure prominent “changed file” notices are maintained per Section 4(b).

