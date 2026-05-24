# Research: sources/virtualization-containers/podman/cmd/podman-testing/store_unsupported.go

Source group: `group-034561-e8bf08baa110`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/cmd/podman-testing/call.go`
- **Purpose**: Adds remote-only diagnostic commands: `noop` (invoke gRPC no-op service) and `ls` (list gRPC services via reflection).
- **Important symbols/config**:
  - `noopCmd`, `lsCmd` registered in `init()`.
  - `noop()` parses optional JSON args into `grpcpb.NoopRequest`, calls `Noop`, prints JSON response.
  - `ls()` opens reflection stream, sends `ListServices` request, prints each response as JSON.
  - `getGrpcClient()` builds binding context from `podmanConfig.URI`, adapts Podman dialer into gRPC dialer, uses insecure transport.
  - Hard gate: commands return error unless `podmanConfig.EngineMode == entities.TunnelMode`.
- **Dependencies**:
  - Cobra CLI, Podman bindings/client context, Podman gRPC protobuf client, gRPC reflection API.
- **Integration role**: Bridge between `podman-testing` CLI and Podman system service for transport/protocol smoke tests.
- **Risks**:
  - Uses insecure creds (acceptable for local/test tunnels, not for hardened networks).
  - `ls` checks `len(args) > 1` though command max args is 1; optional filter path appears effectively unused.
  - Explicit `CloseSend()` before receive may be fragile if server behavior changes.
- **Study notes**: Good reference for how this repo maps Podman REST/bindings context into direct gRPC calls.

---

### `sources/virtualization-containers/podman/cmd/podman-testing/create.go`
- **Purpose**: Adds local-storage test mutators for creating unmanaged/storage objects: storage layer, layer, image, container.
- **Important symbols/config**:
  - Build tag: `(linux || freebsd) && !remote` (local ABI-only code path).
  - Command/option structs: `createStorageLayerOpts`, `createLayerOpts`, `createImageOpts`, `createContainerOpts`.
  - Handlers call `testingEngine.Create*` and print returned object ID.
- **Dependencies**:
  - Cobra, Podman validation helper (`validate.NoArgs`), internal testing entities/options.
- **Integration role**: Thin CLI façade over `testingEngine` create operations used in corruption/recovery/integration testing.
- **Risks**:
  - No local prevalidation of ID/linkage consistency; invalid combos are deferred to engine.
  - Global option structs are mutable package state (fine for one-shot CLI invocation).
- **Study notes**: Pattern is repeated across testing subcommands: bind flags -> call `testingEngine` -> print ID.

---

### `sources/virtualization-containers/podman/cmd/podman-testing/data.go`
- **Purpose**: Adds create/modify/remove data-entry operations for layer/image/container metadata blobs, including intentional corruption workflows.
- **Important symbols/config**:
  - Build tag: `(linux || freebsd) && !remote`.
  - Nine commands: `create-*data`, `modify-*data`, `remove-*data`.
  - Required field checks done in handlers (ID/key/value-or-file).
  - File inputs via `os.ReadFile`; create uses `map[string][]byte`, modify uses single `[]byte`.
- **Dependencies**:
  - Cobra, validation helper, internal testing entity option types, filesystem reads.
- **Integration role**: Exposes low-level metadata mutation primitives to exercise storage integrity and error handling paths.
- **Risks**:
  - If both `--value` and `--file` are set, file content silently overrides value.
  - Reads whole file into memory (expected for tests; not stream-safe for large blobs).
  - Error messages are hand-written and slightly inconsistent across commands.
- **Study notes**: Useful for learning expected option contracts for `testingEngine` data mutation APIs.

---

### `sources/virtualization-containers/podman/cmd/podman-testing/layer.go`
- **Purpose**: Adds layer-content archive operations: populate and modify a layer’s filesystem contents.
- **Important symbols/config**:
  - Build tag: `(linux || freebsd) && !remote`.
  - Commands: `populate-layer`, `modify-layer`.
  - Inputs: `--layer` ID and `--file` archive path.
  - Handlers load archive bytes into `ContentsArchive`, then call `testingEngine.PopulateLayer/ModifyLayer`.
- **Dependencies**:
  - Cobra, validation helper, internal testing entities, file I/O.
- **Integration role**: Enables controlled filesystem-level mutations to simulate normal writes and corruption overlays.
- **Risks**:
  - Full-file read into memory.
  - No archive format validation at CLI layer.
- **Study notes**: Mirrors `data.go` structure but for content archives rather than key/value metadata.

---

### `sources/virtualization-containers/podman/cmd/podman-testing/main.go`
- **Purpose**: CLI entrypoint and lifecycle orchestration for `podman-testing`.
- **Important symbols/config**:
  - `mainCmd` root command with `PersistentPreRunE: before()` and `PersistentPostRunE: after()`.
  - Persistent flags include docker config path, log level, service URL, registries config.
  - `before()` sets log level, storage setup (`storeBefore()`), resolves engine mode/remote, loads containers config defaults and mutable config, initializes testing engine.
  - `main()` handles `reexec` and user-namespace reexec, executes command, maps `exec.ExitError` to exit status.
- **Dependencies**:
  - Cobra, logrus, Podman/common config packages, storage `reexec` and `unshare`, OS/exec/syscall.
- **Integration role**: Central wiring point that all subcommands depend on for shared context (`mainContext`, `podmanConfig`, engine init).
- **Risks**:
  - Lifecycle heavily depends on global mutable state set before command run.
  - Failure in pre-run setup prevents all subcommands.
- **Study notes**: This file defines execution model; other files are mostly command registration plus thin handlers.

---

### `sources/virtualization-containers/podman/cmd/podman-testing/remove.go`
- **Purpose**: Adds local-storage removal commands for storage layer/layer/image/container, including destructive test scenarios.
- **Important symbols/config**:
  - Build tag: `(linux || freebsd) && !remote`.
  - Commands: `remove-storage-layer`, `remove-layer`, `remove-image`, `remove-container`.
  - Options capture target IDs; handlers call `testingEngine.Remove*` and print removed ID.
- **Dependencies**:
  - Cobra, validation helper, internal testing entities.
- **Integration role**: Complements create/mutate commands for full test object lifecycle and corruption simulation.
- **Risks**:
  - No local required-ID validation; behavior depends on engine-side checks.
  - Destructive operations are easy to trigger by ID alone.
- **Study notes**: Same command skeleton as `create.go`, useful for understanding consistent CLI-to-engine adapter pattern.

---

### `sources/virtualization-containers/podman/cmd/podman-testing/store_supported.go`
- **Purpose**: Linux/FreeBSD non-remote storage/bootstrap implementation; initializes storage options, store handle, engine mode, and testing engine.
- **Important symbols/config**:
  - Globals: `globalStorageOptions`, `globalStore`, `engineMode` (default ABI), `testingEngine`.
  - `init()` registers storage-related persistent flags (`--storage-driver`, `--root`, `--runroot`, `--storage-opt`, `--imagestore`, `--transient-store`).
  - `storeBefore()` resets to default store options, gets store, sets mode to Tunnel if `podmanConfig.URI` present else ABI.
  - `storeAfter()` shuts down store.
  - `testingEngineBefore()` copies storage config into `podmanConfig` and creates engine via `infra.NewTestingEngine`.
- **Dependencies**:
  - Podman internal infra/testing engine, Podman entities config, containers/storage library.
- **Integration role**: Backend-specific provider for lifecycle hooks invoked by `main.before/after`.
- **Risks**:
  - `storeBefore()` overwrites `globalStorageOptions` with defaults, which may discard flag-set overrides if not reapplied elsewhere.
  - On default-option resolution failure, function logs to stderr and returns `nil` (soft-fail) which could mask setup issues.
- **Study notes**: Key file for understanding ABI vs tunnel mode selection and where `testingEngine` is actually instantiated.

---

### `sources/virtualization-containers/podman/cmd/podman-testing/store_unsupported.go`
- **Purpose**: Stubbed fallback for unsupported build targets or remote build tag; disables local store/engine setup.
- **Important symbols/config**:
  - Build tag: `!(linux || freebsd) || remote`.
  - `engineMode` forced to `entities.TunnelMode`.
  - `storeBefore`, `storeAfter`, `testingEngineBefore` are no-ops returning `nil`.
- **Dependencies**:
  - Only Podman entities for mode constant.
- **Integration role**: Compile-time compatibility layer so root CLI can build without local storage backend.
- **Risks**:
  - Subcommands requiring `testingEngine` must be excluded by build tags; otherwise nil engine usage would panic.
- **Study notes**: Demonstrates split-platform strategy: same lifecycle API, different implementation via build constraints.

