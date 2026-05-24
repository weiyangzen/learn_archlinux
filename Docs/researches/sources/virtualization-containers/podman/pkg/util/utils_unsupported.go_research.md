# Research: sources/virtualization-containers/podman/pkg/util/utils_unsupported.go

Source group: `group-034788-e4c44bffd2a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/util/changes.go`
- **Purpose/role:** Normalizes `--change`-style inputs into parser-friendly Dockerfile-like tokens; splits multiline entries, trims whitespace, drops empties.
- **Key symbols:** `DecodeChanges`; rewrites first `=` to space only when `=` appears before any whitespace (e.g., `CMD=/bin/sh` -> `CMD /bin/sh`).
- **Dependencies:** `strings` (`SplitSeq`, `TrimSpace`, `Index`, `IndexFunc`), `unicode.IsSpace`.
- **Risks/study notes:** Behavior is intentionally heuristic, not full Dockerfile parsing; option order/format edge cases should be validated at higher layers.

### `sources/virtualization-containers/podman/pkg/util/changes_test.go`
- **Purpose/role:** Unit coverage for `DecodeChanges` normalization rules.
- **Key symbols:** `TestDecodeChanges` table-driven cases for empty input, `KEY=VAL`, and label expressions with mixed spaces/equals.
- **Dependencies:** `testing`, `stretchr/testify/assert`.
- **Risks/study notes:** Does not cover multiline splitting despite production support; two cases (`space`/`equal`) are effectively duplicates.

### `sources/virtualization-containers/podman/pkg/util/filters.go`
- **Purpose/role:** Parses HTTP filter query payloads across Docker compatibility formats and converts to Podman’s `key=value` list/map forms.
- **Key symbols:** `FiltersFromRequest`, `NormalizeVolumePruneFilters`, `PrepareFilters`.
- **Dependencies:** `encoding/json`, `net/http`, `net/url`, `strings`, `fmt`.
- **Risks/study notes:** `FiltersFromRequest` reads `r.Form.Get(...)`; callers must ensure form/query parsing behavior is correct. Map iteration order is nondeterministic (output order not stable).

### `sources/virtualization-containers/podman/pkg/util/filters_test.go`
- **Purpose/role:** Validates label filter matching (delegated to common filters pkg) and volume-prune normalization semantics.
- **Key symbols:** `TestMatchLabelFilters`, `TestNormalizeVolumePruneFilters`.
- **Dependencies:** `go.podman.io/common/pkg/filters`, `net/url`, `testing`.
- **Risks/study notes:** Good coverage for `all` vs `anonymous` interactions; does not directly test `FiltersFromRequest` JSON compatibility branches.

### `sources/virtualization-containers/podman/pkg/util/kube.go`
- **Purpose/role:** Central constants for Podman-specific Kubernetes volume annotations.
- **Key symbols:** `VolumeDriverAnnotation`, `VolumeTypeAnnotation`, `VolumeDeviceAnnotation`, UID/GID/mount/import/image annotations.
- **Dependencies:** none beyond language constants.
- **Risks/study notes:** String constants form API surface; renames break compatibility with generated/consumed kube manifests.

### `sources/virtualization-containers/podman/pkg/util/mount_opts.go`
- **Purpose/role:** Canonical parser/validator for mount options (bind/tmpfs), including default propagation/security flags and conflict detection.
- **Key symbols:** `ProcessOptions`, `processOptionsInternal`, `ParseDriverOpts`, `ErrBadMntOption`, `ErrDupeMntOption`.
- **Dependencies:** `strings`, `fmt`, `errors`, `define.TypeBind`, `rootless.IsRootless`.
- **Risks/study notes:** Validation is stateful and option-order-sensitive (e.g., overlay advanced opts only accepted after `O`); many mutually-exclusive branches make regression risk high.

### `sources/virtualization-containers/podman/pkg/util/mount_opts_linux.go`
- **Purpose/role:** Linux implementation for deriving mount defaults from source filesystem flags.
- **Key symbols:** `getDefaultMountOptions`; defaults to `{noexec:false,nosuid:true,nodev:true}` and overrides via `unix.Statfs`.
- **Dependencies:** `golang.org/x/sys/unix`, `os.PathError`.
- **Risks/study notes:** Failure to `statfs` propagates error; callers of `ProcessOptions` can fail due to inaccessible source path.

### `sources/virtualization-containers/podman/pkg/util/mount_opts_other.go`
- **Purpose/role:** Non-Linux stub for `getDefaultMountOptions`.
- **Key symbols:** returns zero-value `defaultMountOptions`.
- **Dependencies:** build tag `!linux`.
- **Risks/study notes:** Defaults differ from Linux behavior; cross-platform tests must account for looser defaults.

### `sources/virtualization-containers/podman/pkg/util/rlimit.go`
- **Purpose/role:** Normalizes OCI rlimit names and clamps rootless `-1` limits to host max where needed.
- **Key symbols:** `FormatRlimits`, `ClampRlimitToHost`, `rlimitMaxToUint64`.
- **Dependencies:** `docker/go-units`, `runtime-spec/specs-go`, `unix.Getrlimit`, `rootless`, `logrus`.
- **Risks/study notes:** Uses warnings and fallback on parse/query errors (non-fatal); type-switch panic path in `rlimitMaxToUint64` assumes known unix ABI types.

