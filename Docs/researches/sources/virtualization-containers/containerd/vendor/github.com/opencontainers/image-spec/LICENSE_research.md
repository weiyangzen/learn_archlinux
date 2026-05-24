# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/LICENSE

Source group: `group-028931-d161c699e7f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/image-spec/LICENSE`

**Purpose**
- Stores the full Apache License 2.0 text for the vendored `opencontainers/image-spec` dependency (copyright notice: 2016 The Linux Foundation).
- Acts as the legal grant/conditions document for use, modification, and redistribution of that source.

**Important symbols / configuration points**
- Section 2: copyright license grant.
- Section 3: patent license grant, with patent-litigation termination trigger.
- Section 4 (`a`-`d`): redistribution conditions (include license, mark modified files, retain notices, propagate `NOTICE` attributions when applicable).
- Section 5: default contribution licensing under Apache-2.0 unless explicitly stated otherwise.
- Sections 7-8: warranty disclaimer and limitation of liability.
- Section 6: no trademark rights granted.

**Dependencies**
- No runtime/code dependency; this is a compliance artifact.
- Operational dependency on release/packaging processes that must preserve license + attribution requirements.

**Integration role**
- Part of vendor tree provenance for `containerd`’s bundled `opencontainers/image-spec`.
- Supports legal/SBOM/license-audit workflows and downstream redistribution compliance.

**Risks**
- Compliance risk if redistributed binaries/sources omit Apache-2.0 text or required notices.
- Risk of missing “modified file” annotations in derivative works.
- Patent rights can terminate if patent litigation is initiated under Section 3.
- Misassumption risk: license explicitly disclaims warranty/liability.

**Study notes**
- Verify whether corresponding `NOTICE` content exists upstream and is propagated in distributions.
- Ensure repo-level third-party license inventory/SBOM maps this component as Apache-2.0.
- Check release automation includes vendor license files in source and binary distribution artifacts.

