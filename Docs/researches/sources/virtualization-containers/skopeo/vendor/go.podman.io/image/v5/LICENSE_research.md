# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/LICENSE

Source group: `group-037470-94f08f0eda17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/LICENSE`

**Purpose**
- Declares that vendored `go.podman.io/image/v5` content is distributed under **Apache License 2.0**.
- Establishes legal terms for use, modification, redistribution, contribution, patent grant, and liability disclaimers.

**Important symbols / configuration**
- Key defined legal terms: `License`, `Licensor`, `Legal Entity`, `Source`, `Object`, `Work`, `Derivative Works`, `Contribution`, `Contributor`.
- Core operational clauses:
  - `Section 2`: copyright grant.
  - `Section 3`: patent grant + patent-termination trigger on litigation.
  - `Section 4`: redistribution obligations (`include license`, `mark modified files`, `retain notices`, `carry NOTICE attributions when applicable`).
  - `Section 7/8`: warranty disclaimer and limitation of liability.
- Practical compliance artifact referenced: optional upstream `NOTICE` file handling requirements.

**Dependencies**
- No runtime/code dependency.
- Compliance dependency on distribution process: packaging/release must preserve required license/notice text.

**Integration role in repository**
- Part of vendored third-party source tree; supports legal provenance and redistribution rights for container-image related code pulled into this repo.
- Acts as a policy boundary for how this subtree can be modified and redistributed.

**Risks**
- Compliance risk if redistributed binaries/sources omit Apache-2.0 text or required attribution/NOTICE handling.
- Process risk if local modifications are not clearly marked as required by Section 4(b).
- Legal risk if contributors/maintainers misunderstand patent-retaliation clause (Section 3).

**Study notes**
- Treat as a governance file, not implementation logic.
- During audits, verify: license file inclusion, attribution retention, modified-file markings, and NOTICE propagation where applicable.
- If combining with differently licensed components, check compatibility at distribution time.

