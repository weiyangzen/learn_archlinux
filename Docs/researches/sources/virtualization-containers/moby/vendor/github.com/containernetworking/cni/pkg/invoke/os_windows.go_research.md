# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/pkg/invoke/os_windows.go

Source group: `group-033248-a56e2d28f6d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `args.go`
- **Purpose**: Defines how CNI invocation environment variables are constructed (`CNIArgs`), either by inheriting process env as-is or by building/overriding CNI-specific keys.
- **Important symbols/config**:
  - `type CNIArgs { AsEnv() []string }`: abstraction used by exec paths.
  - `ArgsFromEnv()` / `inherited.AsEnv() -> nil`: signals `os/exec` to inherit current env unchanged.
  - `Args` struct: source of `CNI_COMMAND`, `CNI_CONTAINERID`, `CNI_NETNS`, `CNI_ARGS`, `CNI_IFNAME`, `CNI_PATH`.
  - `DelegateArgs` struct: minimal override for delegation (`CNI_COMMAND` only).
  - `stringify(pluginArgs)` formats key/value pairs as `k=v;k2=v2`.
  - `dedupEnv()` keeps last value per env key.
- **Dependencies**: `os.Environ`, `strings`, `fmt`.
- **Integration role**: Central env-builder used by plugin execution and delegation helpers to ensure expected CNI env keys are set.
- **Risks**:
  - `dedupEnv` uses a map; output env order is nondeterministic (usually fine, but can complicate debugging/repro).
  - `stringify` has no escaping for `=`/`;` in values.
  - Non-`key=value` env entries are preserved, which may carry malformed env through.
- **Study notes**: Verify CNI spec expectations for `CNI_ARGS` encoding and whether deterministic env ordering matters for tests.

## `delegate.go`
- **Purpose**: Implements helper entrypoints to call another CNI plugin for delegated actions (`ADD`, `CHECK`, `DEL`, `STATUS`, `GC`).
- **Important symbols/config**:
  - `delegateCommon`: resolves plugin path from `CNI_PATH` and normalizes `exec` (fallback to `defaultExec`).
  - `DelegateAdd` uses `ExecPluginWithResult`; other verbs use no-result path.
  - `delegateArgs(action)` creates `DelegateArgs` with overridden `CNI_COMMAND`.
- **Dependencies**: `context`, `os.Getenv("CNI_PATH")`, `filepath.SplitList`, `types.Result`, local exec helpers.
- **Integration role**: Bridge for plugin chaining/delegation while preserving caller env and overriding only command verb.
- **Risks**:
  - Hard dependency on `CNI_PATH`; empty/misconfigured value causes resolution failure.
  - Delegation only overrides `CNI_COMMAND`; inherited env may include stale/undesired CNI fields.
- **Study notes**: Check callers to confirm which env keys are expected to be inherited vs explicitly overridden during chained plugin flows.

## `exec.go`
- **Purpose**: Core orchestration for executing a plugin and decoding/normalizing results and version information.
- **Important symbols/config**:
  - `Exec` interface: `ExecPlugin`, `FindInPath`, `Decode` for testability and pluggable execution.
  - `ExecPluginWithResult` / `ExecPluginWithoutResult`: main execution APIs.
  - `fixupResultVersion`: if plugin output lacks `cniVersion`, inject config version for compatibility (issue #895 behavior).
  - `GetVersionInfo`: probes `CNI_COMMAND=VERSION`; falls back to `0.1.0` on legacy “unknown CNI_COMMAND: VERSION”.
  - `DefaultExec` wraps `RawExec` + `version.PluginDecoder`.
- **Dependencies**: `context`, `encoding/json`, `types`, `types/create`, `version`, `os`.
- **Integration role**: Primary invoke layer used by higher-level code to run binaries and obtain typed CNI results.
- **Risks**:
  - Legacy detection by exact error string match in `GetVersionInfo` is brittle.
  - `fixupResultVersion` treats `null` output as empty map and injects version; may hide plugin misbehavior.
- **Study notes**: Cross-check with CNI spec/version negotiation rules and upstream issue history around empty result versions.

## `find.go`
- **Purpose**: Resolves plugin binary path by searching configured directories and platform-specific executable suffixes.
- **Important symbols/config**:
  - `FindInPath(plugin, paths)` validates plugin name and searches `path/plugin + extension`.
  - Rejects plugin names containing path separators.
  - Uses `ExecutableFileExtensions` from OS-specific files.
- **Dependencies**: `os`, `filepath`, `strings`, `fmt`.
- **Integration role**: Used by `RawExec`/delegation to locate executable plugin files.
- **Risks**:
  - Checks regular file via `os.Stat` but not executable permission bits; run may fail later.
  - Error message prints full path list; useful for debug but could leak environment details in logs.
- **Study notes**: Compare with upstream/runtime expectations for executable checks across Unix/Windows.

## `os_unix.go`
- **Purpose**: Unix build-target config for valid plugin executable suffixes.
- **Important symbols/config**:
  - Build tags restrict file to Unix-like OSes.
  - `ExecutableFileExtensions = []string{""}`.
- **Dependencies**: none beyond build constraints.
- **Integration role**: Supplies suffix list consumed by `FindInPath`.
- **Risks**: No extension probing beyond bare filename; relies on plugin naming conventions.
- **Study notes**: Confirm whether any Unix deployments use extensioned plugin names and if that matters.

## `os_windows.go`
- **Purpose**: Windows-specific executable suffix configuration.
- **Important symbols/config**:
  - `ExecutableFileExtensions = []string{".exe", ""}`.
- **Dependencies**: none.
- **Integration role**: Lets `FindInPath` resolve Windows plugin binaries with or without `.exe`.
- **Risks**: Ordering prefers `.exe`; acceptable, but may select unintended file if both exist.
- **Study notes**: Check Windows packaging conventions for CNI plugin naming conflicts.

## `raw_exec.go`
- **Purpose**: Low-level process execution for plugins, including stdin/stdout/stderr wiring, retry logic, and error shaping.
- **Important symbols/config**:
  - `RawExec.ExecPlugin`: runs plugin with `exec.CommandContext`, passes env/stdin, captures stdout/stderr.
  - Retries up to 5 times on `"text file busy"` with 1s delay.
  - `pluginErr`: converts failure output into `types.Error` (prefers JSON on stdout, otherwise stderr/fallback text).
  - `RawExec.FindInPath` delegates to package `FindInPath`.
- **Dependencies**: `os/exec`, `context`, `bytes`, `io`, `time`, `strings`, `encoding/json`, `types`.
- **Integration role**: Concrete executor used by `DefaultExec`; foundation for all plugin process invocation.
- **Risks**:
  - **High**: retry loop can exit after repeated `"text file busy"` without returning an error (returns `stdout, nil` even if all attempts failed).
  - String-match retry condition is fragile/localized; not errno-based.
  - JSON error parsing assumes plugin writes diagnostic JSON to stdout on failure; mixed-output plugins may produce weak diagnostics.
- **Study notes**: Inspect upstream/forks for fixes to the retry-loop success-path bug; add tests for persistent busy-file failures and mixed stdout/stderr error cases.

