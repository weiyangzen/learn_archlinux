# Research: sources/virtualization-containers/podman/vendor/modules.txt

Source group: `group-035104-2ae0281438d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/modules.txt`

- **Purpose**: Vendored Go dependency manifest for the Podman source tree in this repo snapshot. It records exact module versions and package paths included under `vendor/`, acting as a reproducibility and supply-chain lockfile for builds.
- **Important symbols/configuration**:
  - `# <module> <version>`: module pin (tags or pseudo-versions).
  - `## explicit; go <ver>`: module is directly required (not only transitive), plus its declared minimum Go version.
  - Following lines list vendored import paths from that module.
- **Dependency profile (high-level)**:
  - Container runtime/image stack: `go.podman.io/{buildah,common,image/v5,storage}`, `github.com/opencontainers/*`, `github.com/containerd/*`, `github.com/moby/*`, `github.com/docker/*`.
  - Host/runtime integration: cgroups, seccomp, SELinux, rootless networking, netlink, storage drivers (`overlay`, `btrfs`, `zfs`, `vfs`), virtualization (`libvirt`, `qemu`, `vfkit`, `hyperv`-related libs).
  - Security/signing/auth: `ocicrypt`, `sigstore`, `fulcio`, OIDC/OAuth2, PKCS11, SSH, crypto suites.
  - API/telemetry/protocol: gRPC/protobuf, OpenTelemetry, HTTP/router/logging libraries.
- **Integration role**: Central reference for what Podman vendor code is actually compiled against in this repository. Any behavior, vulnerability, or platform issue in Podman here must be traced to these pinned versions, not latest upstream.
- **Risks**:
  - Large supply-chain surface area (many direct modules).
  - Mixed and high Go-version requirements (`go 1.24+`/`1.25+` in many modules) can cause toolchain incompatibility if local Go is older.
  - Pseudo-version pins (date+commit) reduce human readability and can hide drift from tagged releases.
  - Cross-platform breadth (Linux/Windows/macOS/Hyper-V/vsock/libvirt) increases conditional-path complexity and untested edge risk.
- **Study notes**:
  - Treat this file as generated/authoritative inventory; do not hand-edit.
  - For deeper tracing, map critical features (image pull/signature, rootless net, storage driver selection, checkpoint/restore) to the corresponding modules listed here.
  - Prioritize auditing direct `## explicit` modules first, then high-risk security/network/runtime transitive trees.

