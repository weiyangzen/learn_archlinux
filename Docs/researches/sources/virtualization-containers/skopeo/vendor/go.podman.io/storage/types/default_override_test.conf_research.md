# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/default_override_test.conf

Source group: `group-037593-eb4cab06b217`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/default_override_test.conf`
- **Purpose**: Test fixture for storage config override behavior, especially env-driven/default resolution for `graphroot` and `rootless_storage_path`.
- **Important config**: `[storage]`, `driver=""`, `graphroot="environment_override_graphroot"`, `rootless_storage_path="environment_override_rootless_storage_path"`.
- **Dependencies**: Consumed by config parsing tests via `configfile.ParseTOML` paths in `options.go`.
- **Integration role**: Validates precedence logic between default paths, rootless path, and explicit graphroot.
- **Risks**: Placeholder-like path values are not real filesystem paths; only safe in tests.
- **Study notes**: Compare with `storage_test.conf` to understand expected override matrix.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/errors.go`
- **Purpose**: Central typed/sentinel error definitions for containers/storage operations.
- **Important symbols**: `ErrContainerUnknown`, `ErrImageUnknown`, `ErrLayerUnknown`, mutation-safety errors (`ErrStoreIsReadOnly`), integrity/accounting errors (`ErrLayerIncorrectContentDigest`, `ErrLayerContentModified`, etc.), namespace/id errors (`ErrInvalidMappings`, `ErrNoAvailableIDs`).
- **Dependencies**: Go stdlib `errors`; imported and matched across higher layers using `errors.Is`.
- **Integration role**: Shared error contract across storage backends, metadata loading, deletion, validation, and consistency checks.
- **Risks**: Any downstream string matching (instead of sentinel matching) is brittle; semantic overlap among “unknown/missing/unreferenced” errors can be misused.
- **Study notes**: Map these errors to caller behavior (retry, repair, fatal) when reviewing consumers.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/idmappings.go`
- **Purpose**: Define ID mapping option structs and parse user/group namespace mapping inputs.
- **Important symbols**: `AutoUserNsOptions`, `IDMappingOptions`, `ParseIDMapping`.
- **Key behavior**:
  - Mirrors UID/GID inputs when only one side is provided.
  - For non-root with no maps/subuid/subgid, auto-injects single self-map (`0:<uid/gid>:1`).
  - Builds mappings from `idtools.NewIDMappings` plus explicit `idtools.ParseIDMap`.
  - Flips `HostUIDMapping`/`HostGIDMapping` false when mappings exist.
- **Dependencies**: `go.podman.io/storage/pkg/idtools`, `os`, `fmt`.
- **Integration role**: Core translation layer from CLI/config mapping strings to runtime `StoreOptions`-compatible mapping structs.
- **Risks**: Error text for GID parse references UID slice (`failed to create ParseGIDMap GID=%s` uses `UIDMapSlice`), which can mislead debugging.
- **Study notes**: Trace how explicit maps combine with subuid/subgid-derived maps to avoid accidental duplicate/overlapping ranges.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/options.go`
- **Purpose**: Main storage option model + loader for `storage.conf`, env overrides, rootless defaults, and driver option assembly.
- **Important symbols/config**:
  - `TomlConfig` (TOML schema bridge), `StoreOptions`, `LoadOptions`.
  - `DefaultStoreOptions()` caching via `sync.OnceValues`.
  - `LoadStoreOptions()` re-parses each call.
  - Env knobs: `CONTAINERS_STORAGE_CONF`, `STORAGE_DRIVER`, `STORAGE_OPTS`.
  - Driver alias normalization: `overlay2 -> overlay`.
- **Dependencies**: `configfile.ParseTOML`, `cfg.GetGraphDriverOptions`, `homedir`, `idtools`, `unshare`, `logrus`.
- **Integration role**: Canonical initialization path before `GetStore()`; unifies platform defaults, rootless behavior, file config, and env precedence.
- **Risks**:
  - Precedence complexity (`rootless_storage_path` parsed before `graphroot`, but `graphroot` wins).
  - `STORAGE_OPTS` fully replaces computed driver options.
  - Invalid `imagestore == graphroot` is hard error.
  - Cached `DefaultStoreOptions()` can mask runtime config changes.
