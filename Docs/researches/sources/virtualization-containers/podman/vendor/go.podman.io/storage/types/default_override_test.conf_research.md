# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/default_override_test.conf

Source group: `group-035785-fc6d8c526c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/default_override_test.conf`
- **Purpose:** Test fixture for storage config parsing/override behavior, especially environment-expansion paths.
- **Important config:** `[storage]` with empty `driver`, explicit `graphroot`, and `rootless_storage_path`.
- **Integration role:** Consumed by tests around `LoadStoreOptions`/config parsing to verify precedence and path handling.
- **Risks:** Values are synthetic (`environment_override_*`) and not real paths; only suitable for parser/override tests.
- **Study notes:** Compare with `storage_test.conf` and logic in `options.go` where `graphroot` overrides `rootless_storage_path`.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/errors.go`
- **Purpose:** Central sentinel error definitions for storage layer/image/container operations.
- **Important symbols:** `Err*` vars such as `ErrImageUnknown`, `ErrLayerHasChildren`, `ErrStoreIsReadOnly`, integrity-related errors (`ErrLayerIncorrectContentDigest`, etc.).
- **Dependencies:** Go stdlib `errors`.
- **Integration role:** Shared contract across packages for `errors.Is` style checks and stable failure semantics.
- **Risks:** String messages are part of operator/debug UX; changing them can break tests or expectations if callers compare text.
- **Study notes:** Grouping reflects domains: identity conflicts, object-not-found, mutability constraints, and consistency/integrity checks.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/idmappings.go`
- **Purpose:** Defines user-namespace mapping options and parses UID/GID mapping inputs into `IDMappingOptions`.
- **Important symbols:** `AutoUserNsOptions`, `IDMappingOptions`, `ParseIDMapping(...)`.
- **Dependencies:** `go.podman.io/storage/pkg/idtools`, `os`, `fmt`.
- **Integration role:** Normalizes CLI/config-provided maps and subordinate ID files before store/layer/container setup.
- **Behavior highlights:** Mirrors UID/GID inputs when only one side is provided; rootless fallback maps current uid/gid to container ID 0 when no maps/subid files are set.
- **Risks:** Rootless fallback is minimal (`0:<host-id>:1`) and may surprise users expecting broader ranges; error text for GID parse wraps `UIDMapSlice` (likely minor message bug).
- **Study notes:** Host mapping flags flip to `false` only when resulting maps are non-empty.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/options.go`
- **Purpose:** Core loading/defaulting logic for storage `StoreOptions` from config files and environment.
- **Important symbols/config:**
  - `TomlConfig` (`[storage]` and `[storage.options]` mapping).
  - `StoreOptions` (runroot, graphroot, driver, driver options, ID maps, auto-userns, transient store).
  - `LoadStoreOptions`, `DefaultStoreOptions`, `LoadOptions`, `usePerUserStorage`.
  - Env vars: `CONTAINERS_STORAGE_CONF`, `STORAGE_DRIVER`, `STORAGE_OPTS`.
- **Dependencies:** `configfile.ParseTOML`, `cfg.GetGraphDriverOptions`, `homedir`, `unshare`, `idtools`, `logrus`, plus `expandEnvPath`.
- **Integration role:** Entry point for storage backend config resolution and precedence handling before `GetStore()`.
- **Precedence/flow notes:** defaults -> rootless defaults (if applicable) -> config fields -> env overrides; `graphroot` intentionally overrides `rootless_storage_path`; `overlay2` coerced to `overlay`.
- **Risks:** `DefaultStoreOptions()` caches via `sync.OnceValues`, so runtime env/config changes after first call are ignored; `STORAGE_OPTS` replaces computed options wholesale; `imagestore == graphroot` explicitly rejected.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/options_bsd.go`
- **Purpose:** OS-specific defaults for FreeBSD/NetBSD.
- **Important config:** `defaultRunRoot="/var/run/containers/storage"`, `defaultGraphRoot="/var/db/containers/storage"`.
- **Dependencies:** Build constraint `//go:build freebsd || netbsd`.
- **Integration role:** Supplies platform defaults consumed by `LoadStoreOptions`.
- **Risks:** Diverges from Linux path conventions (`/var/db` vs `/var/lib`), so cross-platform assumptions can fail.
- **Study notes:** Rootless paths are not defined here; they are computed in shared logic.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/options_darwin.go`
- **Purpose:** Darwin-specific default storage roots.
- **Important config:** `defaultRunRoot="/run/containers/storage"`, `defaultGraphRoot="/var/lib/containers/storage"`.
- **Integration role:** Same default constant injection pattern as other OS files.
- **Risks:** `/run` and `/var/lib` may not be naturally present/idiomatic on macOS, so practical usage depends on higher-level environment setup.
- **Study notes:** Rootless behavior still comes from shared `setDefaultRootlessStoreOptions`.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/options_linux.go`
- **Purpose:** Linux-specific default roots.
- **Important config:** `defaultRunRoot="/run/containers/storage"`, `defaultGraphRoot="/var/lib/containers/storage"`.
- **Integration role:** Baseline rootful defaults for dominant Podman deployment target.
- **Risks:** If distro policies relocate storage, config/env must override these defaults.
- **Study notes:** Most related logic/validation lives in `options.go`, not here.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/options_windows.go`
- **Purpose:** Windows-specific defaults file in Go build-selection model.
- **Important config:** Same literal defaults as Linux (`/run/...`, `/var/lib/...`).
- **Integration role:** Allows Windows build target to satisfy required constants.
- **Risks:** Paths are Unix-style; likely placeholder or compatibility artifact, potentially problematic if used directly on native Windows environments.
- **Study notes:** Validate how higher layers adapt or override on Windows before assuming these paths are active.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/storage_broken.conf`
- **Purpose:** Intentionally malformed/invalid test config fixture.
- **Important config detail:** Top-level `foo = "bar"` outside expected schema; also places `graphroot` under `[storage.options]` instead of `[storage]`.
- **Integration role:** Negative test input for config parser/validation error handling.
- **Risks:** Should never be used as real configuration.
- **Study notes:** Useful for verifying strictness of `configfile.ParseTOML` and schema mapping behavior.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/storage_test.conf`
- **Purpose:** Positive test fixture for storage configuration parsing, env expansion, and rootless-path precedence.
- **Important config:** `runroot` and `graphroot` include `$UID`/`$HOME`; defines `rootless_storage_path`; overlay `mountopt="nodev"`.
- **Integration role:** Exercises `expandEnvPath`, rootless handling, and driver option extraction in tests.
- **Risks:** Empty `driver` relies on auto-selection behavior; test expectations must account for environment-dependent expansion.
- **Study notes:** Compare against warning path in `options.go` when both `graphroot` and `rootless_storage_path` are set.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/types/utils.go`
- **Purpose:** Helper to expand config paths with env vars and normalize symlinks.
- **Important symbol:** `expandEnvPath(path string, rootlessUID int)`.
- **Dependencies:** `os.ExpandEnv`, `filepath.EvalSymlinks`, `filepath.Clean`, `strings`, `strconv`.
- **Integration role:** Used by `LoadStoreOptions` for `runroot`, `graphroot`, and `rootless_storage_path`.
- **Behavior notes:** Replaces `$UID` first, then expands env vars; if symlink evaluation fails, falls back to cleaned raw path.
- **Risks:** Fallback hides symlink-resolution failures (non-fatal by design), which can mask path issues during debugging.


