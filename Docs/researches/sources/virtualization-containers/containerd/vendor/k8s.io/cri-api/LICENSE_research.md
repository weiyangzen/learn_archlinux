# Research: sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/LICENSE

Source group: `group-029387-c2036b6902ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/LICENSE`

- **Purpose**: Standard Apache License 2.0 text for vendored `k8s.io/cri-api` code, defining legal terms for use, modification, and redistribution.
- **Important symbols / configuration**:
  - Core defined terms: `License`, `Licensor`, `Legal Entity`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
  - Key operative sections:
    - `Section 2`: copyright grant.
    - `Section 3`: patent grant + patent-litigation termination trigger.
    - `Section 4`: redistribution conditions (`LICENSE` inclusion, modified-file notices, retention of notices, `NOTICE` handling).
    - `Sections 7-8`: warranty disclaimer and liability limitation.
- **Dependencies**:
  - No runtime/code dependency.
  - Compliance dependency on preserving license/notice metadata in source and distribution artifacts.
- **Integration role in repo**:
  - Acts as the governing license artifact for this vendored subtree.
  - Supports third-party license compliance for containerd’s Kubernetes CRI API dependency.
- **Risks**:
  - Distribution/compliance risk if required notices are omitted.
  - Legal risk if modified files are redistributed without change notices.
  - Patent-license loss risk if patent litigation is initiated as described in Section 3.
- **Study notes**:
  - Verify whether a corresponding `NOTICE` file exists in the same vendored package and is propagated in binary/source distributions.
  - Treat this file as immutable legal text; changes should only happen when upstream license terms change.

