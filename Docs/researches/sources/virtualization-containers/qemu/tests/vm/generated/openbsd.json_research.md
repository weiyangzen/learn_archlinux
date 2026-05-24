# Research: sources/virtualization-containers/qemu/tests/vm/generated/openbsd.json

Source group: `group-036999-58aec5ba424f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/vm/generated/README`

**Purpose**
- Marks this directory as machine-generated metadata for QEMU VM test environments.
- Declares regeneration path: `make lcitool-refresh` (from libvirt-ci tooling).

**Important symbols/configuration**
- `# FILES IN THIS FOLDER WERE AUTO-GENERATED`: do not hand-edit expectation.
- Regeneration command is the authoritative update mechanism.
- Upstream generator reference: `https://gitlab.com/libvirt/libvirt-ci`.

**Dependencies**
- Build workflow depends on `lcitool`/libvirt-ci integration being available in the repo/toolchain.

**Integration role**
- Serves as provenance/control metadata for JSON environment manifests in this folder.
- Helps reviewers distinguish generated dependency manifests from manually curated test logic.

**Risks**
- Manual edits can be overwritten on next refresh.
- Generator/version drift in libvirt-ci may change package sets unexpectedly.

**Study notes**
- Treat this folder as derived state; investigate generation rules in `lcitool` config rather than editing outputs.

---

## `sources/virtualization-containers/qemu/tests/vm/generated/freebsd.json`

**Purpose**
- Defines FreeBSD VM test/build environment inputs: tool paths, package manager command, OS packages, and Python package channels.

**Important symbols/configuration**
- Tool paths pinned explicitly:
  - `ccache`: `/usr/local/bin/ccache`
  - `make`: `/usr/local/bin/gmake`
  - `ninja`: `/usr/local/bin/ninja`
  - `python`: `/usr/local/bin/python3`
  - `pip3`: `/usr/local/bin/pip`
- `packaging_command`: `pkg` (FreeBSD package manager entrypoint).
- Package buckets:
  - `pkgs`: large dependency set (build, runtime, graphics, network, docs/testing, Rust/Python toolchain).
  - `cpan_pkgs`, `cross_pkgs`, `pypi_pkgs`: currently empty.

**Dependencies**
- Broad dependency surface includes core build stack (`meson`, `ninja`, `pkgconf`, `glib`, `git`), UI/graphics (`gtk3`, `sdl2`, `virglrenderer`, `vulkan-tools`), protocol/libs (`gnutls`, `libssh`, `spice-protocol`, `usbredir`), and Python 3.11 ecosystem (`py311-*`).

**Integration role**
- Likely consumed by VM provisioning/test jobs to install deterministic FreeBSD prerequisites for QEMU CI/test execution.
- Encodes both system package dependencies and interpreter/tool binary locations used by automation scripts.

**Risks**
- Hardcoded `/usr/local/bin/*` paths may break if image layout differs.
- Version-coupled package names (`py311-*`, `capstone4`, `ccache4`) can age out in ports/pkg repos.
- Very large package set increases provisioning time and failure surface.

**Study notes**
- Compare this manifest against other OS manifests to identify minimum common dependency core.
- Track which listed packages are test-only vs build-critical to reduce CI footprint.

---

## `sources/virtualization-containers/qemu/tests/vm/generated/openbsd.json`

**Purpose**
- Defines OpenBSD VM test/build environment with a slimmer dependency set than FreeBSD.

**Important symbols/configuration**
- Tool paths:
  - `ccache`: `/usr/local/bin/ccache`
  - `make`: `/usr/local/bin/gmake`
  - `ninja`: `/usr/local/bin/ninja`
  - `python`: `/usr/local/bin/python3`
  - `pip3`: `/usr/local/bin/pip3`
- `packaging_command`: `pkg_add` (OpenBSD package installer).
- Dependency buckets:
  - `pkgs`: compact set focused on build essentials.
  - `cpan_pkgs`, `cross_pkgs`, `pypi_pkgs`: empty.

**Dependencies**
- Minimal build/toolchain stack (`bash`, `bison`, `gmake`, `meson`, `ninja`, `pkgconf`, `python3`, `glib2`, etc.).

**Integration role**
- Provides OpenBSD-specific provisioning contract for VM-based CI/test jobs.
- Keeps OpenBSD lane lean, likely reflecting platform support constraints or reduced feature matrix.

**Risks**
- Fewer packages may imply missing optional features vs other OS lanes (potential coverage gap).
- Same hardcoded binary-path fragility as FreeBSD manifest.
- `pkg_add` behavior can vary with mirror/state, affecting reproducibility.

**Study notes**
- Diff against FreeBSD manifest to understand platform feature parity and expected test exclusions.
- Confirm whether absent deps are intentionally unsupported or implicitly pulled transitively.

