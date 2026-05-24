# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/default_override_test.conf

Source group: `group-028056-082692bf2a0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/default_override_test.conf`
- **Purpose:** Test fixture for storage config parsing/override behavior.
- **Important config:** `[storage]` with `graphroot="environment_override_graphroot"` and `rootless_storage_path="environment_override_rootless_storage_path"`, empty `driver`.
- **Dependencies:** Consumed by config parsing logic (`configfile.ParseTOML` via callers in `options.go` tests).
- **Integration role:** Verifies environment/config override precedence for path fields.
- **Risks:** Fixture semantics depend on parser behavior for empty driver and commented/unused keys.
- **Study notes:** Compare with `storage_test.conf` to understand precedence and rootless vs graphroot handling.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/errors.go`
- **Purpose:** Central typed sentinel errors for storage/image/layer/container lifecycle and integrity checks.
- **Important symbols:** `ErrContainerUnknown`, `ErrImageUnknown`, `ErrLayerUnknown`, `ErrStoreIsReadOnly`, `ErrInvalidMappings`, and data-integrity errors like `ErrLayerIncorrectContentDigest`.
- **Dependencies:** Go `errors` package only.
- **Integration role:** Shared contract for callers to detect failure categories via `errors.Is`.
- **Risks:** Sentinel proliferation can cause overlap/ambiguity in higher layers if wrapping is inconsistent.
- **Study notes:** Map which APIs return which sentinel errors; confirm callers use `errors.Is` not string matching.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/idmappings.go`
- **Purpose:** Defines user-namespace mapping options and parses CLI/config mapping inputs.
- **Important symbols/config:**
  - `AutoUserNsOptions`, `IDMappingOptions`
  - `ParseIDMapping(...)` merge logic for UID/GID slices, subuid/subgid maps, rootless defaults.
- **Dependencies:** `go.podman.io/storage/pkg/idtools`, `os`, `fmt`.
- **Integration role:** Produces normalized mapping options used when creating layers/containers with userns.
- **Risks:**
  - Subtle precedence/implicit mirroring between UID and GID settings.
  - Rootless fallback auto-injects single-ID map when no subuid/subgid present.
  - Minor error-message bug: GID parse error formats `UIDMapSlice` instead of `GIDMapSlice`.
- **Study notes:** Trace call sites to see when `HostUIDMapping/HostGIDMapping` remain true vs false.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/options.go`
- **Purpose:** Core storage option model + loader from `storage.conf` and env vars.
- **Important symbols/config:**
  - `TomlConfig`, `StoreOptions`, `LoadOptions`
  - `DefaultStoreOptions()` (cached via `sync.OnceValues`)
  - `LoadStoreOptions(...)` (re-parses every call)
  - Env vars: `CONTAINERS_STORAGE_CONF`, `STORAGE_DRIVER`, `STORAGE_OPTS`
  - Driver normalization: `overlay2 -> overlay`
- **Dependencies:** `configfile`, `cfg.OptionsConfig`, `homedir`, `idtools`, `unshare`, `logrus`, stdlib path/string/os/sync.
- **Integration role:** Canonical entry point for deriving runtime storage paths/driver/options across rootful/rootless contexts.
- **Risks:**
  - Cached defaults may hide runtime env/config changes after first call.
  - Precedence complexity (rootless path vs graphroot vs env overrides) can surprise operators.
  - Hard failure if `runroot`/`graphroot` empty or `imagestore == graphroot`.
- **Study notes:** Document exact precedence chain; rootless behavior depends on `unshare.IsRootless()` and `GetRootlessUID()!=0`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/options_bsd.go`
- **Purpose:** BSD-specific default storage paths.
- **Important symbols:** `defaultRunRoot="/var/run/containers/storage"`, `defaultGraphRoot="/var/db/containers/storage"`.
- **Dependencies:** None.
- **Integration role:** Platform constants consumed by `LoadStoreOptions` initialization.
- **Risks:** Path assumptions depend on BSD filesystem conventions/permissions.
- **Study notes:** Build-tag constrained to `freebsd || netbsd`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/options_darwin.go`
- **Purpose:** Darwin default path constants.
- **Important symbols:** `defaultRunRoot="/run/containers/storage"`, `defaultGraphRoot="/var/lib/containers/storage"`.
- **Dependencies:** None.
- **Integration role:** Supplies GOOS-specific defaults.
- **Risks:** `/run` may not be standard on macOS; likely mostly for compatibility/testing layers around remote/containerized flows.
- **Study notes:** Validate practical use on native Darwin vs Linux VM-backed workflows.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/options_linux.go`
- **Purpose:** Linux default storage path constants.
- **Important symbols:** `defaultRunRoot="/run/containers/storage"`, `defaultGraphRoot="/var/lib/containers/storage"`.
- **Dependencies:** None.
- **Integration role:** Baseline rootful defaults on Linux.
- **Risks:** Requires expected permissions/SELinux context in deployment.
- **Study notes:** Compare with rootless override logic in `setDefaultRootlessStoreOptions`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/options_windows.go`
- **Purpose:** Windows-target constants for defaults.
- **Important symbols:** same `/run` and `/var/lib` paths as Linux.
- **Dependencies:** None.
- **Integration role:** GOOS-specific compile unit; may be placeholder/compat path.
- **Risks:** Unix-style paths on Windows suggest limited native use or compatibility shim reliance.
- **Study notes:** Confirm whether this package is exercised in real Windows-native container storage flows.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/storage_broken.conf`
- **Purpose:** Negative test fixture for config parsing/validation.
- **Important config:** Invalid top-level key `foo="bar"`; `graphroot` placed under `[storage.options]` (likely wrong location for current schema).
- **Dependencies:** Test harness expecting parse/load failure.
- **Integration role:** Ensures loader rejects malformed/unsupported layout.
- **Risks:** If parser becomes lenient, this test may stop catching regressions.
- **Study notes:** Cross-check expected failure mode/error text in tests.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/storage_test.conf`
- **Purpose:** Positive test fixture with env-expanded paths and overlay option.
- **Important config:**
  - `runroot="/run/$UID/containers/storage"`
  - `graphroot="$HOME/$UID/containers/storage"`
  - `rootless_storage_path="$HOME/$UID/rootless/storage"`
  - `[storage.options.overlay] mountopt="nodev"`
- **Dependencies:** `expandEnvPath` behavior (`$UID`, `$HOME`) and config parser.
- **Integration role:** Exercises env substitution + rootless/graphroot precedence.
- **Risks:** Depends on test environment vars/home setup; brittle if parser schema changes.
- **Study notes:** Use with `default_override_test.conf` to infer override rules.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/types/utils.go`
- **Purpose:** Path expansion helper for config values.
- **Important symbols:** `expandEnvPath(path, rootlessUID)`:
  - replaces `$UID`
  - applies `os.ExpandEnv`
  - resolves symlinks via `filepath.EvalSymlinks`, falls back to `filepath.Clean`
- **Dependencies:** `os`, `filepath`, `strconv`, `strings`.
- **Integration role:** Used by `LoadStoreOptions` to normalize `runroot`, `graphroot`, `rootless_storage_path`.
- **Risks:** Missing symlink target is silently tolerated (cleaned path returned), which may defer failures to later filesystem operations.
- **Study notes:** Good place to inspect when debugging path resolution mismatches across environments.

