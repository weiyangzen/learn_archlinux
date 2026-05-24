# Research: sources/virtualization-containers/podman/pkg/bindings/test/api_response_test.go

Source group: `group-034691-a77378f25461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `api_response_test.go`
- **Purpose:** Verifies `bindings.APIResponse.Process` correctly unmarshals a `types.SystemPruneReport`, especially embedded per-container error fields.
- **Important symbols/config:** `createMockResponse`, `types.SystemPruneReport`, `reports.PruneReport.Err`, HTTP `Content-Type: application/json`.
- **Dependencies:** `net/http`, `encoding/json`, Ginkgo/Gomega, Podman bindings/entities types.
- **Integration role:** Guards response-decoding behavior used by higher-level prune APIs.
- **Risks:** Single happy-path status (`200`) only; no malformed JSON/content-type mismatch coverage.
- **Study notes:** Useful reference for how error strings survive JSON round-trip into `error` fields.

## `attach_test.go`
- **Purpose:** Tests interactive attach semantics for stdout/stderr/stdin streaming.
- **Important symbols/config:** `containers.AttachOptions.WithLogs/WithStream`, TTY (`s.Terminal = true`), timed stop via `containers.Stop(...WithTimeout(5))`.
- **Dependencies:** `containers`, `specgen`, asynchronous goroutines, `bytes.Buffer`.
- **Integration role:** Validates attach behavior for long-running (`top`) and echo (`cat`) workloads.
- **Risks:** Timing-based sleeps (`2s`, `5s`) can cause CI flakiness.
- **Study notes:** Demonstrates expected TTY echo format `msg\r\nmsg\r\n`.

## `auth_test.go`
- **Purpose:** Exercises image auth flows against an ephemeral local registry using both direct credentials and authfile.
- **Important symbols/config:** `podmanRegistry.StartWithOptions`, `images.Push/Pull/Search`, `auth.Login`, `types.SystemContext.AuthFilePath`, `SkipTLSVerify(true)`.
- **Dependencies:** Podman registry helper, `go.podman.io/common/pkg/auth`, image bindings.
- **Integration role:** End-to-end validation of auth propagation across multiple image operations.
- **Risks:** External process and registry startup ordering sensitivity is explicitly noted.
- **Study notes:** Good example of constructing temporary auth.json and reusing it across APIs.

## `common_test.go`
- **Purpose:** Shared integration harness for bindings tests (connection setup, API service lifecycle, image cache, helper operations).
- **Important symbols/config:** `bindingTest`, `runPodman`, `startAPIService`, `RestoreImagesFromCache`, `RunTopContainer`, `Podcreate`.
- **Dependencies:** local `podman` binary, env overrides (`PODMAN_BINARY`, `ROOT`, `RUNROOT`, etc.), `gexec`, `specgen`.
- **Integration role:** Core test infrastructure all other files rely on.
- **Risks:** Global cache dir `/tmp/podman/imagecachedir`, fixed wait/retry behavior, hardcoded default binary path.
- **Study notes:** Key file to understand test environment assumptions and command-line flags passed to daemon/client.

## `connection_test.go`
- **Purpose:** Verifies context cancellation behavior in bindings requests.
- **Important symbols/config:** `context.WithCancel`, `system.Version`, `containers.Wait`.
- **Dependencies:** `system`, `containers`, Ginkgo async assertions.
- **Integration role:** Confirms cancellation is surfaced as `ctx.Err()` both pre-request and in-flight.
- **Risks:** Uses sleep to let goroutine issue request before cancel.
- **Study notes:** Clear contract test for cancellation semantics in client-side APIs.

## `containers_test.go`
- **Purpose:** Broad integration coverage for container lifecycle and utility APIs.
- **Important symbols/config:** pause/unpause/stop/remove/kill/wait/top/logs/exists/init/prune/list/update/inspect, status-code checks via `bindings.CheckResponseCode`.
- **Dependencies:** `containers`, `reports`, `types`, `specgen`, `define`.
- **Integration role:** Main regression net for container binding behavior and error mapping.
- **Risks:** Very timing- and state-dependent; large surface increases maintenance cost and potential flakes.
- **Study notes:** Good catalog of expected HTTP-style error outcomes (404/409/500) and filter behavior.

## `create_test.go`
- **Purpose:** Minimal create/start/inspect flow for a container.
- **Important symbols/config:** `containers.CreateWithSpec`, `specgen.NewSpecGenerator`, terminal enabled, name `"top"`.
- **Dependencies:** `containers`, `specgen`.
- **Integration role:** Smoke test for create path correctness.
- **Risks:** Narrow scope; does not cover invalid create options.
- **Study notes:** Basic template for constructing and starting a spec-based container.

## `exec_test.go`
- **Purpose:** Tests `exec` session lifecycle (`ExecCreate`, `ExecStart`, `ExecInspect`) and failure paths.
- **Important symbols/config:** `handlers.ExecCreateConfig.Cmd`, inspect expectations for entrypoint/arguments/exit code.
- **Dependencies:** `containers` exec APIs, API handler config struct.
- **Integration role:** Ensures remote exec behavior is represented correctly in bindings.
- **Risks:** Limited command/error variants (mostly `echo` + missing inputs).
- **Study notes:** Shows inspect fields to assert for finished exec sessions (`Running=false`, `ExitCode=0`).

## `generator_test.go`
- **Purpose:** Validates generated option-builder setters/getters for bindings option structs.
- **Important symbols/config:** `With...` fluent setters, `Get...` accessors, `MatchAllFields`.
- **Dependencies:** `containers` options types, Gomega `gstruct`.
- **Integration role:** Protects generated API ergonomics and pointer field assignment semantics.
- **Risks:** Partial coverage; only a couple structs exercised.
- **Study notes:** Confirms boxed pointer design (`*bool`, `*string`, `*int`) for optional params.

## `images_test.go`
- **Purpose:** Extensive image API integration coverage: inspect/remove/tag/list/exists/load/export/import/history/search/prune/pull/push/build.
- **Important symbols/config:** `images.*` APIs, registry helper for push, progress-writer assertions, filter maps, `Build(..., entities.BuildOptions{})`.
- **Dependencies:** image/container bindings, temp files, registry helper, `define`, `entities`.
- **Integration role:** Primary compatibility suite for image-related remote bindings behavior.
- **Risks:** Network/registry dependence, large mutable state between steps, TODOs indicate known gaps.
- **Study notes:** Captures important contract nuance: image remove may return HTTP 200 with non-zero logical `ExitCode`.

## `info_test.go`
- **Purpose:** Verifies `system.Info` host/store fields and container state counters.
- **Important symbols/config:** `runtime.GOARCH/GOOS`, `info.Store.ImageStore.Number`, container count fields (`Paused/Stopped/Running`).
- **Dependencies:** `system`, `images`, `containers`, `specgen`.
- **Integration role:** Checks consistency between info endpoint and observable runtime/image state.
- **Risks:** Assumes deterministic counts in isolated test environment.
- **Study notes:** Good pattern for validating aggregate metrics against explicit setup actions.

## `manifests_test.go`
- **Purpose:** Tests manifest list lifecycle and operations (create/inspect/delete/add/remove/annotate/push).
- **Important symbols/config:** `manifests.Create/Add/Remove/Annotate/Push`, digest-based remove, `images.PushOptions.WithAll(true)`.
- **Dependencies:** manifests bindings, images bindings, local registry helper.
- **Integration role:** Ensures multi-arch/manifest-oriented bindings work and map failures correctly.
- **Risks:** Registry-dependent push; limited negative coverage for annotate/modify conflicts.
- **Study notes:** Demonstrates digest extraction from `Inspect` for targeted list edits.

## `networks_test.go`
- **Purpose:** Covers network create/inspect/list/remove/prune and filter semantics.
- **Important symbols/config:** `network.CreateWithOptions` (`IgnoreIfExists`), `network.PruneOptions.WithFilters`, force-remove behavior.
- **Dependencies:** `go.podman.io/common/libnetwork/types`, network/container bindings, podman CLI-run containers for “in use” checks.
- **Integration role:** Validates network API behavior including conflict and in-use cases.
- **Risks:** Runtime/network backend variability may affect error/status behavior.
- **Study notes:** Includes explicit prune-filter validation (`label`, `until`) and expected non-pruning scenarios.

## `pods_test.go`
- **Purpose:** End-to-end pod binding coverage: inspect/list/filter/exists/start-stop-restart/prune/top/create-from-spec/conflict handling.
- **Important symbols/config:** `pods.*`, `specgen.PodSpecGenerator`, port conflict check with `utils.GetRandomPort`, `PodConflictErrorModel`.
- **Dependencies:** pods bindings, helper pod/container creation methods, `define` state enums.
- **Integration role:** Core pod behavior regression suite.
- **Risks:** Contains skipped test (`pause/unpause`) signaling known instability; stateful multi-step tests can be brittle.
- **Study notes:** Useful for expected pod state transitions (`Running`/`Exited`) and filter behavior.

## `resource_test.go`
- **Purpose:** Linux-only leak test ensuring bindings calls do not leave file descriptors open.
- **Important symbols/config:** build tag `//go:build linux`, `readProc()` over `/proc/<pid>/fd`, `lsof` snapshots, `CloseIdleConnections`.
- **Dependencies:** OS/procfs, `lsof` binary, `system/images/containers/pods` API calls.
- **Integration role:** Resource hygiene guard for client connection lifecycle.
- **Risks:** Environment-sensitive (requires Linux + lsof), FD list ordering/equality assumptions.
- **Study notes:** Explicitly compares before/after FD inventories to catch transport leaks.

