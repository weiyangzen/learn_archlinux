# Research: sources/virtualization-containers/podman/pkg/criu/criu_unsupported.go

Source group: `group-034698-02eb3c4814b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/criu/criu.go`

**Purpose**
Defines CRIU version floor constants used by Podman checkpoint/restore logic.

**Important symbols / configuration**
- `MinCriuVersion = 31100`: minimum CRIU version required generally.
- `PodCriuVersion = 31600`: higher minimum for checkpoint/restore involving Pods.

**Dependencies**
- No imports; pure constant definitions.

**Integration role**
- Central version policy values consumed by platform-specific CRIU checks (`CheckForCriu`) and potentially by higher-level checkpoint/restore flows.

**Risks**
- Encoded integer format (`31100`, `31600`) is implicit; misuse is possible if callers expect semantic version strings.
- Drift risk if Podman features evolve but constants are not updated in sync.

**Study notes**
- Verify how these constants map to CRIU’s reported numeric version scheme in upstream go-criu/CRIU docs.
- Trace all call sites of `PodCriuVersion` to confirm pod-specific gate coverage.

---

## `sources/virtualization-containers/podman/pkg/criu/criu_linux.go`

**Purpose**
Linux implementation of CRIU capability/version checks via go-criu bindings.

**Important symbols / configuration**
- Build tag: `//go:build linux` (Linux-only implementation).
- `CheckForCriu(version int) error`:
  - Instantiates CRIU client via `criu.MakeCriu()`.
  - Reads runtime CRIU version (`GetCriuVersion`).
  - Enforces caller-provided minimum version.
- `MemTrack() bool`:
  - Feature probes `rpc.CriuFeatures{MemTrack: proto.Bool(true)}` via `FeatureCheck`.
  - Returns `false` on probe error.
- `GetCriuVersion() (int, error)`:
  - Thin wrapper around go-criu version query.

**Dependencies**
- `github.com/checkpoint-restore/go-criu/v7`
- `github.com/checkpoint-restore/go-criu/v7/rpc`
- `google.golang.org/protobuf/proto`
- `fmt` for wrapped errors

**Integration role**
- Runtime gatekeeper for checkpoint/restore readiness on Linux hosts.
- Provides feature detection (`MemTrack`) likely used to enable/disable incremental or memory-tracking-related flows.

**Risks**
- `MemTrack()` swallows probe errors and returns `false`; operational diagnostics are lost.
- Version mismatch message uses raw integer format; may be less user-friendly.
- Behavior depends on host CRIU binary availability/config; errors are only surfaced in `CheckForCriu`/`GetCriuVersion`.

**Study notes**
- Follow callers to see whether `MemTrack=false` is treated as hard-disable vs optional optimization.
- Check whether repeated `MakeCriu()` calls have measurable overhead or state implications.

---

## `sources/virtualization-containers/podman/pkg/criu/criu_unsupported.go`

**Purpose**
Non-Linux stub implementation to keep package API consistent across platforms.

**Important symbols / configuration**
- Build tag: `//go:build !linux` (all non-Linux targets).
- `CheckForCriu(_ int) error`: always returns unsupported-platform error.
- `MemTrack() bool`: always `false`.
- `GetCriuVersion() (int, error)`: returns `MinCriuVersion, nil` as placeholder.

**Dependencies**
- `fmt` only.

**Integration role**
- Enables successful cross-platform builds without Linux CRIU bindings.
- Ensures non-Linux runtime paths fail explicitly for unsupported operations.

**Risks**
- `GetCriuVersion()` returning success with a synthetic value can mislead callers that only check error.
- Unsupported behavior is split across API methods (error in one, silent false/default in others), requiring careful caller handling.

**Study notes**
- Audit non-Linux call sites to ensure they do not interpret stubbed `GetCriuVersion` as real capability.
- Consider whether returning an error from `GetCriuVersion` on unsupported platforms would be safer/clearer.

