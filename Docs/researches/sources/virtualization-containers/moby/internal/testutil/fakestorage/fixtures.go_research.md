# Research: sources/virtualization-containers/moby/internal/testutil/fakestorage/fixtures.go

Source group: `group-032770-566303b90f12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/internal/testutil/fakestorage/fixtures.go`

- **Purpose**
  - Lazily builds a minimal `httpserver` Docker image once per test process, used as a base image for remote fake static-file serving tests.

- **Important symbols/configuration**
  - `ensureHTTPServerOnce sync.Once`: enforces one-time build across tests.
  - `ensureHTTPServerImage(t testing.TB)`: main entry point.
  - Uses `testEnv.DaemonInfo.OSType` / `Architecture`, defaulting to `linux` / `amd64`.
  - Builds a tiny Go binary (`CGO_ENABLED=0`) and image:
    - Dockerfile: `FROM scratch`, `EXPOSE 80`, `CMD ["./httpserver"]`.
  - Tags base image as `httpserver` and protects `httpserver:latest` via `testEnv.ProtectImage`.

- **Dependencies**
  - Docker API client: `client.ImageBuild`.
  - Tar context packaging: `github.com/moby/go-archive`.
  - System toolchain dependency: `go` executable must exist (`exec.LookPath("go")`).

- **Integration role**
  - Supports `newRemoteFileServer` in `storage.go`, which builds per-test images `FROM httpserver`.

- **Risks / caveats**
  - Global one-time behavior means image build settings are fixed after first call (can surprise mixed-environment test runs).
  - Uses `http.ListenAndServe` without timeouts in generated server (explicitly accepted for test code).
  - `ImageBuild` response body is drained but not explicitly closed here.

- **Study notes**
  - This file is a test fixture bootstrapper, not a general-purpose image builder.
  - The `sync.Once` + package global `testEnv` pattern is central to behavior and isolation tradeoffs.

---

### `sources/virtualization-containers/moby/internal/testutil/fakestorage/storage.go`

- **Purpose**
  - Provides a `Fake` static-file server abstraction for build-context tests, choosing local `httptest` server or remote containerized server depending on daemon topology.

- **Important symbols/configuration**
  - Global `testEnv *environment.Execution`, set by `SetTestEnvironment`.
  - `Fake` interface:
    - `URL()`, `CtxDir()`, `Close()`.
  - `New(...)` selection logic:
    - Local daemon -> `newLocalFakeStorage`.
    - Remote daemon -> `newRemoteFileServer`.
    - Remote daemon + unix docker host mismatch -> `t.Skip`.
  - Local path:
    - `httptest.NewServer(http.FileServer(http.Dir(ctx.Dir)))`.
  - Remote path:
    - Random names for image/container via `testutil.GenerateRandomAlphaOnlyString`.
    - Builds test image with Dockerfile:
      - `FROM httpserver`
      - `COPY . /static`
    - Publishes container ports with `PublishAllPorts: true`.
    - Resolves mapped port `80/tcp` from inspect data.

- **Dependencies**
  - Internal test utilities: `environment`, `fakecontext`, `request`, `testutil`.
  - Docker client operations: `ImageBuild`, `ContainerCreate/Start/Inspect/Remove`, `ImageRemove`.
  - HTTP serving via stdlib (`net/http`, `net/http/httptest`).

- **Integration role**
  - Bridges filesystem test context (`fakecontext`) to URL-based build inputs, enabling test coverage for Docker features that consume remote URLs.

- **Risks / caveats**
  - Strong global state coupling (`SetTestEnvironment` required, non-thread-local).
  - Cleanup in `remoteFileServer.Close` is best-effort and logs to `stderr`; partial leaks possible if remove calls fail.
  - Host binding may be `0.0.0.0`/`::` (noted by TODO), which can be ambiguous depending on caller/network namespace.
  - `ImageBuild` responses are drained but not explicitly closed.
  - Error text has typo: `"fakstorage package requires..."`.

- **Study notes**
  - Key architectural split is local in-process HTTP vs remote Dockerized HTTP.
  - The package is intentionally test-focused and favors practicality over strict lifecycle/resource rigor.