## `secrets_test.go`
- **Purpose:** Tests secret create/inspect/list/remove behavior and duplicate/not-found handling.
- **Important symbols/config:** `secrets.CreateOptions{Name}`, plain-text secret via `strings.NewReader`.
- **Dependencies:** secrets bindings, response-code checks.
- **Integration role:** Basic correctness suite for secret endpoints.
- **Risks:** No label/driver/metadata edge cases covered.
- **Study notes:** Confirms duplicate create rejection and not-found semantics on inspect/remove.

## `system_test.go`
- **Purpose:** Tests system-level endpoints: events stream and system prune interactions across pods/containers/images/volumes.
- **Important symbols/config:** `system.EventsOptions.WithFilters(...).WithStream(false)`, `system.PruneOptions` (`All`, `Volumes`, `Filters`).
- **Dependencies:** `system`, `pods`, `containers`, `volumes`, `reports`.
- **Integration role:** Validates cross-resource cleanup policy and event retrieval.
- **Risks:** Complex shared-state scenarios; prune outcomes sensitive to running/stopped resource mix.
- **Study notes:** Important checks that running-container base image (`alpine`) is not pruned.

## `test_suite_test.go`
- **Purpose:** Ginkgo suite bootstrap for this package.
- **Important symbols/config:** `TestTest`, `RunSpecs`, conditional `logrus.DebugLevel` when `testing.Verbose()`.
- **Dependencies:** Go `testing`, Ginkgo/Gomega, logrus.
- **Integration role:** Entry point wiring and verbosity behavior.
- **Risks:** Minimal.
- **Study notes:** Confirms no custom suite-wide hooks beyond verbose logging.

