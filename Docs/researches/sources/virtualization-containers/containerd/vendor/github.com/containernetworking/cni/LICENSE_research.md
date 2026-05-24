# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/LICENSE

Source group: `group-028799-f79f6d5cd709`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/LICENSE`

### Purpose
Defines the legal terms for the vendored CNI component under **Apache License 2.0**: usage rights, redistribution obligations, patent grant, contribution rules, trademark limits, and liability disclaimers.

### Important Symbols / Configuration
Key legal constructs in this file:
- Defined terms: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Rights granted:
  - Copyright license (Section 2).
  - Patent license with termination-on-patent-suit condition (Section 3).
- Redistribution conditions (Section 4):
  - Include license text.
  - Mark modified files.
  - Preserve copyright/patent/trademark/attribution notices.
  - Carry forward `NOTICE` attributions when applicable.
- Contribution default (Section 5): submitted contributions are under Apache-2.0 unless explicitly stated otherwise.
- Explicit limits:
  - No trademark rights (Section 6).
  - Warranty disclaimer and liability limitation (Sections 7–8).

### Dependencies
- No code/runtime dependencies.
- Compliance dependency on packaging/release processes that must preserve license and notice artifacts.

### Integration Role
- Acts as third-party licensing metadata for vendored CNI code inside containerd’s vendor tree.
- Supports legal compliance for source and binary redistribution of builds that include this vendored component.

### Risks
- Compliance risk if redistribution omits required notices/license text or fails to mark modifications.
- Legal risk if patent litigation is initiated, triggering Apache-2.0 patent grant termination for the litigating party.
- Trademark misuse risk if product names/logos are used beyond permitted descriptive attribution.

### Study Notes
- This is the standard Apache-2.0 text; no project-specific amendments are visible.
- For full compliance analysis, pair this file with any adjacent `NOTICE` file and the repo’s top-level license-report/build-packaging logic.

