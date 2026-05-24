# Research: sources/virtualization-containers/podman/contrib/minutes/README.md

Source group: `group-034600-a61d16ed03cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/contrib/minutes/20260424.md`

### Purpose
Meeting minutes for Podman core maintainers on **April 24, 2026**, capturing governance/process decisions rather than code changes.

### Important symbols / configuration
- Structural markers: `## Attendees`, `## Key decisions`, `## Key discussions`.
- Governance decisions captured as durable policy signals:
  - Approved subprojects for new Podman GitHub org:
    - `container-libs`, `podman.io`, `buildah.io`, `go.podman.io`, `machine-os`, `podman-py`
    - `container-selinux` explicitly deferred.
  - CNCF incubation submission process:
    - Present to core maintainers before submission.
    - Majority (or more) maintainer agreement required.
  - CI governance:
    - Paul Holzinger designated maintainer representative for CI-impacting discussions.
    - Maintainer participation required for CI design/approval.
  - Cadence/process:
    - Core maintainer meetings move to monthly.
    - `MAINTAINERS.md` review owners assigned (Podman/Brent, Skopeo/Miloslav, Buildah/Tom).

### Dependencies
- Human/process dependency on core maintainer consensus and review flow.
- Cross-repo dependency on `MAINTAINERS.md` upkeep and CI ownership practices.
- External dependency implied: CNCF incubation workflow.

### Integration role
- Serves as a governance artifact under `contrib/minutes`, informing project operations across Podman-adjacent repos/subprojects.
- Provides traceability for organizational and CI policy decisions that may affect contributor workflow and repo administration.

### Risks
- `Attendees` marked “Not captured,” reducing accountability/auditability.
- Several decisions are policy-level but not linked to enforcement docs/PRs (risk of drift between minutes and actual practice).
- “It depends” decision-routing guidance is ambiguous and may cause inconsistent escalation paths.
- Deferred `container-selinux` decision could remain unresolved without follow-up tracking.

### Study notes
- Treat this as high-signal governance context for 2026 organizational restructuring.
- Cross-check subsequent minutes/PRs for:
  - CNCF incubation preparation artifacts.
  - CI process changes with maintainer sign-off.
  - Updates to `MAINTAINERS.md` across Podman/Skopeo/Buildah.
- Useful when analyzing why certain repo/process changes required maintainer-level coordination.

---

## FILE: `sources/virtualization-containers/podman/contrib/minutes/README.md`

### Purpose
Directory-level documentation stating that this folder stores core maintainer meeting minutes.

### Important symbols / configuration
- Single heading: `# Core Maintainer minutes`.
- No operational configuration; purely descriptive.

### Dependencies
- Depends on presence of dated minute files in the same directory for actual content.

### Integration role
- Acts as a lightweight index/intent marker for contributors and researchers navigating `contrib/minutes`.

### Risks
- Minimal detail; no contribution format, naming convention, or required fields (e.g., attendees/actions), which can lead to inconsistent minute quality.

### Study notes
- Use as directory intent only; substantive analysis must come from per-date markdown files.
- If standardization is needed, this README is the natural place to add minute template guidance.

