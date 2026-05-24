# Research: sources/virtualization-containers/containerd/internal/cri/server/podsandbox/types/podsandbox_test.go

Source group: `group-028471-f5a2da0ac0c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/types/podsandbox.go`

**Purpose**
- Defines in-memory CRI pod sandbox runtime state holder (`PodSandbox`) and lifecycle sync primitives (`Exit`, `Wait`).

**Important symbols / behavior**
- `type PodSandbox`: carries `ID`, backing `containerd.Container`, CRI `Metadata`, runtime opts, mutable `Status`, and internal `stopChan`.
- `NewPodSandbox(id, status)`: initializes status storage and stop channel; if initial state is `StateNotReady`, it pre-stops the channel so `Wait` unblocks immediately.
- `Exit(code, exitTime)`: atomically updates status to not-ready, sets exit code/time, clears PID, then closes stop channel.
- `Wait(ctx)`: blocks until context cancel or stop signal; returns `containerd.ExitStatus` synthesized from stored status.

**Dependencies**
- `containerd/client` (`Container`, `ExitStatus`).
- `core/sandbox` (`RuntimeOpts`).
- CRI store packages: generic `store.StopCh` and sandbox status/metadata storage.

**Integration role**
- Core synchronization bridge between sandbox process lifecycle and CRI server callers waiting for sandbox termination.

**Risks / edge cases**
- If sandbox starts already `StateNotReady`, `Wait` may return immediately with zero/default exit fields unless previously set.
- Correctness depends on `StatusStorage.Update/Get` thread-safety and `StopCh.Stop()` idempotence.
- `Exit` failure path leaves channel unclosed (intentional), so waiters keep blocking if status update fails.

**Study notes**
- Trace all call sites of `Wait`/`Exit` to confirm expected behavior for crash-on-start and restart flows.
- Verify how `StateUnknown` and `StateNotReady` are used in higher CRI status transitions.

---

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/types/podsandbox_test.go`

**Purpose**
- Validates `PodSandbox` state mutation and wait/exit signaling semantics.

**Important symbols / coverage**
- `Test_PodSandbox` checks:
1. constructor state/ID propagation,
2. status update path (`StateReady`, `Pid`, `CreatedAt`),
3. one waiter timing out via context,
4. another waiter unblocking on `Exit` and receiving code/time.

**Dependencies**
- `testing`, `context`, `sync`, `time`.
- `testify/assert`.
- sandbox status types from `internal/cri/store/sandbox`.

**Integration role**
- Regression test for concurrent waiting behavior expected by CRI control paths.

**Risks / test fragility**
- Timing-based (`500ms` timeout + `1s` sleep) can be sensitive on overloaded CI.
- Uses exact timestamp equality (safe here because same variable is asserted).
- Relies on `WaitGroup.Go` API availability in toolchain.

**Study notes**
- Consider adding a no-sleep synchronization variant (channel/barrier) to reduce flake risk.
- Add case for initial `StateNotReady` to assert immediate `Wait` behavior explicitly.

---

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/types/sandbox_info.go`

**Purpose**
- Defines `SandboxInfo`, a structured “extra info” payload for sandbox introspection/reporting (likely serialized as JSON).

**Important symbols / configuration**
- Fields include process/runtime/network/image/snapshot/config/spec/CNI/metadata/resource data.
- JSON tags define external shape (`pid`, `processStatus`, `runtimeOptions`, etc.).
- Optional pointers (`RuntimeSpec`, `CNIResult`, `Overhead`, `Resources`) encode partial-availability states.
- `RuntimeOptions any` allows runtime-specific option payloads.

**Dependencies**
- `github.com/containerd/go-cni` (`cni.Result`).
- OCI runtime spec (`specs.Spec`).
- CRI API v1 (`runtime.PodSandboxConfig`, `runtime.ContainerResources`).
- internal sandbox metadata type.

**Integration role**
- Contract object for exposing detailed sandbox diagnostics beyond base CRI status.

**Risks**
- `any` weakens schema guarantees; consumers may need type assertions and version awareness.
- Nil-able fields require defensive handling by callers/serializers.
- TODO indicates field-name conventions may be ad hoc and potentially inconsistent across components.

**Study notes**
- Locate marshal/response call sites to see which fields are guaranteed vs best-effort.
- Check consumer expectations for `runtimeOptions` shape per runtime type.

