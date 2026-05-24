# Research: sources/virtualization-containers/containerd/pkg/rdt/rdt_nonlinux.go

Source group: `group-028541-cd363ba43cf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/rdt/rdt_linux.go`

**Purpose**
- Linux-only (`linux && !no_rdt`) RDT integration layer for containerd.
- Manages package-level RDT enablement state and applies RDT config from file.
- Delegates class resolution from annotations to Intel `goresctrl`.

**Important symbols / configuration**
- `ResctrlPrefix = ""`: resctrl class/closid directory prefix passed to `rdt.Initialize`.
- `enabled` + `enabledMu`: global runtime flag guarded by RW mutex.
- `initOnce` + `initErr`: one-time backend initialization state/error.
- `IsEnabled()`: thread-safe read of `enabled`.
- `SetConfig(configFilePath string) error`:
  - Resets `enabled=false` each call.
  - Empty path => debug log + no-op.
  - One-time `rdt.Initialize(...)`.
  - Applies config via `rdt.SetConfigFromFile(path, true)`.
  - Sets `enabled=true` on success.
- `ContainerClassFromAnnotations(...)`: thin passthrough to upstream helper.

**Dependencies**
- Standard: `fmt`, `sync`.
- Logging: `github.com/containerd/log`.
- Core RDT backend: `github.com/intel/goresctrl/pkg/rdt`.

**Integration role**
- Acts as containerd-facing facade so callers can:
  - detect whether RDT is active (`IsEnabled`);
  - load/update policy (`SetConfig`);
  - map pod/container annotations to RDT class names.
- Encapsulates platform/backend init details behind stable package API.

**Risks / edge cases**
- `initOnce` means initialization is never retried after first failure; transient init failure can permanently block RDT for process lifetime.
- `SetConfig` globally toggles shared state; repeated calls from multiple components can race semantically (mutex-safe, but last writer wins behavior).
- `ResctrlPrefix` hardcoded empty; alternate resctrl mount/prefix scenarios are not configurable here.
- Empty config path silently disables feature (debug-level signal only).

**Study notes**
- Review `goresctrl` semantics for `SetConfigFromFile(..., true)` to understand merge/replace behavior.
- Confirm who calls `SetConfig` and whether reconfiguration at runtime is expected.
- Check how callers handle `initErr` and whether they surface a degraded-mode warning.

---

## `sources/virtualization-containers/containerd/pkg/rdt/rdt_nonlinux.go`

**Purpose**
- Stub implementation for non-Linux or `no_rdt` builds (`!linux || no_rdt`).
- Keeps API shape identical while disabling functionality.

**Important symbols / configuration**
- `IsEnabled() bool` => always `false`.
- `SetConfig(string) error` => always `nil` (no-op).
- `ContainerClassFromAnnotations(...)` => `("", nil)` (no-op result).

**Dependencies**
- None beyond package itself.

**Integration role**
- Compile-time portability shim: lets higher-level code call RDT APIs unconditionally without platform guards.
- Ensures unsupported platforms/builds behave as “feature disabled.”

**Risks / edge cases**
- Silent success from `SetConfig` can hide misconfiguration in cross-platform tests.
- Returning empty class with no error may mask annotation issues unless callers separately gate on `IsEnabled()`.

**Study notes**
- Verify callers consistently check `IsEnabled()` before relying on class assignment.
- Consider whether no-op paths should emit diagnostics in upper layers for better observability.