## `types_test.go`
- **Purpose:** Verifies option serialization (`ToParams`) omits non-query transport-only fields.
- **Important symbols/config:** `PullOptions/PushOptions/SearchOptions`, `manifests.*Options`, `kube.PlayOptions`, expectation that `skiptlsverify` and writers are excluded.
- **Dependencies:** images/manifests/kube bindings option types.
- **Integration role:** Protects request parameter encoding contracts.
- **Risks:** Focused on selected options only; future fields could regress unnoticed.
- **Study notes:** Clarifies distinction between query params vs client-side-only options (e.g., progress writers).

## `volumes_test.go`
- **Purpose:** Tests volume lifecycle (create/inspect/remove/list/prune) including in-use and filter/dry-run behavior.
- **Important symbols/config:** `volumes.RemoveOptions.WithForce`, `volumes.PruneOptions.WithFilters/WithDryRun`, pruning with `"all": "true"`.
- **Dependencies:** volume/container bindings, `reports` helpers, podman CLI for creating container-volume usage.
- **Integration role:** Main volume bindings regression and prune-policy coverage.
- **Risks:** Stateful and timing-dependent; expectations rely on test isolation and anonymous volume behavior.
- **Study notes:** Good reference for label-based prune filters and dry-run semantics (report includes candidate without deletion).

