# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/image-spec/LICENSE

Source group: `group-033860-1d6de6b31c9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/image-spec/LICENSE`

**Purpose**
- Defines the legal terms for using, modifying, and redistributing vendored `opencontainers/image-spec` material under Apache License 2.0.
- Serves as compliance metadata, not executable source.

**Important symbols / configuration**
- Core defined legal terms: `License`, `Licensor`, `Legal Entity`, `You`, `Source`, `Object`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Key operative clauses:
- Copyright grant (Section 2).
- Patent grant + patent-termination trigger on litigation (Section 3).
- Redistribution conditions including preserving license/notice and marking modifications (Section 4).
- Warranty disclaimer and liability limitation (Sections 7–8).
- File-specific copyright notice: “Copyright 2016 The Linux Foundation.”

**Dependencies**
- No runtime/code dependencies.
- Legal dependency on including Apache-2.0 text and any upstream `NOTICE` obligations when redistributing derivatives.

**Integration role in repository**
- Part of vendored third-party package provenance (`moby/vendor/...`).
- Supports downstream distribution/compliance workflows by documenting permitted use and required attribution behaviors.

**Risks**
- Compliance risk if redistribution omits required license text, attribution notices, or modification markers.
- Patent-license termination risk if patent litigation is initiated as described in Section 3.
- Misinterpretation risk if contributors assume this grants trademark rights (it explicitly does not, Section 6).

**Study notes**
- Treat this as a policy anchor for all files under the vendored `opencontainers/image-spec` subtree.
- When auditing release artifacts, verify Apache-2.0 license inclusion plus any required NOTICE propagation.

