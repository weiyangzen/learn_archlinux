# Research: sources/virtualization-containers/podman/cmd/rootlessport/wsl_test.go

Source group: `group-034589-f18a1e6c81ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/cmd/rootlessport/main.go`
- **Purpose**
  - Entry point for Podman rootless port forwarding helper on Linux.
  - Orchestrates a parent/child RootlessKit port driver pair across namespaces, publishes mappings, signals readiness, and stays alive until `ExitFD` closes.
- **Important symbols/config**
  - `ReexecChildKey`, `reexecChildEnvOpaque`: reexec contract for child mode and opaque parent state handoff.
  - `loadConfig`: reads JSON from stdin into `rootlessport.Config`; requires `NetNSPath`, `ExitFD`, `ReadyFD`.
  - `parent()`: main lifecycle: create parent driver, spawn child in target netns, wait for init, expose ports, optionally run reload socket (`RootlessCNI`), write ready signal.
  - `child()`: starts child driver from opaque env and exits when stdin closes.
  - `exposePorts` / `validateAndAddPort`: expands mappings/protocol/ranges, validates via `rkportutil`, adds to manager.
  - `serve`/`handler`: unixpacket control endpoint to rebuild all port forwards with a new `childIP`.
- **Dependencies**
  - RootlessKit port APIs: `pkg/port`, `pkg/port/builtin`, `pkg/port/portutil`.
  - Podman common: `types.PortMapping`, `netns`, `rootlessport.Config`, `machine` interaction indirectly through WSL helper.
  - Linux syscalls (`golang.org/x/sys/unix`) and `/proc/self/exe` reexec pattern.
- **Integration role**
  - Sits between Podman networking setup and RootlessKit forwarding backend.
  - Uses FD-based control (`ReadyFD`, `ExitFD`) for synchronization with caller.
  - For rootless bridge mode, provides a per-container socket for dynamic port reload after child IP changes.
- **Risks**
  - Multiple goroutines/channels (`errCh`, `childErrCh`, `quit`) rely on strict lifecycle ordering; easy to introduce deadlocks on refactor.
  - `serve` ignores `Accept` errors silently (intentional after stdio redirection), reducing observability.
  - Rebuild logic in `handler` removes all ports before re-adding; transient failure can leave no active forwards.
  - `strings.SplitSeq` use implies newer Go toolchain requirement.
- **Study notes**
  - Trace happy path: `main -> parent -> RunParentDriver + child reexec -> initComplete -> exposePorts -> ReadyFD`.
  - Understand why stdout/stderr are redirected to `/dev/null` before readiness (SIGPIPE workaround).
  - Review FD semantics in caller process to understand shutdown behavior via `ExitFD`.

### `sources/virtualization-containers/podman/cmd/rootlessport/wsl.go`
- **Purpose**
  - WSL-specific compatibility shim for dual-stack behavior when WSL does not relay IPv4 traffic for dual-stack listeners.
- **Important symbols/config**
  - `splitDualStackSpecIfWsl(spec rkport.Spec) []rkport.Spec`.
  - Only splits when:
    - host type is `machine.Wsl`,
    - protocol is unsuffixed (not already `*4`/`*6`),
    - parent IP is unspecified (`0.0.0.0`/`::`) or IPv6 loopback (`::1`).
  - Produces two specs (`proto4` + `proto6`) and adjusts parent IPs (`127.0.0.1` / `0.0.0.0` / `::`) as needed.
- **Dependencies**
  - `go.podman.io/common/pkg/machine` host type detection.
  - RootlessKit `rkport.Spec`.
- **Integration role**
  - Called during port exposure in `main.go` so each mapping may expand into one or two concrete bindings on WSL.
- **Risks**
  - Behavior depends on machine marker correctness; wrong host detection changes binding semantics.
  - Loopback rewrite to `127.0.0.1` is intentionally “hacky” and could be brittle if WSL networking assumptions change.
- **Study notes**
  - This function is a targeted workaround, not a generic dual-stack policy layer.
  - Check how `machine.HostType()` is sourced/populated in runtime environment.

### `sources/virtualization-containers/podman/cmd/rootlessport/wsl_test.go`
- **Purpose**
  - Table-driven unit tests for WSL dual-stack split behavior.
- **Important symbols/config**
  - `SpecData` test case schema.
  - `TestDualStackSplit` covers split vs non-split cases across host type, protocol suffix, and IP class.
  - `verifySplit` mutates machine marker (`Enabled`, `Type`) to simulate runtime host type.
- **Dependencies**
  - `testify/assert`, RootlessKit `port.Spec`, Podman `machine` marker API.
- **Integration role**
  - Guards `splitDualStackSpecIfWsl` contract used by `exposePorts`.
- **Risks**
  - Global machine marker state is mutated per test case; restoration is manual, not `defer`-based, so early failure/panic could leak state across tests.
  - Local variable named `machine` shadows imported package identifier inside `verifySplit`, which can reduce readability.
- **Study notes**
  - Good coverage of key branch conditions (WSL vs non-WSL, `tcp` vs `tcp4/tcp6`, unspecified vs loopback vs regular IP).
  - If extending logic (e.g., UDP specifics), mirror this table style to preserve clarity.

