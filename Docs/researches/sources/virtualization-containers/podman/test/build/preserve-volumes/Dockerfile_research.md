# Research: sources/virtualization-containers/podman/test/build/preserve-volumes/Dockerfile

Source group: `group-034802-b88fb84fb7f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/build/preserve-volumes/Dockerfile`

### Purpose
Build-test fixture for Podman image build behavior around `VOLUME` semantics, specifically whether data under declared volumes is preserved/frozen correctly across later `RUN` steps and whether `ADD` behavior into volume paths persists as expected.

### Important Symbols / Configuration
- `FROM alpine`: minimal base image for deterministic filesystem behavior.
- `RUN mkdir -p /vol/subvol/subsubvol`: seeds nested directory structure.
- `RUN dd ... of=/vol/subvol/subsubvol/subsubvolfile`: creates initial file before any volume declaration.
- `VOLUME /vol/subvol`: first freeze point for subvolume subtree.
- Post-freeze writes:
  - `RUN dd ... of=/vol/subvol/subvolfile` (expected to be absent in committed image)
  - `RUN dd ... of=/vol/volfile` (expected to persist at this stage)
- `VOLUME /vol`: second freeze point at parent volume.
- Redundant declaration: `VOLUME /vol/subvol` to verify idempotency/redundancy handling.
- Post-parent-freeze write:
  - `RUN dd ... of=/vol/anothervolfile` (expected absent in committed image)
- `ADD Dockerfile /vol/Dockerfile` and `/vol/Dockerfile2` + `stat` checks:
  - explicit assertions that `ADD`ed files into `/vol` should persist.

### Dependencies
- Build engine support for Dockerfile instructions (`RUN`, `VOLUME`, `ADD`).
- Alpine userspace tools:
  - `dd` for deterministic file creation
  - `stat` for build-time existence checks
- Build context must include this `Dockerfile` (self-copy via `ADD Dockerfile ...`).

### Integration Role
Part of Podman test suite under build/preserve-volumes; acts as a regression/specification fixture to validate volume-preservation rules during image commit/layering. Comments encode expected outcomes used by surrounding tests.

### Risks / Edge Cases
- Semantics may vary across runtimes or versions (Docker vs Podman nuances around `VOLUME` and later layer writes).
- Reliance on comment-stated expectations means external harness must validate final image state; `stat` only validates `ADD` during build.
- Self-referential `ADD Dockerfile ...` can fail if build context/path differs.
- `dd` without explicit status control may produce noisy logs but functionally stable.

### Study Notes
- Key behavior under test: writes **after** a `VOLUME` declaration to that path should not appear in committed image content for that volume.
- Distinguishes parent vs child volume freeze points and tests redundant re-declaration.
- Includes a positive control (`/vol/volfile`) and negative controls (`/vol/subvol/subvolfile`, `/vol/anothervolfile`) plus `ADD` persistence checks.

