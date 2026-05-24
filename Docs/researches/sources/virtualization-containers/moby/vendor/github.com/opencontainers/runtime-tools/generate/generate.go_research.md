# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/generate.go

Source group: `group-033868-ddaee5a36b2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/config.go`

- **Purpose:** Internal lazy-initialization helpers for `Generator`, ensuring `g.Config` and deep nested OCI fields/maps exist before setters mutate them.
- **Important symbols/configuration:** `initConfig*` family (`initConfig`, `initConfigProcess`, `initConfigLinuxResourcesBlockIO`, `InitConfigLinuxResourcesCPU`, `initConfigWindowsResourcesMemory`, `initConfigVM`, etc.) creates concrete `rspec` structs or maps on demand.
- **Dependencies:** Only `github.com/opencontainers/runtime-spec/specs-go` (`rspec`) types.
- **Integration role:** Foundational guard layer used by `generate.go` setter APIs so callers can mutate config without manual nil checks.
- **Risks:** Inconsistent export visibility (`InitConfigLinuxResourcesCPU` is public while peers are private) suggests API surface leakage; all helpers mutate shared state directly with no concurrency protection.
- **Study notes:** This file defines object graph construction policy (what gets allocated, and when). It is the first place to inspect when a setter unexpectedly creates sections in output JSON.

## `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-tools/generate/generate.go`

- **Purpose:** Main OCI spec builder/editor API: create defaults per OS, load/save templates, and provide many fine-grained mutators for process, mounts, namespaces, resources, hooks, seccomp, capabilities, Solaris/Windows/VM fields.
- **Important symbols/configuration:**  
  `Generator{Config, HostSpecific, envMap}`; `ExportOptions{Seccomp}`; `New/NewFromSpec/NewFromFile/NewFromTemplate`; `Save/SaveToFile`; `SetupPrivileged`; capability add/drop methods; namespace mapping via `mapStrToNamespace`; cgroup/resource setters; seccomp setters/removers; constants `Namespaces` and `UnlimitedPidsLimit`.
- **Dependencies:**  
  `rspec` (OCI schema), `github.com/moby/sys/capability` (host/known caps), runtime-tools `seccomp` parser helpers, runtime-tools capability validation (`validate/capabilities`), stdlib `encoding/json`, `io`, `os`, `strings`, `slices`, `fmt`.
- **Integration role:** This is the high-level mutation surface consumed by tooling/CLI paths that generate `config.json` for runtimes (and by vendored Moby flows). It bridges user intent flags/options into concrete OCI spec fields.
- **Risks:**  
  `createEnvCacheMap` indexes cache by full `KEY=VALUE`, but `addEnv` looks up by `KEY`; replacements for preexisting envs can silently append duplicates.  
  `Save` mutates `g.Config` (`Linux=nil` when marshaled as `{}`), causing side effects during serialization.  
  `removeFunc` is order-destroying; capability drop loops can skip duplicates if malformed input already contains repeated entries.  
  Mix of deprecated OCI fields is still actively mutated (`Hooks.Prestart`, `Memory.Kernel`) with lint suppressions.  
  Absolute-path validation in VM setters is Unix-style (`/` prefix), potentially awkward for non-Unix path conventions.
- **Study notes:**  
  Read `New(os)` defaults carefully; they encode security posture (default caps, mounts, seccomp).  
  `HostSpecific` changes capability behavior (known vs supported caps), important for reproducibility across hosts.  
  If debugging odd output diffs, inspect env cache behavior and `Save` mutation first.

