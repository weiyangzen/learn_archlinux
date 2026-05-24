# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/configfile/path_freebsd.go

Source group: `group-037569-e442ee8682fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/configfile/doc.go`
- **Purpose**: Package-level contract: `configfile` is an internal utility for parsing Podman/container config files (`containers.conf`, `storage.conf`, `registries.conf`), with explicitly unstable API.
- **Important symbols/config**: `package configfile` plus warning that external consumers are not supported.
- **Dependencies**: None in this file.
- **Integration role**: Sets expectation for vendored usage inside the storage stack, not a public SDK boundary.
- **Risks**: Downstream code treating this as stable may break on vendor updates.
- **Study notes**: Treat behavior as implementation detail; verify call sites on upgrades rather than relying on semantic-version guarantees.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/configfile/parse.go`
- **Purpose**: Core config discovery/loading pipeline; computes search paths, reads main + drop-in + module + env override files in priority order, and TOML-decodes into structs.
- **Important symbols/config**:
  - `File`: primary options struct (name/extension/env vars/custom paths/root prefix/feature toggles/user id/modules/error behavior).
  - `SearchPaths`: computed lookup plan (`MainFiles`, `DropInDirectories`, `ModuleDirectories`, `ExtraOverrideFile`).
  - `Read(conf *File) iter.Seq2[*Item,error]`: iterator yielding open file readers in merge order.
  - `ParseTOML(configStruct, conf)`: merges decoded TOML across yielded files.
  - `ErrConfigFileNotFound`, `getSearchPaths`, `getDropInPaths*`, `readDropInsFromPaths`, `resolveModule`.
- **Dependencies**:
  - Stdlib: `os`, `fs`, `filepath`, `errors`, `slices`, `maps`, `iter`, etc.
  - External: `github.com/BurntSushi/toml`, `github.com/sirupsen/logrus`.
- **Integration role**:
  - Encodes Podman-style precedence: user/admin/system main files, drop-ins with filename shadowing, optional module resolution, final `_OVERRIDE` file.
  - Supports distro/runtime overrides via linker-injected `systemConfigPath`/`adminOverrideConfigPath`.
- **Risks**:
  - Config source complexity can hide precedence bugs (env main file disables normal drop-ins but still allows modules and `_OVERRIDE`).
  - `conf.Modules` is mutated to resolved absolute paths (side effect).
  - Error semantics vary by source type (`ENOENT` ignored in some paths, fatal in explicit/custom/override cases).
  - Merge behavior depends on target struct and TOML decoding; unknown keys only logged at debug.
- **Study notes**:
  - Track exact load order when debugging effective config.
  - Validate caller expectations around `DoNotLoadMainFiles/DropInFiles`, `ErrorIfNotFound`, and rootless/rootful UID behavior.
  - `readDropInsFromPaths` uses reverse directory traversal + per-filename map to implement priority shadowing.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/configfile/path.go`
- **Purpose**: Non-Windows, non-FreeBSD defaults for system/admin config roots.
- **Important symbols/config**:
  - `builtinSystemConfigPath = "/usr/share/containers"`
  - `builtinAdminOverrideConfigPath = "/etc/containers"`
  - `getAdminOverrideConfigPath()`
- **Dependencies**: None.
- **Integration role**: Supplies platform-specific constants used by `parse.go` path discovery.
- **Risks**: Build-tag-specific behavior; wrong target build can change lookup roots.
- **Study notes**: These are defaults and may be replaced via linker flags in `parse.go` variable docs.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/configfile/path_freebsd.go`
- **Purpose**: FreeBSD-specific default path roots.
- **Important symbols/config**:
  - `builtinSystemConfigPath = "/usr/local/share/containers"`
  - `builtinAdminOverrideConfigPath = "/usr/local/etc/containers"`
- **Dependencies**: Uses `_configPathName` constant from `parse.go`.
- **Integration role**: Aligns config lookup with FreeBSD filesystem conventions.
- **Risks**: Subtle cross-platform differences in expected file locations.
- **Study notes**: Confirms portability strategy relies on build tags + shared path-name constant.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/configfile/path_unix.go`
- **Purpose**: Unix user-level config path resolution.
- **Important symbols/config**:
  - `UserConfigPath()`: `$XDG_CONFIG_HOME/containers` else `$HOME/.config/containers`.
- **Dependencies**: `os`, `filepath`, `go.podman.io/storage/pkg/unshare` (`HomeDir()`).
- **Integration role**: Feeds user-priority main/drop-in/module paths for rootless/rootful configs.
- **Risks**: Fails if home resolution fails; environment-dependent behavior can differ across runtimes.
- **Study notes**: `RootForImplicitAbsolutePaths` in `File` does not rewrite env-derived `$XDG_CONFIG_HOME`/home results.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/configfile/path_windows.go`
- **Purpose**: Windows-specific system/admin/user config path behavior.
- **Important symbols/config**:
  - `builtinSystemConfigPath = ""` (no `/usr` equivalent).
  - `getAdminOverrideConfigPath()` from `%ProgramData%\containers`.
  - `UserConfigPath()` from `%APPDATA%\containers`, empty if unset.
- **Dependencies**: `os`, `filepath`.
- **Integration role**: Prevents Unix path assumptions and supports Windows env-driven locations.
- **Risks**: Empty env vars produce no lookup path; can silently reduce config sources.
- **Study notes**: Pairs with UID handling in drop-in logic (`uid < 0` special case) to avoid rootful/rootless split on Windows.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/configfile/slice.go`
- **Purpose**: Custom TOML type for string arrays with inline attributes, primarily `append=true` merge semantics.
- **Important symbols/config**:
  - `type Slice` with `Values []string` and `Attributes.Append *bool`.
  - `UnmarshalTOML(data any)`: accepts mixed TOML array of strings and attribute map.
  - `MarshalTOML()`: writes back mixed array including optional attributes map.
  - `Get`, `Set`, `NewSlice`.
- **Dependencies**: `github.com/BurntSushi/toml`, `bytes`, `fmt`.
- **Integration role**: Enables layered config merging where later files can append rather than overwrite list values.
- **Risks**:
  - Strict parser: unsupported item types/keys hard-fail.
  - Attribute map is unconstrained beyond known keys; malformed values error out.
  - Marshal/unmarshal representation is non-standard enough to surprise generic TOML tooling.
- **Study notes**: Merge rule is explicit: append only when `append` key is present and true; otherwise replacement semantics apply.

