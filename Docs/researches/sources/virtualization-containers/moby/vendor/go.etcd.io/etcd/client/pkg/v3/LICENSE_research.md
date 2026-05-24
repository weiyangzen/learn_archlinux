# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/LICENSE

Source group: `group-034097-1e998dd56f10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/client/pkg/v3/LICENSE`

### Purpose
Defines the legal terms for this vendored etcd client package under Apache License 2.0, governing use, modification, redistribution, contribution handling, patent grants, and liability disclaimers.

### Important symbols / configuration
- Core defined terms: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Operationally important clauses:
  - Copyright grant (Section 2)
  - Patent grant + patent-termination trigger on litigation (Section 3)
  - Redistribution obligations (Section 4), including NOTICE propagation when applicable
  - Trademark limitation (Section 6)
  - Warranty/liability disclaimers (Sections 7–8)

### Dependencies
- No code/runtime dependencies.
- Compliance dependency on distribution process: downstream packaging must preserve required license/notice text and change notices for modified files.

### Integration role
- Acts as the licensing anchor for the vendored subtree `vendor/go.etcd.io/etcd/client/pkg/v3`.
- Supports legal traceability in the broader Moby/vendor supply chain and informs how this component can be shipped in source/binary form.

### Risks
- Non-compliance risk if redistribution conditions are missed (e.g., missing license copy, missing modification notices, missing NOTICE attribution where required).
- Patent risk boundary: initiating patent claims against covered work can terminate granted patent rights under Section 3.
- Misunderstanding trademark rights: license does not grant broad trademark usage.

### Study notes
- For repo-wide OSS review, pair this file with any sibling `NOTICE` files and top-level third-party attribution manifests.
- In practical audits, Section 4 checklist is the most actionable compliance control.
- Treat this as standard Apache-2.0 text; no project-specific amendments appear in this file.

