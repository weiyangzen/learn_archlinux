# Research: sources/virtualization-containers/containerd/vendor/modules.txt

Source group: `group-028630-32a6d4c91120`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/modules.txt`

### Purpose
`vendor/modules.txt` is Go’s vendoring manifest for the containerd source tree in this repo snapshot. It records the exact vendored module set (module path, pinned version, and imported package paths) used to build/test with `-mod=vendor`, supporting reproducibility and offline builds.

### Important Symbols / Configuration
- `# <module> <version>`: module/version pin (including pseudo-versions and pre-releases).
- `## explicit; go <ver>`: module is a direct requirement; includes the module’s declared Go version floor.
- Following package lines: specific imported packages from that module included in vendor.
- Replace directive appears in-file:
  - `# github.com/containerd/containerd/api v1.11.0 => ./api`
  - trailing `# github.com/containerd/containerd/api => ./api`
  This indicates local replacement to in-repo `./api` rather than upstream tag resolution.

### Dependency Landscape (high-level)
- Core container runtime stack: `containerd/*`, OCI specs/tools, snapshotters (`btrfs`, `zfs`), cgroups, CNI.
- Kubernetes/CRI integration: `k8s.io/*` (`cri-api`, `cri-client`, `cri-streaming`, `client-go`).
- Observability: Prometheus + OpenTelemetry + gRPC middleware.
- Platform-specific runtimes:
  - Windows: `go-winio`, `hcsshim`, WMI-related deps.
  - Linux security/storage: `selinux`, dm-verity, eBPF, filesystem libs.
- Crypto/image security: `ocicrypt`, `go-jose`, PKCS11, OpenPGP-related packages.

### Integration Role
This file is not business logic; it is supply-chain/build plumbing. It bridges `go.mod`/`go.sum` resolution to vendored source selection and constrains what code is actually compiled when vendoring is enabled in this containerd subtree.

### Risks
- Toolchain drift: declared module Go versions span up to `go 1.26.0`; older local toolchains may fail.
- Version risk surface: mix of stable tags, RCs (e.g., `hcsshim v0.15.0-rc.1`), and pseudo-versions increases regression/audit overhead.
- Replace-path coupling: local `./api` replacement can silently diverge from upstream expectations.
- Large attack/maintenance surface: very broad transitive set across runtime, networking, crypto, telemetry, and OS-specific code.

### Study Notes
- Correlate with `go.mod`/`go.sum` to confirm why each `explicit` module exists.
- Audit pseudo-version and RC dependencies first during upgrades.
- Treat `vendor/modules.txt` as generated artifact; manual edits are fragile and typically overwritten by `go mod vendor`.