### `sources/virtualization-containers/podman/pkg/util/utils.go`
- **Purpose/role:** Large utility hub for auth/input parsing, signal/time/sysctl handling, userns ID mapping logic, restart policy parsing, env defaults, and ID-map conversions.
- **Key symbols:** `ParseDockerignore`, `ParseRegistryCreds`, `ParseIDMap`/`GetAutoOptions`/`ParseIDMapping`, `ValidateSysctls`, `ParseInputTime`, `ParseRestartPolicy`, `ExecAddTERM`, mapping helpers (`breakInsert`, `fillIDMap`, etc.).
- **Dependencies:** broad: `securejoin`, `idtools`, `rootless/unshare/namespaces`, `runtime-spec`, `storage/types`, `signal`, `logrus`, etc.
- **Risks/study notes:** High-complexity ID-map code is correctness-critical; `ParseDockerignore` has intricate fallback/symlink logic; some helpers intentionally silent on partial failures (e.g., regex compile errors).

### `sources/virtualization-containers/podman/pkg/util/utils_darwin.go`
- **Purpose/role:** Darwin stub for PID descriptor capability.
- **Key symbols:** `GetContainerPidInformationDescriptors` returns unsupported error.
- **Dependencies:** `errors`, build tag `darwin`.
- **Risks/study notes:** Callers must handle platform-specific unsupported paths.

### `sources/virtualization-containers/podman/pkg/util/utils_freebsd.go`
- **Purpose/role:** FreeBSD implementations for process descriptor list and privileged-device no-op.
- **Key symbols:** `GetContainerPidInformationDescriptors`, `AddPrivilegedDevices` (no-op success).
- **Dependencies:** `runtime-tools/generate`.
- **Risks/study notes:** Descriptor list is curated to match Linux/AIX subset; device setup differences vs Linux may cause behavior gaps.

### `sources/virtualization-containers/podman/pkg/util/utils_linux.go`
- **Purpose/role:** Linux-specific device discovery and privileged-device injection logic for OCI specs.
- **Key symbols:** `FindDeviceNodes`, `isVirtualConsoleDevice`, `AddPrivilegedDevices`, `getDevices`, `DeviceFromPath`.
- **Dependencies:** `psgo`, OCI specs/generator, `unix`, `rootless`, `logrus`, filesystem traversal.
- **Risks/study notes:** `/dev` traversal is race-prone by nature; rootless path intentionally excludes `/dev/ptmx`, `/dev/tty*` for safety; virtual-console filtering differs by rootless/systemd mode.

### `sources/virtualization-containers/podman/pkg/util/utils_linux_test.go`
- **Purpose/role:** Unit coverage for Linux console-device detection heuristic.
- **Key symbols:** `TestIsVirtualConsoleDevice`.
- **Dependencies:** `testing`.
- **Risks/study notes:** Focused test only; broader Linux device/mount behavior lacks direct unit tests here.

### `sources/virtualization-containers/podman/pkg/util/utils_supported.go`
- **Purpose/role:** Non-Windows rootless runtime/config/state directory helpers.
- **Key symbols:** `GetRootlessRuntimeDir`, `GetRootlessConfigHomeDir`, `GetRootlessStateDir`.
- **Dependencies:** `rootless`, `storage/homedir`, `filepath`.
- **Risks/study notes:** `GetRootlessStateDir` path must stay synced with C-side rootless code (explicitly noted in comment).

### `sources/virtualization-containers/podman/pkg/util/utils_test.go`
- **Purpose/role:** Main utility test suite, heavily covering ID-map algebra, mount option parsing, sysctl/time parsing, conversions, and rootless mapping helpers.
- **Key symbols:** tests for `breakInsert`, `ParseIDMap`, `fillIDMap`, `getAvailableIDRanges`, `ProcessOptions`, `ParseDockerignore`, etc.
- **Dependencies:** `testify/assert`, `runtime-spec`, `idtools`, `storage/types`, stdlib test helpers.
- **Risks/study notes:** Strong coverage on mapping/mount edge cases; still mostly unit-level with mocked/defaulted filesystem behavior.

### `sources/virtualization-containers/podman/pkg/util/utils_unsupported.go`
- **Purpose/role:** Non-Linux stub for device-node lookup.
- **Key symbols:** `FindDeviceNodes` returns unsupported error.
- **Dependencies:** build tags `darwin || windows || freebsd`, `errors`.
- **Risks/study notes:** Call sites must branch by OS or gracefully handle this error.

### `sources/virtualization-containers/podman/pkg/util/utils_windows.go`
- **Purpose/role:** Windows-specific stubs and partial rootless path helpers.
- **Key symbols:** `IsCgroup2UnifiedMode` (NYI), `GetContainerPidInformationDescriptors` (NYI), `GetRootlessStateDir` (NYI), `GetRootlessRuntimeDir`, `GetRootlessConfigHomeDir` (error).
- **Dependencies:** `storage/homedir`, `filepath`, `errors`, `fmt`.
- **Risks/study notes:** Windows support is explicitly incomplete in util surface; consumers need capability detection and fallback behavior.

