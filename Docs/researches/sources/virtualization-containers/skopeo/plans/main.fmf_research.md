# Research: sources/virtualization-containers/skopeo/plans/main.fmf

Source group: `group-037223-6b98d5c9e8e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/plans/main.fmf`

### Purpose
Defines a `tmt`/`fmf` test plan for Skopeo, including environment preparation steps and package installation rules before executing tests.

### Important symbols and configuration
- `discover.how: fmf`
  - Test metadata is discovered via FMF.
- `execute.how: tmt`
  - Test execution is delegated to TMT.
- `prepare` steps (ordered):
  1. `when: distro == centos-stream or distro == rhel` (`order: 10`)
     - Installs `bats` manually from upstream tarball (`BATS_VERSION=1.12.0`) via `curl | tar`, then `./install.sh /usr`.
  2. `when: initiator == packit` (`order: 20`)
     - Adjusts `*podman-next*.repo` priority to `1` if present, then runs `dnf -y upgrade --allowerasing`.
  3. `how: install` with `exclude: ".*"`
     - Explicitly disables broad SRPM-driven install behavior.
  4. `how: install` `package: skopeo-tests`
     - Installs the main test package.

### Dependencies
- Runtime tools/services: `tmt`, `fmf`, `dnf`, shell utilities.
- Network dependency for BATS source download from GitHub.
- Packaging/repo dependency on `skopeo-tests` and optional Packit/COPR repo files.

### Integration role
Acts as the primary plan entry for test orchestration in CI-like environments, with distro- and initiator-conditional prep to normalize test tooling and repository behavior before running Skopeo tests.

### Risks
- Supply/availability risk: direct GitHub download during prep can fail or change availability.
- Reproducibility risk: manual BATS install bypasses distro package manager integrity/locking.
- System-state risk: `dnf upgrade --allowerasing` may alter dependency sets significantly.
- Repo-editing risk: `sed` operation on globbed repo files may behave unexpectedly if file patterns or formats differ.

### Study notes
- Verify whether BATS must be pinned/manual versus distro package alternatives.
- Confirm why Packit flow needs repo priority override plus full upgrade.
- Check interaction of `exclude: ".*"` with expected dependency resolution to ensure only intended packages are installed.

