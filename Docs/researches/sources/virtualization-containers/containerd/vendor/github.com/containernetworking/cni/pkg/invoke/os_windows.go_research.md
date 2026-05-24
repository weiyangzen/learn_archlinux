# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/invoke/os_windows.go

Source group: `group-028801-1e15588b5f9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/invoke/args.go`
- **Purpose**: Defines environment argument models (`CNIArgs`) used when invoking CNI plugins, including full explicit args (`Args`), inherited-only args (`ArgsFromEnv`), and delegation override args (`DelegateArgs`).
- **Important symbols/config**:
  - `CNIArgs.AsEnv() []string`: central contract for env construction.
  - `Args` fields map directly to standard CNI env vars (`CNI_COMMAND`, `CNI_CONTAINERID`, `CNI_NETNS`, `CNI_ARGS`, `CNI_IFNAME`, `CNI_PATH`).
  - `stringify([][2]string)`: encodes plugin args as `k=v;k2=v2`.
  - `dedupEnv`: removes duplicate env keys, keeping later values.
- **Dependencies**: `os.Environ`, `strings`, `fmt`; no external package deps beyond stdlib.
- **Integration role**: Feeds env into `ExecPluginWithResult` / `ExecPluginWithoutResult`; delegation paths rely on `DelegateArgs` to override only `CNI_COMMAND` while inheriting the caller’s env.
- **Risks/edge cases**:
  - `dedupEnv` rebuilds env from a Go map, so output order is non-deterministic (usually fine for env semantics, but can affect tests/log reproducibility).
  - Non-`key=value` entries are preserved, but keyed entries get normalized; unusual env formatting may behave unexpectedly.
  - `PluginArgsStr` bypasses structured `PluginArgs`; malformed manual strings are not validated here.
- **Study notes**: This file is the env-shaping layer; CNI behavior differences often come from what env is passed, not from JSON stdin.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/invoke/delegate.go`
- **Purpose**: Helper wrappers for invoking a “delegate” CNI plugin with specific action verbs (`ADD`, `CHECK`, `DEL`, `STATUS`, `GC`).
- **Important symbols/config**:
  - `delegateCommon`: resolves plugin path from `CNI_PATH` and selects default executor.
  - `DelegateAdd`, `DelegateCheck`, `DelegateDel`, `DelegateStatus`, `DelegateGC`: verb-specific entrypoints.
  - `delegateArgs(action)`: creates `DelegateArgs` that override `CNI_COMMAND`.
- **Dependencies**: `context`, `os.Getenv("CNI_PATH")`, `filepath.SplitList`, `types.Result`, and local invoke exec functions.
- **Integration role**: Bridges higher-level callers to plugin chaining/delegation while preserving inherited environment and forcing current verb.
- **Risks/edge cases**:
  - Hard dependency on `CNI_PATH`; missing/misconfigured env breaks delegation.
  - Delegation intentionally reuses process env, so unexpected ambient env values may leak into delegated plugin runs.
- **Study notes**: `DelegateAdd` is the only delegate API expecting a result; all others are no-result calls.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/invoke/exec.go`
- **Purpose**: Core plugin execution orchestration and result decoding/version handling abstraction.
- **Important symbols/config**:
  - `Exec` interface: `ExecPlugin`, `FindInPath`, `Decode`; key test seam.
  - `ExecPluginWithResult` / `ExecPluginWithoutResult`: top-level invocation helpers.
  - `fixupResultVersion`: enforces/repairs `cniVersion` in plugin output using netconf version when absent/empty.
  - `GetVersionInfo`: probes plugin VERSION support; falls back to `"0.1.0"` for old plugins.
  - `DefaultExec` + `defaultExec`: production executor (`RawExec` + `PluginDecoder`).
- **Dependencies**: CNI `types`, `types/create`, `version`; stdlib `context`, `encoding/json`, `fmt`, `os`.
- **Integration role**: Main contract boundary between callers and plugin binaries; ensures compatibility across CNI version quirks.
- **Risks/edge cases**:
  - `GetVersionInfo` uses string match `err.Error() == "unknown CNI_COMMAND: VERSION"`; brittle if plugin wording differs.
  - `fixupResultVersion` assumes JSON object-like output (handles `null`, but non-object malformed outputs fail).
- **Study notes**: Backward-compat behavior for missing result version is explicit and tied to historical CNI issue #895.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/invoke/find.go`
- **Purpose**: Locates plugin executable path from configured search directories.
- **Important symbols/config**:
  - `FindInPath(plugin, paths)`: validates plugin name and iterates `paths × ExecutableFileExtensions`.
  - Rejects plugin names containing path separator (prevents direct path injection).
- **Dependencies**: `os.Stat`, `filepath.Join`, `ExecutableFileExtensions` (OS-specific var).
- **Integration role**: Shared path resolution used by raw/default exec and delegate flow.
- **Risks/edge cases**:
  - Checks regular-file existence but not executable permission explicitly; execution failure may occur later.
  - First match wins; path ordering in `CNI_PATH` is security/behavior-critical.
- **Study notes**: Error messages are explicit enough for diagnostics (`no plugin name`, `no paths`, not found).

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/invoke/os_unix.go`
- **Purpose**: Unix build-specific executable suffix policy.
- **Important symbols/config**:
  - Build tags cover major Unix-like OSes.
  - `ExecutableFileExtensions = []string{""}`.
- **Dependencies**: Compile-time selection only.
- **Integration role**: Makes `FindInPath` try bare plugin names only on Unix.
- **Risks/edge cases**: None significant; relies on Unix executable conventions.
- **Study notes**: Keep in sync with OS-specific launch behavior if new platforms are added.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/invoke/os_windows.go`
- **Purpose**: Windows executable suffix policy.
- **Important symbols/config**:
  - `ExecutableFileExtensions = []string{".exe", ""}` (tries `.exe` first, then bare).
- **Dependencies**: Compile-time platform split.
- **Integration role**: Enables Windows plugin discovery compatibility.
- **Risks/edge cases**:
  - Allowing `""` fallback can pick oddly named files if present; path hygiene matters.
- **Study notes**: Ordering implies preferred `.exe` resolution but keeps legacy flexibility.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/invoke/raw_exec.go`
- **Purpose**: Concrete process execution for CNI plugins (`exec.CommandContext`) plus error shaping.
- **Important symbols/config**:
  - `RawExec.ExecPlugin`: wires stdin/env/stdout/stderr, retries on `"text file busy"` up to 5 times with 1s sleeps.
  - `pluginErr`: converts failure output into `types.Error`, preferring JSON from stdout, then stderr/plain fallback.
  - `RawExec.FindInPath`: delegates to shared `FindInPath`.
- **Dependencies**: `os/exec`, `context`, `bytes`, `time`, `encoding/json`, CNI `types`.
- **Integration role**: Runtime backend used by `DefaultExec`; all high-level invoke paths eventually land here unless tests inject custom `Exec`.
- **Risks/edge cases**:
  - Retry detection is substring-based on error text (`"text file busy"`), platform/locale dependent.
  - If plugin writes partial/non-JSON to stdout on error, diagnostic parsing degrades to generic message.
  - `stderr` is mirrored to configured writer only on success path after run loop.
- **Study notes**: Error contract assumes CNI plugins emit structured errors on stdout; debugging failures often requires checking both stdout and stderr paths.

