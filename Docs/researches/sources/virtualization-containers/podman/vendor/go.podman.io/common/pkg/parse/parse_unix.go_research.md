# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/parse/parse_unix.go

Source group: `group-035633-37c6eccde9fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/parse/parse.go`

**Purpose**
- Core parsing/validation helpers for container CLI/user input around mounts and device strings.
- Enforces option compatibility early, returning normalized option lists or structured device parts.

**Important symbols / configuration**
- `ValidateVolumeOpts(options []string) ([]string, error)`
- `Device(device string) (src, dest, permissions string, err error)`
- `isValidDeviceMode(mode string) bool`
- `ValidateVolumeHostDir(hostDir string) error`
- `ValidateVolumeCtrDir(ctrDir string) error`
- Accepted volume flags include access mode (`rw|ro`), label flags (`z|Z|O`), propagation flags, bind flags, exec/dev/suid toggles, copy flags, overlay extras (`upperdir=...`, `workdir=...`), idmap, and Podman-specific `nocreate`.
- `cached`/`delegated` are intentionally discarded (Docker macOS compatibility behavior).

**Dependencies**
- Stdlib: `errors`, `fmt`, `path`, `path/filepath`, `strings`.
- External: `go.podman.io/storage/pkg/fileutils` for host path existence checks.

**Integration role**
- Shared guardrail layer used by higher-level engine subcommands before mount/device setup.
- Prevents conflicting flag combinations and malformed device/volume specs from reaching runtime/cgroup/device wiring code.

**Risks / edge cases**
- `strings.Contains(opt, "upperdir")` / `"workdir"` matches substrings, not strict key parsing; unusual tokens containing those substrings may be accepted.
- Duplicate detection is per category, so first conflicting duplicate hard-fails the whole option set.
- `Device()` allows shorthand forms and infers destination from source; malformed colon patterns fail fast.
- Host dir validation only checks existence for absolute paths; relative paths are treated as named volumes by design.
- Container dir validation uses `path.IsAbs` (Unix-style absolute requirement).

**Study notes**
- This file defines parsing contracts that upstream callers must rely on; behavior here directly shapes CLI compatibility.
- Error messages are explicit and user-facing, so changes affect UX/tests.
- Good place to start when debugging “invalid option/device specification” errors from Podman CLI.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/parse/parse_unix.go`

**Purpose**
- Unix-targeted conversion from user device mapping strings to OCI/cgroup device objects.
- Extends `Device()` parsing with filesystem inspection and device enumeration.

**Important symbols / configuration**
- Build tag: `//go:build linux || darwin || freebsd`
- `DeviceFromPath(device string) ([]config.Device, error)`
- Rootless constraint: disallows device rename (`src != dst`) when `unshare.IsRootless()`.

**Dependencies**
- Stdlib: `fmt`, `os`, `path/filepath`.
- External:
- `github.com/moby/sys/devices` (`DeviceFromPath`, `GetDevices`)
- `github.com/opencontainers/cgroups/devices/config` (device model + permissions type)
- `go.podman.io/storage/pkg/unshare` (rootless detection)

**Integration role**
- Bridges CLI/device string input into low-level runtime device entries.
- Handles both single-device paths and directory-of-devices mappings.
- Normalizes destination paths for directory mappings via `filepath.Join(dst, base(srcDevicePath))`.

**Risks / edge cases**
- Depends on `os.Stat(src)`; missing/inaccessible paths fail immediately.
- Directory mappings can expand to many device entries; behavior depends on `devices.GetDevices` recursion/selection semantics.
- Rootless rename prohibition can surprise users expecting Docker-like remapping flexibility.
- Permission string validity is inherited from `Device()`/`isValidDeviceMode`.

**Study notes**
- This is the handoff point from parse-layer strings to runtime-consumable `config.Device` objects.
- If device mounts behave differently between rootless/rootful, this function is a primary checkpoint.
- Build tag means behavior is intentionally platform-scoped; non-Unix variants should be checked separately for parity.

