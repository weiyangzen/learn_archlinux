# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/LICENSE

Source group: `group-033495-a7a754faa9f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/hashicorp/serf/LICENSE`

**Purpose**
- Defines the legal terms for the vendored `hashicorp/serf` source under **Mozilla Public License 2.0 (MPL-2.0)**.
- Establishes rights to use/modify/distribute and obligations when redistributing source or binaries.

**Important symbols / configuration (license primitives)**
- Core defined terms: `Contributor`, `Contribution`, `Covered Software`, `Modifications`, `Executable Form`, `Larger Work`, `Secondary License`.
- Grant scope (Section 2): copyright + patent license from each contributor, with explicit patent carve-outs.
- Distribution conditions (Section 3): source availability, notice preservation, executable redistribution rules.
- Compatibility gate: `Incompatible With Secondary Licenses` affects whether dual redistribution with GPL/LGPL/AGPL-family licenses is allowed.
- Termination/reinstatement logic (Section 5): automatic termination on non-compliance, with cure windows.

**Dependencies**
- Depends on downstream compliance processes, not runtime code.
- Interacts with project-level license notice handling, source release packaging, and binary distribution workflows.

**Integration role in repository**
- Serves as the authoritative license artifact for this vendored dependency inside Moby’s vendor tree.
- Supports legal traceability for third-party code included in container/virtualization builds.

**Risks**
- Compliance risk if notices are removed/altered or source-form obligations are missed during redistribution.
- Patent-termination risk if initiating certain patent litigation against contributors.
- Potential licensing complexity when combining with differently licensed components in larger distributions.

**Study notes**
- MPL-2.0 is file-level copyleft: modifications to MPL-covered files stay under MPL, while larger combined works can use other terms if MPL conditions are still met.
- Section 3.2 is operationally important for shipping binaries: make corresponding source available and communicate how to obtain it.
- Check whether any Exhibit B “Incompatible With Secondary Licenses” notice is present in relevant source files when assessing secondary-license compatibility.

