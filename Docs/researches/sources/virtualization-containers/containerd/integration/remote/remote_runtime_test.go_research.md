# Research: sources/virtualization-containers/containerd/integration/remote/remote_runtime_test.go

Source group: `group-028454-e29c6662863c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/integration/remote/doc.go`
- **Purpose:** Package doc for `remote`; states this package provides legacy-style CRI client adapters used by containerd integration tests and stress tooling.
- **Important symbols/configuration:** Declares package `remote`; no runtime logic.
- **Dependencies:** None in code; licensing headers show dual provenance (containerd + Kubernetes).
- **Integration role:** Entry-point documentation clarifying this is compatibility glue, not primary runtime implementation.
- **Risks:** Low technical risk; main risk is conceptual drift if docs stop matching adapter behavior.
- **Study notes:** Treat this package as a compatibility shim layer for tests, not production CRI abstraction design.

## `sources/virtualization-containers/containerd/integration/remote/remote_image.go`
- **Purpose:** Adapts upstream Kubernetes CRI image client into containerd’s legacy integration interface.
- **Important symbols/configuration:**  
`ImageService` wraps `upstreamapi.ImageManagerService`; `NewImageService(endpoint, connectionTimeout)` uses `upstreamcri.NewRemoteImageService`; methods map legacy signatures to upstream calls; `PullImage` conditionally copies `ImageSpec` and injects `RuntimeHandler`; `Close` is nil-safe.
- **Dependencies:** `k8s.io/cri-client/pkg`, CRI API v1 types, gRPC call options (ignored in most methods), Go `maps.Clone`.
- **Integration role:** Preserves older test-call shapes while delegating behavior to upstream CRI client, reducing duplicate client logic.
- **Risks:** Uses `context.Background()` everywhere (no caller cancellation/deadline propagation); ignores incoming `grpc.CallOption`; wrapper mutates request semantics for runtime handler (intentional but subtle).
- **Study notes:** Focus on `PullImage` as the only method with nontrivial translation logic; others are mostly pass-through with response unwrapping.

## `sources/virtualization-containers/containerd/integration/remote/remote_runtime.go`
- **Purpose:** Legacy runtime-service adapter over upstream CRI runtime client, with extra raw gRPC client support for event streaming.
- **Important symbols/configuration:**  
`RuntimeService` holds three fields: `runtimeService` (upstream interface), `runtimeClient` (raw generated client), `runtimeConn` (extra conn).  
`NewRuntimeService` builds upstream client then separate conn via `newRuntimeClientConn`.  
`maxMsgSize = 16MiB`; `newRuntimeClientConn` sets insecure transport, authority `localhost`, custom dialer from `criutil.GetAddressAndDialer`, and max recv size.  
`clientTargetForAddress` uses `passthrough:///` for Unix socket paths.  
`Close` joins errors from both closers via `errors.Join`.  
Most methods pass through to upstream with `context.Background()`.  
`GetContainerEvents` intentionally uses raw `runtimeClient` stream API.
- **Dependencies:** gRPC core, insecure creds, Kubernetes CRI API/client/util packages, Go `errors`, `strings`, `time`.
- **Integration role:** Core compatibility bridge enabling containerd tests to keep legacy direct-RPC expectations (especially stream-shaped `GetContainerEvents`) while relying on upstream client implementation for standard RPCs.
- **Risks:** No context propagation for most operations; forced insecure transport (acceptable for local test sockets but unsafe pattern elsewhere); maintaining two client paths can diverge; hardcoded authority may have edge implications in nonstandard endpoints.
- **Study notes:** The key design reason is event streaming compatibility and multi-listener behavior; study `clientTargetForAddress` for Unix-socket resolver handling.

## `sources/virtualization-containers/containerd/integration/remote/remote_runtime_test.go`
- **Purpose:** Validates Unix-socket gRPC connection path supports direct `GetContainerEvents` stream consumption through `newRuntimeClientConn`.
- **Important symbols/configuration:**  
Build tag `!windows`; `fakeRuntimeService` implements `GetContainerEvents` and sends one `CONTAINER_CREATED_EVENT`; test creates temp Unix socket, serves fake gRPC runtime service, dials via `newRuntimeClientConn("unix://...")`, receives one event, asserts type.
- **Dependencies:** `testing`, `net`, `os`, `io`, `time`, `grpc`, CRI runtime API, `testify/require`.
- **Integration role:** Regression guard for the custom dialing/resolver logic and raw-stream event path added in `remote_runtime.go`.
- **Risks:** Platform-limited coverage (no Windows by design); uses `/tmp` and timing-based socket names; validates happy path only (no reconnect/error-path assertions).
- **Study notes:** This test is the concrete proof that passthrough + custom dialer behavior is necessary for Unix domain sockets and stream RPC compatibility.

