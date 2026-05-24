# Research: sources/virtualization-containers/containerd/integration/images/image_list.sample.toml

Source group: `group-028450-4d225205c36d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/integration/images/README.md`

- **Purpose**: Operational guide for building containerd integration test images, especially Windows-specific test images (`volume-copy-up`, `volume-ownership`) whose filesystem security metadata must be created on Windows to keep tests meaningful.
- **Important config/symbols**:
  - Windows host version compatibility rule: host must be `>=` target image versions.
  - Required build mode for cross-version Windows images: `docker build --isolation=hyperv`.
  - Required services/ports: `sshd` on `22`, Docker TLS on `2376`.
  - Required client cert artifacts: `ca.pem`, `cert.pem`, `key.pem` copied to Linux `~/.docker`.
  - Build workflow commands: `make setup-buildx`, `make configure-docker`, `make build-registry`, `make push-manifest`.
- **Dependencies**:
  - Windows Server (recommended `ltsc2022`), Hyper-V features, DockerMsftProvider, OpenSSH server.
  - Optional nested virtualization via KVM/libvirt with `vmx` CPU feature.
  - External helper image: `stefanscherer/dockertls-windows:2.5.5`.
- **Integration role**: Connects image production pipeline to integration tests by ensuring test fixtures (especially Windows ACL/ownership-sensitive ones) are built with correct platform semantics and pushed as multi-arch manifests.
- **Risks / gotchas**:
  - Building those Windows images on Linux invalidates ownership/copy-up tests (owners collapse to `ContainerAdministrator`).
  - Remote Docker daemon exposure (`2376`) increases security surface; cert and firewall/NSG handling is critical.
  - Version drift between documented tags and current test expectations can silently break CI reproducibility.
- **Study notes**:
  - Compare this doc’s image tags and steps with current Makefiles/CI jobs.
  - Verify if TLS setup image/version and PowerShell install flow are still maintained upstream.
  - Confirm whether manifest push includes all OS/arch tuples expected by current test matrix.

---

## FILE: `sources/virtualization-containers/containerd/integration/images/image_list.go`

- **Purpose**: Central registry of integration-test image references with defaults plus optional override via TOML (`-image-list` flag).
- **Important symbols/configuration**:
  - `type ImageList`: fields for named test images (`Alpine`, `BusyBox`, `Pause`, `VolumeCopyUp`, etc.).
  - `imageListFile` flag: path to override TOML.
  - `initImages(...)`: sets defaults, optionally unmarshals TOML into `imageList`, initializes `imageMap`.
  - Integer constants (`None`, `Alpine`, ... `Whiteout`) provide stable IDs for callers.
  - `Get(image int) string`: lazy one-time init via `sync.Once` and returns mapped reference.
- **Dependencies**:
  - `flag`, `os`, `sync`, `fmt` (stdlib).
  - `github.com/pelletier/go-toml/v2` for TOML parsing.
  - `github.com/containerd/log` for runtime visibility.
- **Integration role**: Shared lookup layer used by integration tests to pull deterministic image refs without hardcoding strings across test files.
- **Risks / gotchas**:
  - `panic` on read/unmarshal failure can abort entire test run rather than soft-failing with clearer test-level diagnostics.
  - Unknown image ID returns empty string (map lookup zero value), which may fail later in less obvious ways.
  - TOML field-name matching/casing behavior matters; mismatches can silently keep defaults.
  - `sync.Once` makes image list immutable after first `Get`; later flag/file changes in-process are ignored.
- **Study notes**:
  - Track where each numeric image constant is consumed to understand coverage and required tags.
  - Validate whether any tests rely on mutating image source at runtime (would conflict with `Once` behavior).
  - Consider adding explicit validation for missing/empty required image refs in future hardening.

---

## FILE: `sources/virtualization-containers/containerd/integration/images/image_list.sample.toml`

- **Purpose**: Example override file for replacing default image refs used by `image_list.go`.
- **Important config**:
  - Includes sample overrides for `alpine`, `busybox`, `pause`, `VolumeCopyUp`, `VolumeOwnership`, `ArgsEscaped`.
  - Demonstrates mixed registries (`docker.io`, `registry.k8s.io`, `ghcr.io`, `azurecr.io`).
- **Dependencies**:
  - Parsed by `go-toml/v2` into `ImageList` struct via `toml.Unmarshal`.
- **Integration role**: User-facing template enabling local/CI environments to pin alternate registries/tags (e.g., mirrored/private registries).
- **Risks / gotchas**:
  - Mixed key casing (`alpine` vs `VolumeCopyUp`) can be confusing; behavior depends on decoder’s field-name mapping rules.
  - Sample omits several fields present in `ImageList` (`BusyBoxByDigest`, `ResourceConsumer`, `Nginx`, `Whiteout`), so defaults remain active unless explicitly set.
  - `latest` tags in sample (`alpine`, `busybox`) reduce reproducibility versus digest/tag pinning.
- **Study notes**:
  - Prefer immutable tags/digests in production CI override files.
  - Align key style consistently to reduce operator error.
  - Cross-check sample against current `ImageList` fields to avoid stale template drift.

