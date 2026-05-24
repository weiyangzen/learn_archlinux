# Research: sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/LICENSE

Source group: `group-028894-4699b5aed4b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/intel/goresctrl/LICENSE`

**Purpose**
- Declares that vendored `intel/goresctrl` code is distributed under **Apache License 2.0**.
- Defines legal permissions and obligations for use, modification, redistribution, and contribution.

**Important Symbols / Configuration**
- Key legal definitions: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Core grants:
  - Copyright license (Section 2).
  - Patent license with termination-on-patent-litigation clause (Section 3).
- Redistribution conditions (Section 4):
  - Include license copy.
  - Mark modified files.
  - Preserve copyright/patent/trademark/attribution notices.
  - Carry forward `NOTICE` content when applicable.

**Dependencies**
- No code/runtime dependency.
- Compliance dependency on packaging/release/legal processes (source and binary distributions must carry required notices).

**Integration Role**
- Acts as the governing license artifact for this vendored subtree inside containerd’s vendor directory.
- Supports downstream redistribution of containerd builds by clarifying rights and obligations for this component.

**Risks**
- Compliance risk if redistributors omit license/NOTICE or fail to mark modifications.
- Legal risk around patent clause if patent litigation is initiated (patent grant termination).
- Potential attribution drift in automated vendoring or repackaging pipelines.

**Study Notes**
- Apache-2.0 is generally permissive for commercial/internal use, but conditions are operational, not optional.
- For audits: verify presence of this file, any related `NOTICE`, and downstream artifact notice propagation.
- For modifications: ensure change markers and retained headers are preserved in patched vendored files.

