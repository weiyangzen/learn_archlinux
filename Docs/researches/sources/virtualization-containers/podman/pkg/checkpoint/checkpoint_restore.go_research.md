# Research: sources/virtualization-containers/podman/pkg/checkpoint/checkpoint_restore.go

Source group: `group-034695-7014d7ad7981`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/checkpoint/checkpoint_restore.go`

### Purpose
Implements checkpoint import/restore for local Podman builds on Linux/FreeBSD (`//go:build !remote && (linux || freebsd)`), reconstructing container state from exported checkpoint metadata and creating a new container via `runtime.RestoreContainer`.

### Important Symbols and Configuration
- `CRImportCheckpointTar(...)`
  - Creates temp dir, imports checkpoint config from tar (`crutils.CRImportCheckpointConfigOnly`), then delegates to `CRImportCheckpoint`.
  - Ensures temp cleanup with `defer os.RemoveAll`.
- `CRImportCheckpoint(...)`
  - Loads:
    - OCI spec dump: `metadata.SpecDumpFile` into `spec.Spec`
    - Podman container config dump: `metadata.ConfigDumpFile` into `libpod.ContainerConfig`
  - Validates pod/non-pod compatibility:
    - pod container requires `--pod`
    - non-pod container cannot be restored into pod
  - Rejects unsupported dependency checkpoints (`len(ctrConfig.Dependencies) > 0`).
  - Volume conflict check unless `restoreOptions.IgnoreVolumes`.
  - Name/ID behavior:
    - `restoreOptions.Name` forces new name and resets ID expectation.
  - Pod restore path (`restoreOptions.Pod != ""`):
    - Requires CRIU version (`criu.PodCriuVersion`) and runtime support.
    - Rebinds shared namespace container IDs (IPC/Net/PID/UTS/Cgroup) to pod infra container after capability checks.
    - Clears static IP/MAC for networks when rebinding net namespace.
    - Rewrites SELinux labels, cgroup parent, sandbox annotation (`ann.SandboxID`), and `CreateCommand` pod ID references.
  - Port overrides:
    - `restoreOptions.PublishPorts` parsed through `specgenutil.CreatePortBindings` + `generate.ParsePortMapping`.
  - Image availability:
    - Pulls `ctrConfig.RootfsImageName` with `config.PullPolicyMissing`.
  - Post-restore integrity checks:
    - Restored name must match expected.
    - Restored ID must match original unless new name requested.

### Dependencies
- External:
  - `checkpointctl/lib` for JSON metadata reads.
  - OCI runtime spec (`specs-go`).
  - `logrus` for cleanup error logging.
- Podman internals:
  - `libpod` runtime/container/pod APIs.
  - `crutils` (checkpoint import helpers, runtime capability check).
  - `criu` version gate.
  - `entities.RestoreOptions`.
  - `annotations` (`SandboxID`).
  - `specgenutil` + `generate` for published port mapping.
  - `libimage` + `config.PullPolicyMissing` for image pull.

### Integration Role
This is the core “import and rehydrate” path between exported checkpoint artifacts and live container reconstruction. It bridges:
- checkpoint metadata files -> in-memory `dumpSpec`/`ctrConfig`
- restore CLI options -> config rewrites (pod target, name, ports, volumes)
- runtime/platform capability checks -> safe restore execution

### Risks / Edge Cases
- Existing named volumes block restore unless `--ignore-volumes`.
- Pod restore fails on namespace-sharing mismatches.
- Runtime/CRIU capability mismatch causes hard failure.
- Network static addressing is intentionally discarded when restoring into pod net namespace.
- Integrity check can fail if restored runtime mutates name/ID unexpectedly.
- Pull failure on `RootfsImageName` blocks restore even with valid checkpoint metadata.

### Study Notes
- Read alongside `crutils` and `runtime.RestoreContainer` to understand what metadata fields are mandatory vs. rewritten.
- Pod restore logic is primarily namespace and label/cgroup rebinding; this is the main behavioral complexity.
- The name/ID validation at the end is an important contract for deterministic restore semantics.

