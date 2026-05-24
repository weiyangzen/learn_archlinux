# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/LICENSE

Source group: `group-033132-63bfc2f9d6cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/LICENSE`

- **Purpose**
  - Declares that vendored `containerd` code is licensed under **Apache License 2.0**.
  - Defines legal terms for use, modification, redistribution, contribution, patent rights, warranty disclaimer, and liability limits.

- **Important symbols / configuration**
  - Core operative clauses are Sections **2** (copyright grant), **3** (patent grant + patent-termination trigger), **4** (redistribution conditions), **5** (contribution licensing), **6** (trademark limits), **7-8** (no warranty / liability limitation).
  - Redistribution conditions require: include license text, mark modified files, retain notices, and propagate NOTICE attributions where applicable.

- **Dependencies**
  - No runtime/build dependency; this is a legal dependency for compliance.
  - Interacts with `NOTICE` file obligations via Section 4(d).

- **Integration role**
  - Governs how this vendored subtree can be copied, modified, and shipped inside the larger Moby source/distributions.
  - Enables commercial/internal redistribution while imposing attribution and notice-preservation duties.

- **Risks**
  - Compliance risk if redistributors omit license text, miss modification notices, or drop required attributions.
  - Patent risk management: initiating patent litigation over the Work can terminate granted patent rights (Section 3).
  - Trademark misuse risk if names/marks are used beyond descriptive attribution.

- **Study notes**
  - Treat as a mandatory checklist item for release packaging and SBOM/legal review.
  - Verify derivative distributions include both Apache-2.0 text and any required NOTICE content.

---

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/NOTICE`

- **Purpose**
  - Provides attribution and legal advisory text accompanying the Apache-licensed distribution.
  - Includes Docker copyright attribution and export-control caution language.

- **Important symbols / configuration**
  - Key elements: copyright notice, origin attribution (`Docker, Inc.`), and legal counsel note on U.S./other government restrictions.
  - References external compliance resources: BIS and Apache crypto guidance URLs.

- **Dependencies**
  - Legally coupled to Apache-2.0 Section 4(d): if NOTICE exists in the upstream Work, derivative distributions must carry readable attribution notices.

- **Integration role**
  - Serves as the attribution payload that downstream packagers should preserve in NOTICE/docs/UI notice surfaces (as applicable).
  - Supports provenance tracking for vendored container runtime components.

- **Risks**
  - Distribution/compliance risk if this NOTICE is stripped or not reproduced where required.
  - Operational/legal risk if export-control implications are ignored in certain jurisdictions/use cases.

- **Study notes**
  - For redistribution workflows, pair this file with `LICENSE` in release artifacts.
  - Compliance reviews should distinguish informational counsel text vs. binding license clauses, but still retain required notices.

