# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/version/reconcile.go

Source group: `group-028811-0db8b8a4f835`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/version/conf.go`
- **Purpose:** Minimal adapter for extracting `cniVersion` from CNI network config JSON.
- **Important symbols/configuration:**
  - `type ConfigDecoder struct{}`
  - `(*ConfigDecoder).Decode(jsonBytes []byte) (string, error)` delegates to `create.DecodeVersion`.
- **Dependencies:** `github.com/containernetworking/cni/pkg/types/create` (`DecodeVersion`).
- **Integration role:** Used where runtime needs config-declared CNI version before choosing parsing/compatibility behavior.
- **Risks:** No local validation logic; correctness/error semantics fully depend on `create.DecodeVersion`.
- **Study notes:** This file is intentionally thin; real parsing/version field rules live in `pkg/types/create`.

### `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/version/plugin.go`
- **Purpose:** Defines plugin version capability model, JSON encode/decode for VERSION responses, and version string comparison helpers.
- **Important symbols/configuration:**
  - `PluginInfo` interface: `SupportedVersions()` and `Encode(io.Writer)`.
  - `pluginInfo` JSON shape: `cniVersion`, `supportedVersions`.
  - `PluginSupports(...)` constructs capability set and sets `cniVersion` to `Current()`, panics if empty input.
  - `PluginDecoder.Decode(...)` validates VERSION payload; special-case fallback for `cniVersion=="0.2.0"` with missing `supportedVersions`.
  - `ParseVersion`, `GreaterThanOrEqualTo`, `GreaterThan` implement numeric major/minor/micro compare.
- **Dependencies:** `encoding/json`, `fmt`, `io`, `strconv`, `strings`; internal `Current()` from same package.
- **Integration role:** Core handshake utility between CNI runtime and plugins for advertised compatibility and version gating.
- **Risks:**
  - `PluginSupports` panic on empty input is a hard failure path (programmer error contract).
  - `ParseVersion` accepts partial versions (`"1"`, `"1.2"`) by zero-filling; callers must understand this normalization.
  - No semver prerelease/build metadata support; strictly dotted numeric parts (max 3).
- **Study notes:** The `0.2.0` compatibility exception is historically significant and can affect debugging legacy plugin behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/version/reconcile.go`
- **Purpose:** Version compatibility check between config version and plugin-supported versions.
- **Important symbols/configuration:**
  - `ErrorIncompatible` with `Config` and `Supported`; methods `Details()` and `Error()`.
  - `Reconciler.Check(configVersion, pluginInfo)` and `CheckRaw(configVersion, supportedVersions)`.
  - Matching policy is exact string equality only.
- **Dependencies:** `fmt`; `PluginInfo` from package.
- **Integration role:** Runtime validation point before invoking plugin operations that require version agreement.
- **Risks:**
  - No range/ordering logic; `"1.1"` vs `"1.1.0"` would be incompatible if strings differ.
  - Duplicates or unsorted `supportedVersions` are not normalized.
- **Study notes:** This reconciler intentionally ignores `GreaterThan*` helpers; compatibility is declarative, not inferred.

### `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/version/version.go`
- **Purpose:** Central version constants and helpers for result parsing/conversion across CNI versions.
- **Important symbols/configuration:**
  - `Current() string` returns `"1.1.0"`.
  - Capability presets:
    - `Legacy = PluginSupports("0.1.0", "0.2.0")`
    - `All = PluginSupports("0.1.0", "0.2.0", "0.3.0", "0.3.1", "0.4.0", "1.0.0", "1.1.0")`
  - `VersionsStartingFrom(min)` slices `All` from first match onward (assumes `All` ordering).
  - `NewResult(version, resultBytes)` delegates to `create.Create`.
  - `ParsePrevResult(conf *types.PluginConf)`:
    - injects `CNIVersion` into `RawPrevResult` if absent/empty (pre-1.0 compatibility),
    - marshals then parses via `create.Create`,
    - clears `RawPrevResult` and sets typed `PrevResult`.
- **Dependencies:** `encoding/json`, `fmt`, `github.com/containernetworking/cni/pkg/types`, `.../types/create`.
- **Integration role:** Bridges raw plugin result payloads to typed CNI results and normalizes cross-version `prevResult` handling in chaining flows.
- **Risks:**
  - `VersionsStartingFrom` panics indirectly if `min` not found (`PluginSupports(out...)` with empty `out`).
  - `All` must stay correctly ordered; comment explicitly says logic “cheats” on ordering assumption.
  - Mutates `conf.RawPrevResult` map (`CNIVersion` injection), which may surprise shared-reference callers.
- **Study notes:** `ParsePrevResult` is a key compatibility shim for older result schemas and is likely critical in multi-plugin chains.

