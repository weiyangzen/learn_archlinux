# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/LICENSE

Source group: `group-037124-6439de70e74d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/LICENSE`

**Purpose**
- Declares that vendored `opencontainers/selinux` code is distributed under **Apache License 2.0**.
- Establishes legal terms for use, modification, redistribution, contribution, patent rights, warranty disclaimer, and liability limits.

**Important symbols / configuration**
- Not code symbols; key legal constructs are defined terms: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Compliance conditions are concentrated in Section 4 (`Redistribution`): include license text, mark modified files, retain notices, propagate `NOTICE` attributions when present.
- Patent behavior is critical in Section 3: patent grant exists, but terminates for a party that initiates qualifying patent litigation.

**Dependencies**
- Depends on downstream distributors honoring Apache-2.0 obligations in packaging/release processes.
- Mentions optional `NOTICE` handling; if a NOTICE file exists in the upstream work, redistribution must preserve required attribution content.

**Integration role in repository**
- Functions as third-party license evidence for the vendored SELinux library under `runc/vendor/...`.
- Supports repository-level legal compliance (license audits, redistribution, binary packaging).

**Risks**
- Redistribution risk if license/notice propagation steps are skipped (especially in binary-only releases).
- Modification tracking risk if changed vendored files are not clearly marked.
- Patent-termination exposure if an organization asserts patent claims covered by Section 3 conditions.

**Study notes**
- For engineering work, Section 4 (redistribution obligations) and Section 3 (patent clause) are the operationally important parts.
- This file provides legal terms only; no runtime behavior or build-time configuration.

