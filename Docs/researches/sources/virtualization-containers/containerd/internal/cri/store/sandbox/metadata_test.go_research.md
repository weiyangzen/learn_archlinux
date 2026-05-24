# Research: sources/virtualization-containers/containerd/internal/cri/store/sandbox/metadata_test.go

Source group: `group-028478-290591e4bf2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/store/sandbox/metadata.go`
- **Purpose**: Defines sandbox metadata model and versioned JSON serialization format for checkpointing metadata (notably as container labels).
- **Important symbols/configuration**:
  - `Metadata`: core sandbox identity/config/network/security fields (`ID`, `Name`, `Config`, `NetNSPath`, `IP`, `AdditionalIPs`, `RuntimeHandler`, `CNIResult`, `ProcessLabel`).
  - `metadataVersion = "v1"`: serialization schema version gate.
  - `versionedMetadata` + `metadataInternal`: wrapper/type-alias pattern to avoid recursive `MarshalJSON`.
  - `MarshalJSON` / `UnmarshalJSON`: explicit versioned encode/decode.
- **Dependencies**:
  - `k8s.io/cri-api/runtime/v1` for `PodSandboxConfig`.
  - `github.com/containerd/go-cni` for `cni.Result`.
  - stdlib `encoding/json`, `fmt`.
- **Integration role**: Stable persistence boundary between in-memory sandbox state and stored label/checkpoint representation.
- **Risks**:
  - Strict version matching: unknown versions hard-fail (`unsupported version`), so upgrades need migration handling.
  - Comments say metadata is immutable, but immutability is by convention, not enforced structurally.
- **Study notes**:
  - The alias trick (`type metadataInternal Metadata`) is a common Go pattern for custom marshalers.
  - Backward compatibility path currently only supports current version.

### `sources/virtualization-containers/containerd/internal/cri/store/sandbox/metadata_test.go`
- **Purpose**: Validates metadata JSON behavior across direct `json.Marshal`, custom marshal/unmarshal, and version mismatch handling.
- **Important symbols/configuration**:
  - `TestMetadataMarshalUnmarshal` covers equivalence of raw/versioned outputs and round-trips.
  - Explicit unsupported-version case expects unmarshal error.
- **Dependencies**:
  - `testify/assert`, `encoding/json`, CRI runtime types.
- **Integration role**: Regression guard for checkpoint compatibility and version enforcement.
- **Risks**:
  - Does not test nil/optional fields (`CNIResult`, `AdditionalIPs`, `ProcessLabel`) or malformed payload edge cases.
- **Study notes**:
  - Test verifies both method-based and package-level marshaling semantics remain aligned.

### `sources/virtualization-containers/containerd/internal/cri/store/sandbox/sandbox.go`
- **Purpose**: Implements in-memory sandbox aggregate plus thread-safe sandbox store with ID lookup, listing, stats update, and deletion.
- **Important symbols/configuration**:
  - `Sandbox`: combines immutable `Metadata`, mutable `Status` (`StatusStorage`), network namespace pointer, `StopCh`, stats, endpoint.
  - `NewSandbox`: initializes status store + stop channel; auto-stops if initial state is `StateNotReady`.
  - `Store`: guarded by `sync.RWMutex`, holds `sandboxes` map, `truncindex` for short-ID lookup, label reservation store, optional stats collector.
  - CRUD-like methods: `Add`, `Get`, `List`, `UpdateContainerStats`, `Delete`.
- **Dependencies**:
  - Internal: `store`, `label`, `stats`, `truncindex`, `netns`.
  - External: `github.com/containerd/errdefs`.
- **Integration role**: Core runtime index/state holder for CRI sandbox lifecycle operations and observability hook wiring.
- **Risks**:
  - `List()` returns value copies of `Sandbox`; pointer fields inside (`StatusStorage`, `StopCh`, `NetNS`, `Stats`) remain shared references.
  - `Delete` silently returns on bad/ambiguous truncated ID lookup.
  - Label reservation is done before index insertion; failures after reserve but before full add could require careful cleanup (current code path has no rollback on `idIndex.Add` failure).
- **Study notes**:
  - Truncated-ID resolution centralizes UX/API convenience but increases ambiguity/error-path importance.
  - `statsCollector` integration is optional and side-effectful on add/delete.

### `sources/virtualization-containers/containerd/internal/cri/store/sandbox/sandbox_test.go`
- **Purpose**: End-to-end behavior test for store add/get/list/stats update/delete flows, including truncated ID retrieval and duplicate add rejection.
- **Important symbols/configuration**:
  - Builds multiple sandboxes in different states (`Ready`, `NotReady`, plus one `Unknown`).
  - Uses generated truncated IDs (`first half rounded up`) to exercise `truncindex`.
  - Verifies `UpdateContainerStats` writes per-sandbox stats.
- **Dependencies**:
  - `label.NewStore`, `stats.ContainerStats`, `errdefs`, `testify/assert`, CRI types.
- **Integration role**: Validates contract expected by higher-level CRI handlers for sandbox indexing/lifecycle.
- **Risks**:
  - No assertion on side effects of `StateNotReady` initialization (`StopCh` state).
  - Does not verify label reserve/release behavior directly.
  - No explicit coverage for ambiguous truncation collisions and related errors.
- **Study notes**:
  - Good functional baseline; could be extended for negative-path precision (`Get` ambiguity, unknown delete IDs, stats update missing IDs).

### `sources/virtualization-containers/containerd/internal/cri/store/sandbox/status.go`
- **Purpose**: Defines sandbox state model and a transactional, lock-protected in-memory status storage abstraction.
- **Important symbols/configuration**:
  - `State` enum: `StateReady`, `StateNotReady`, `StateUnknown`; includes CRI mapping semantics.
  - `State.String()`: maps to CRI enum strings, with explicit `"SANDBOX_UNKNOWN"` and invalid-value formatting.
  - `Status`: runtime status payload (`Pid`, timestamps, exit status, state, overhead/resources).
  - `StatusStorage` interface with `Get()` and atomic `Update(UpdateFunc)`.
  - `StoreStatus`/`statusStorage`: concrete RWMutex-backed implementation.
- **Dependencies**:
  - `k8s.io/cri-api/runtime/v1`, `sync`, `time`, `strconv`.
- **Integration role**: Thread-safe mutable status component embedded in `Sandbox`, separating mutable lifecycle data from immutable metadata.
- **Risks**:
  - No persistence/checkpointing; status is memory-resident only (explicitly documented).
  - `UpdateFunc` replaces whole `Status`; partial update correctness depends on caller discipline.
- **Study notes**:
  - Clear transactional update contract: failed update must not mutate state.

### `sources/virtualization-containers/containerd/internal/cri/store/sandbox/status_test.go`
- **Purpose**: Verifies `StatusStorage` transactional semantics and `State.String()` conversions.
- **Important symbols/configuration**:
  - `TestStatus`: ensures failed update rolls back and successful update commits.
  - `TestStateStringConversion`: checks all known states plus invalid numeric state formatting.
- **Dependencies**:
  - `testify/assert`, stdlib `errors`, `time`.
- **Integration role**: Protects concurrency-safe status mutation contract and state-to-string compatibility assumptions.
- **Risks**:
  - No concurrency stress tests (`Get` vs `Update` under parallel access).
  - No tests for `Overhead`/`Resources` field handling.
- **Study notes**:
  - Minimal but targeted correctness checks around the most important behavior: atomic update semantics.

