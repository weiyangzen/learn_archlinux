# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/version/reconcile.go

Source group: `group-033256-9b88f8381d6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/version/conf.go`
- **Purpose:** Tiny adapter to decode `cniVersion` from raw network config JSON.
- **Important symbols/config:**
- `type ConfigDecoder struct{}`: stateless decoder type.
- `func (*ConfigDecoder) Decode(jsonBytes []byte) (string, error)`: delegates to `create.DecodeVersion`.
- **Dependencies:** `github.com/containernetworking/cni/pkg/types/create` (specifically version extraction logic).
- **Integration role:** Used where runtime needs config-declared CNI version before selecting result/parser behavior.
- **Risks:** No local validation or fallback behavior; all semantics/error quality depend on `create.DecodeVersion`.
- **Study notes:** This file is intentionally thin; real parsing rules live in `pkg/types/create`.

### `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/version/plugin.go`
- **Purpose:** Defines plugin version capability model, VERSION-response decoding, and version string comparison utilities.
- **Important symbols/config:**
- `type PluginInfo interface`: contract for supported versions + JSON encoding.
- `type pluginInfo struct { cniVersion, supportedVersions }`: on-wire JSON shape (`cniVersion`, `supportedVersions`).
- `PluginSupports(...)`: constructor; panics if called with zero versions.
- `PluginDecoder.Decode(...)`: validates VERSION response; special-case compatibility for `cniVersion=="0.2.0"` when `supportedVersions` missing.
- `ParseVersion`, `GreaterThanOrEqualTo`, `GreaterThan`: semantic-ish numeric compare for up to 3-part dot versions.
- **Dependencies:** Go stdlib (`encoding/json`, `fmt`, `io`, `strconv`, `strings`) plus `Current()` from same package.
- **Integration role:** Core of runtime-plugin version handshake and capability checks after invoking plugin `VERSION`.
- **Risks:**
- `PluginSupports` panic is a hard failure path for programmer misuse.
- `ParseVersion` accepts 1–3 parts but doesn’t enforce non-negative values or canonical formatting.
- Comparators are purely numeric tuple compares; no prerelease/build metadata handling.
- Legacy `0.2.0` fallback is intentionally permissive and could mask malformed old plugin responses.
- **Study notes:** `SupportedVersions()` is the main negotiation surface; `cniVersion` is presence-checked but compatibility logic relies on supported list.

### `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/version/reconcile.go`
- **Purpose:** Reconciles config version against plugin-supported versions; emits typed incompatibility error.
- **Important symbols/config:**
- `type ErrorIncompatible`: carries `Config` and `Supported` values; has `Details()` and `Error()`.
- `type Reconciler struct{}` with `Check` and `CheckRaw`.
- Matching rule is exact string equality only.
- **Dependencies:** `fmt` and `PluginInfo` from same package.
- **Integration role:** Final gate in version negotiation before plugin ADD/DEL/CHECK operations proceed.
- **Risks:**
- No semantic range/ordering logic; `"1.1"` vs `"1.1.0"` mismatch unless exact.
- Assumes caller provides normalized version strings and complete support list.
- **Study notes:** This is intentionally strict/simple; richer policies must occur before calling reconciler.

### `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/version/version.go`
- **Purpose:** Central version constants and helpers for supported-version sets plus result/prevResult parsing.
- **Important symbols/config:**
- `Current() -> "1.1.0"`: library’s implemented spec version.
- `var Legacy`, `var All`: predefined capability sets.
- `VersionsStartingFrom(min string)`: slices `All` from `min` onward; assumes `All` ordering.
- `NewResult(version, resultBytes)`: delegates result parsing to `create.Create`.
- `ParsePrevResult(conf *types.PluginConf)`: marshals raw prevResult, injects `CNIVersion` when missing, then parses into typed `PrevResult`.
- **Dependencies:** `encoding/json`, `fmt`, `github.com/containernetworking/cni/pkg/types`, `.../types/create`.
- **Integration role:** Shared utility layer used by runtimes/plugins to keep result parsing aligned with negotiated config version, especially for chaining via `prevResult`.
- **Risks:**
- `VersionsStartingFrom` panics indirectly if `min` not found (empty slice passed to `PluginSupports`).
- `Current`/`All` are hardcoded; vendored staleness can cause capability drift vs newer upstream CNI specs.
- `ParsePrevResult` mutates input `conf` (`RawPrevResult` cleared, `PrevResult` set), so callers must not rely on immutable behavior.
- **Study notes:** The `CNIVersion` injection is a key backward-compatibility bridge for pre-1.0 result payloads lacking explicit version metadata.

