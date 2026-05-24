# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/LICENSE

Source group: `group-033246-cf9bc9f8f36f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/LICENSE`

### Purpose
Defines the legal terms (Apache License 2.0) governing use, modification, redistribution, and contribution for the vendored `containernetworking/cni` source included under Moby’s `vendor/` tree.

### Important symbols / configuration
- Legal definitions section clarifies scope of terms like `Work`, `Derivative Works`, `Contribution`, and `Contributor`.
- Core grants:
  - Copyright license (broad reuse rights).
  - Patent license (with termination trigger on patent litigation).
- Redistribution conditions:
  - Must include license text.
  - Must mark modified files.
  - Must preserve copyright/patent/trademark notices.
  - Must propagate `NOTICE` attributions when applicable.
- Warranty/liability posture:
  - Provided `AS IS`.
  - Broad disclaimer of warranties and limitation of liability.

### Dependencies
- No runtime/code dependency; this is a compliance artifact.
- Process dependency: downstream packaging/release/legal workflows must honor Apache-2.0 obligations.

### Integration role in repository
- Serves as the licensing basis for this vendored third-party component.
- Supports supply-chain/legal traceability for redistribution of Moby artifacts that include CNI vendor code.

### Risks
- Compliance risk if redistributed binaries/source omit required Apache-2.0 notices or modification markings.
- Patent-risk awareness: initiating patent claims tied to the work can terminate granted patent rights under Section 3.
- Attribution risk if any required `NOTICE` handling is missed in derivative distributions.

### Study notes
- Treat this file as authoritative for license obligations on this vendored subtree.
- Cross-check whether a corresponding `NOTICE` file exists in the same dependency subtree during compliance review.
- For internal edits to vendored code, ensure change-marking and attribution retention are preserved in release outputs.