- **Study notes**: Build a precedence table (defaults -> rootless defaults -> config -> env) for reliable troubleshooting.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/options_bsd.go`
- **Purpose**: BSD-specific default rootful storage paths.
- **Important symbols**: build tag `freebsd || netbsd`; `defaultRunRoot="/var/run/containers/storage"`, `defaultGraphRoot="/var/db/containers/storage"`.
- **Dependencies**: Compile-time selection with Go build tags.
- **Integration role**: Supplies platform constants consumed by `options.go` initialization.
- **Risks**: Path divergence from Linux/macOS/windows constants may affect cross-platform assumptions.
- **Study notes**: Verify runtime docs/tests distinguish BSD `graphroot` from Linux-style `/var/lib/...`.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/options_darwin.go`
- **Purpose**: Darwin default rootful storage paths.
- **Important symbols**: `defaultRunRoot="/run/containers/storage"`, `defaultGraphRoot="/var/lib/containers/storage"`.
- **Dependencies**: Platform-specific file selection by Go toolchain.
- **Integration role**: Constant provider for `StoreOptions` defaults on macOS builds.
- **Risks**: `/run` semantics can differ on macOS environments.
- **Study notes**: Confirm whether higher layers/documentation expect these Linux-like defaults on Darwin.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/options_linux.go`
- **Purpose**: Linux default rootful storage paths.
- **Important symbols**: `defaultRunRoot="/run/containers/storage"`, `defaultGraphRoot="/var/lib/containers/storage"`.
- **Dependencies**: Platform-specific compile unit.
- **Integration role**: Baseline for most container runtime deployments before config/env overrides.
- **Risks**: Assumes standard filesystem layout; containerized/nested contexts may override heavily.
- **Study notes**: Combine with `usePerUserStorage()` logic to understand rootless deviations.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/options_windows.go`
- **Purpose**: Windows build constants for default storage paths.
- **Important symbols**: same defaults as Linux (`/run/...`, `/var/lib/...`).
- **Dependencies**: Go platform file dispatch.
- **Integration role**: Lets shared loader compile on Windows without branching in `options.go`.
- **Risks**: Unix-style defaults may only be meaningful in compatibility layers; likely overridden in practice.
- **Study notes**: Check Windows-specific callers/tests for practical path translation expectations.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/storage_broken.conf`
- **Purpose**: Negative test fixture for TOML/config validation.
- **Important config**: Top-level unexpected `foo="bar"` before `[storage]`; `[storage.options]` contains `graphroot` (nonstandard placement relative to main schema).
- **Dependencies**: Used by parser tests around error handling/unknown keys.
- **Integration role**: Ensures malformed or schema-inconsistent configs are detected.
- **Risks**: If parser permissiveness changes, this fixture may stop failing and weaken validation tests.
- **Study notes**: Compare parser behavior with strict/lenient modes in `configfile` package.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/storage_test.conf`
- **Purpose**: Positive test fixture for variable expansion and storage option parsing.
- **Important config**:
  - `runroot="/run/$UID/containers/storage"`
  - `graphroot="$HOME/$UID/containers/storage"`
  - `rootless_storage_path="$HOME/$UID/rootless/storage"`
  - `[storage.options.overlay] mountopt="nodev"`
- **Dependencies**: `expandEnvPath()` behavior (`$UID`, env vars) and `LoadStoreOptions()` option assembly.
- **Integration role**: Validates env interpolation + overlay option propagation into graph driver options.
- **Risks**: Test outcomes depend on environment (`$HOME`) and passed rootless UID.
- **Study notes**: Useful for tracing precedence when both `rootless_storage_path` and `graphroot` are set.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/types/utils.go`
- **Purpose**: Path expansion helper used during config load.
- **Important symbols**: `expandEnvPath(path string, rootlessUID int)`.
- **Key behavior**:
  - Replaces `$UID` manually.
  - Expands env vars via `os.ExpandEnv`.
  - Attempts `filepath.EvalSymlinks`; on error falls back to `filepath.Clean`.
- **Dependencies**: `os`, `filepath`, `strconv`, `strings`.
- **Integration role**: Normalizes configured filesystem paths before storing in `StoreOptions`.
- **Risks**: Missing symlink targets silently degrade to cleaned literal path, which can hide misconfiguration.
- **Study notes**: Fallback behavior is intentional resilience; callers should not treat cleaned paths as proof path exists.

