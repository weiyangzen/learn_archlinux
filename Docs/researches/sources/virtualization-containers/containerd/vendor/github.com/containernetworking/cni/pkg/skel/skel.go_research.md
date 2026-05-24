# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/skel/skel.go

Source group: `group-028803-fce5141c2708`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/pkg/skel/skel.go`

**Purpose**
- Provides the CNI plugin “skeleton” entrypoint logic: parse env/stdin inputs, validate required protocol fields, gate command execution by CNI version compatibility, and normalize error handling/output.
- Lets plugin authors focus on command handlers (`Add/Del/Check/GC/Status`) while this layer enforces protocol behavior.

**Important symbols / configuration**
- `CmdArgs`: canonical request object built from env + stdin (`ContainerID`, `Netns`, `IfName`, `Args`, `Path`, `NetnsOverride`, `StdinData`).
- `dispatcher`: injectable runtime I/O/env/version helpers (`Getenv`, `Stdin`, `Stdout`, `Stderr`, `ConfVersionDecoder`, `VersionReconciler`) enabling testability.
- `getCmdArgsFromEnv()`:
  - Reads/validates `CNI_COMMAND`, `CNI_CONTAINERID`, `CNI_NETNS`, `CNI_IFNAME`, `CNI_ARGS`, `CNI_PATH`, `CNI_NETNS_OVERRIDE`.
  - Enforces per-command required env vars via `reqForCmdEntry`.
  - Reads stdin; for non-`VERSION`, validates minimal config (`name` exists and passes `ValidateNetworkName`).
- `pluginMain()` command switch:
  - `ADD`/`DEL`: version reconcile + callback, then netns self-check (`ns.CheckNetNS`) unless override (`TRUE`/`1`).
  - `CHECK`: allowed only when config version >= `0.4.0`, and plugin-supported version is compatible.
  - `GC`/`STATUS`: allowed only when config version >= `1.1.0`, then compatible plugin version check.
  - `VERSION`: prints plugin version info to stdout.
- Public APIs:
  - Modern: `PluginMainFuncsWithError`, `PluginMainFuncs`.
  - Deprecated compatibility: `PluginMainWithError`, `PluginMain`.

**Dependencies**
- CNI packages:
  - `pkg/types` for structured CNI error codes/JSON output.
  - `pkg/version` for config decode + compatibility checks.
  - `pkg/utils` for container/interface/network name validation.
  - `pkg/ns` for namespace safety check.
- Stdlib: `encoding/json`, `io`, `os`, `log`, etc.

**Integration role**
- Acts as the contract boundary between CNI runtime (containerd/kubelet invoking plugin) and plugin implementation code.
- Ensures plugin handlers are called only after protocol and version checks, reducing duplicated validation across plugins.
- Centralizes spec-compliant failure behavior (`types.Error` JSON + exit path in `PluginMainFuncs`/`PluginMain`).

**Risks / edge cases**
- `CNI_NETNS_OVERRIDE` bypasses netns safety check; misuse can weaken isolation safeguards.
- Version logic is strict; misdeclared `versionInfo` or config version can block valid operations (`CHECK/GC/STATUS` especially).
- `validateConfig` only checks `name`; deeper config schema errors are deferred to plugin-specific logic.
- Error text contains typo (`"unmarshall"`), harmless but indicates legacy code quality roughness.
- `VERSION` explicitly ignores stdin (sets empty reader), which is correct for protocol but can surprise wrappers expecting stdin pass-through.

**Study notes**
- This file is foundational for understanding CNI plugin lifecycle behavior in vendored containerd context.
- Best reading order: `CmdArgs` -> `getCmdArgsFromEnv` -> `checkVersionAndCall` -> `pluginMain` -> exported wrappers.
- When debugging plugin invocation failures, map failures to `types.Error` codes here first (env missing, decode/version mismatch, invalid netns) before inspecting plugin handler internals.

