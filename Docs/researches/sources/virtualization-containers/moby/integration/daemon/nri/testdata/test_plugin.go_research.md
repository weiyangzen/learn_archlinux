# Research: sources/virtualization-containers/moby/integration/daemon/nri/testdata/test_plugin.go

Source group: `group-032717-bc65d8e273ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/moby/integration/daemon/nri/testdata/test_plugin.go`

- **Purpose**: Minimal NRI test plugin executable used by Moby daemon integration tests. It validates plugin wiring and container env mutation through the NRI stub framework.
- **Important symbols/configuration**:
  - `type config { EnvVar, EnvVal }` with JSON keys `env-var` / `env-val`.
  - `type plugin { stub stub.Stub; cfg config }` stores runtime stub handle and parsed config.
  - `Configure(...)`:
    - If config string is empty: returns event mask `0` (no subscribed events).
    - If non-empty: parses JSON into `p.cfg`; on success subscribes to `CreateContainer` via `api.MustParseEventMask("CreateContainer")`.
  - `CreateContainer(...)`:
    - Always injects env `NRI_TEST_PLUGIN=wozere`.
    - Optionally appends configured env pair from `p.cfg`.
    - Returns `ContainerAdjustment` and empty `ContainerUpdate` list.
  - `main()`:
    - Flags: `-name`, `-idx` for NRI plugin registration identity.
    - Stub options include `WithOnClose(func(){ os.Exit(0) })`, plus optional name/index overrides.
    - Creates stub with `stub.New`, then `Run(context.Background())`; exits `1` on setup/run failure.
- **Dependencies**:
  - `github.com/containerd/nri/pkg/api` for event mask parsing and NRI object types.
  - `github.com/containerd/nri/pkg/stub` for plugin lifecycle/registration mechanics.
  - Standard libs: `context`, `encoding/json`, `flag`, `fmt`, `os`.
- **Integration role**:
  - Acts as deterministic test fixture under `integration/daemon/nri/testdata`, likely launched by tests to verify daemon-to-plugin calls and env propagation behavior.
- **Risks / edge cases**:
  - `MustParseEventMask` will panic if event name is invalid (safe here because constant literal).
  - `pod` and `ctr` params are unused; fixture does not validate input objects.
  - Empty config disables event subscription, so `CreateContainer` may never be invoked in that mode.
  - Hard `os.Exit` on close/error is acceptable for test binary but not reusable library behavior.
- **Study notes**:
  - This file is intentionally narrow: it demonstrates NRI stub bootstrapping, config decoding, event subscription, and a simple container adjustment path with minimal moving parts.

