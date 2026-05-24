# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/LICENSE

Source group: `group-028765-70130a22f93d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/LICENSE`

### Purpose
Defines the legal terms for using and redistributing the vendored `go-dmverity` component under **Apache License 2.0**.

### Important symbols / configuration
No code symbols or runtime configuration. Key legal constructs are the defined terms and grant conditions:
- Definitions: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Section 2: copyright license grant.
- Section 3: patent license grant with patent-litigation termination trigger.
- Section 4: redistribution requirements (`LICENSE` inclusion, modification notices, retaining notices, `NOTICE` handling).
- Sections 7–8: warranty disclaimer and limitation of liability.
- Section 9: optional support/warranty can be offered only on distributor’s own behalf.

### Dependencies
- No software/runtime dependency.
- Compliance dependency: downstream packaging/release processes must preserve required license/notice text.

### Integration role
As a vendored third-party license file, it supports repository-wide OSS compliance for containerd’s bundled `go-dmverity` code. It must travel with source/binary redistributions that include this component.

### Risks
- Missing license/notice propagation in distribution artifacts can create compliance exposure.
- Modifying vendored files without prominent change notices can violate Section 4(b).
- Patent-claim litigation involving the work can terminate granted patent rights (Section 3).

### Study notes
- Treat this as authoritative licensing metadata, not implementation logic.
- When auditing this subtree, also verify whether a `NOTICE` file exists and is propagated where required.
- For SBOM/legal review, record license as **Apache-2.0** and map obligations to build/release steps.

