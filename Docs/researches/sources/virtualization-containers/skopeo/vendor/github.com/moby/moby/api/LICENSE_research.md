# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/LICENSE

Source group: `group-037338-c9dd68cd9051`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/LICENSE`

**Purpose**
- Contains the full Apache License 2.0 text governing use, modification, and redistribution of the vendored `github.com/moby/moby/api` source.
- Serves as legal metadata, not executable code.

**Important Symbols / Configuration**
- No code symbols, APIs, or runtime configuration.
- Key legal clauses to track:
  - Definitions (`Work`, `Derivative Works`, `Contribution`, `Contributor`)
  - Copyright grant (Section 2)
  - Patent grant + termination on patent litigation (Section 3)
  - Redistribution obligations (Section 4: include license, mark modifications, preserve notices, handle `NOTICE`)
  - Warranty disclaimer / liability limitation (Sections 7–8)

**Dependencies**
- No software dependencies.
- Compliance dependency on downstream packaging/distribution processes (must carry license/notice requirements forward).

**Integration Role**
- Part of vendored third-party dependency tree under Skopeo.
- Ensures repository/distribution can legally include and redistribute Moby API code.

**Risks**
- Compliance risk if redistributed binaries/sources omit required license text or attribution notices.
- Legal risk if modified files are not clearly marked as changed.
- Patent-license termination risk if patent litigation conditions in Section 3 are triggered.

**Study Notes**
- Treat this file as authoritative for Apache-2.0 obligations in this vendored subtree.
- When auditing release artifacts, verify:
  - Apache-2.0 text is included.
  - Any required `NOTICE` propagation is satisfied.
  - Local modifications to vendored code are documented in-file or via patch metadata.

