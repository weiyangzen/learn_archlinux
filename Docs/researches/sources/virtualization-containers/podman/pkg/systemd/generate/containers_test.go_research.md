# Research: sources/virtualization-containers/podman/pkg/systemd/generate/containers_test.go

Source group: `group-034781-7c4f9d9891bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/systemd/generate/common.go`
- **Purpose**: Shared helpers/constants for systemd unit generation (containers + pods): restart-policy validation, flag filtering, argument escaping, service-name construction, and shared unit header template.
- **Important symbols/config**
  - `minTimeoutStopSec = 60`: base added to container/pod stop timeout for `TimeoutStopSec`.
  - `validateRestartPolicy`: checks against `define.RestartPolicies`.
  - `headerTemplate`: common `[Unit]` header and metadata, including optional template-instance `%I`.
  - Flag sanitizers: `filterPodFlags`, `filterCommonContainerFlags`, `removeSdNotifyArg`, `removeDetachArg`, `removeReplaceArg`.
  - `escapeSystemdArg(s)`: escapes `$`, `%`, and `\`, quotes args with whitespace/tab/quotes.
  - `getServiceName`: avoids leading separator when prefix is empty.
- **Dependencies**: stdlib (`fmt`, `slices`, `strconv`, `strings`) + `pkg/systemd/define`.
- **Integration role**: Core normalization/safety layer used by `containers.go` and `pods.go` before templating commands into unit files.
- **Risks**
  - `argCount` is a hard invariant; if greater than arg slice length, slicing can panic.
  - `removeArg` removes all exact matches, which is intended for `--detach=false/--replace=false` cleanup but broad.
- **Study notes**: Understand `argCount` as “trailing runtime command args to preserve untouched”; this is key to not stripping flags from container entrypoints.

### `sources/virtualization-containers/podman/pkg/systemd/generate/common_test.go`
- **Purpose**: Unit tests for shared flag-filtering and escaping helpers.
- **Important coverage**
  - Pod flag filtering in both `--flag value` and `--flag=value` forms.
  - Preservation of trailing entrypoint args via `argCount`.
  - Container flag stripping (`--rm`, `--cgroups`, `--cidfile`, `--restart`) and non-target flags.
  - Systemd escaping behavior for quotes, tabs, `$`, `%`, backslashes, and JSON-like `--entrypoint`.
- **Dependencies**: `testing`, `testify/assert`.
- **Integration role**: Regression safety for command-rewrite primitives relied on by both pod/container unit generation.
- **Risks/gaps**
  - No direct negative tests for invalid `argCount`.
  - Helpers `removeDetachArg/removeReplaceArg/removeSdNotifyArg` are not directly tested here (covered indirectly elsewhere).

### `sources/virtualization-containers/podman/pkg/systemd/generate/containers.go`
- **Purpose**: Build container systemd units from live container metadata and generation options (`--new`, template mode, restart options, custom deps/env).
- **Important symbols/config**
  - `containerInfo`: full template data model (service metadata, envs, commands, deps, timeouts, pod linkage).
  - `containerTemplate`: service body with conditional sections (deps, envs, restart tuning, PID, notify).
  - `ContainerUnit`: public entry point (`generateContainerInfo` + `executeContainerTemplate`).
  - `generateContainerInfo`: pulls config/runtime details, validates conmon PID path, rejects init containers, sets runroot and defaults.
  - `executeContainerTemplate`: heavy logic:
    - validates restart policy,
    - constructs default start/stop commands,
    - for `options.New`: reconstructs `podman run` from original create command, strips conflicting flags, enforces detach/replace/sdnotify semantics, maps env passthrough vars, supports template unit instance naming (`%i`),
    - computes `TimeoutStopSec = 60 + StopTimeout`,
    - two-pass template execution with custom delimiters `{{{{` `}}}}`.
- **Dependencies**
  - Podman internals: `libpod`, `libpod/define`, `entities.GenerateSystemdOptions`, `pkg/systemd/define`, `version`.
  - CLI parsing: `spf13/pflag`.
  - Logging/template/time/OS stdlib + `logrus`.
- **Integration role**
  - Main container-side generator used standalone and from pod unit generation (`PodUnits` sets `info.Pod` and reuses this path).
- **Risks**
  - Best-effort parsing of historical `CreateCommand`; malformed or script-generated commands can fail or produce imperfect units.
  - Logic assumes `run`/`create` token exists in create command.
  - Uses unsigned timeout with template condition `ge .StopTimeout 0` (always true).
  - Behavior differs significantly under `--new` (notify type, no PIDFile, cidfile-based lifecycle), so option handling is critical.
- **Study notes**
  - Focus on `--new` path: flag parsing (`SetInterspersed(false)`), forced `--sdnotify=conmon` for `ignore`, and `--replace` injection for named containers.

### `sources/virtualization-containers/podman/pkg/systemd/generate/containers_test.go`
- **Purpose**: Extensive golden-style coverage of container unit rendering and edge-case command rewriting.
- **Important coverage**
  - Restart-policy validation.
  - Non-`--new` vs `--new` output differences.
  - Custom dependency fields (`Wants/After/Requires`, `BoundToServices`).
  - `--sdnotify` variants, detach variants (`-d`, `--detach`, `--detach=false`, repeated forms), replace semantics.
  - Root flags propagation, pod-id-file injection for pod-member containers.
  - Special-char escaping (`$`, `%`, `\`), env passthrough and explicit env variable rendering.
  - Template unit mode (`@.service`, `%i` name suffixing).
  - No-header behavior and `RestartSec`.
- **Dependencies**: `testing`, `fmt`, `strings`, `testify/assert`, `entities`, `define`.
- **Integration role**: Contract tests for stable generated unit text; effectively executable spec for compatibility.
- **Risks/gaps**
  - Very string-exact tests can be brittle to harmless formatting changes.
  - Limited explicit error-path assertions compared to large happy-path matrix.

### `sources/virtualization-containers/podman/pkg/systemd/generate/pods.go`
- **Purpose**: Generate a pod systemd unit plus per-container units within pod dependency topology.
- **Important symbols/config**
  - `podInfo`: pod unit template model (infra container identity, pod ID/PID files, root flags, required services, lifecycle commands).
  - `podTemplate`: unit template including required service ordering (`Wants` + `Before`) and user dependencies.
  - `PodUnits`:
    - rejects `--template` for pods,
    - requires infra container,
    - builds container graph via `libpod.BuildContainerGraph`,
    - maps container deps into `BoundToServices`,
    - renders pod unit then each container unit (container path reuses `executeContainerTemplate`).
  - `generatePodInfo`: infra-driven defaults; handles naming and `--new` create-command requirement.
  - `executePodTemplate`: default vs `--new` command assembly, injects ID/PID file flags, optional `--replace`, default `--exit-policy=stop` if absent, two-pass template render.
  - `hasPodExitPolicy`: guard to avoid duplicate exit-policy injection.
- **Dependencies**
  - Similar stack as containers: `libpod`, `entities`, `define`, `version`, `pflag`, `logrus`, stdlib.
- **Integration role**
  - Orchestrator across pod + container units; ensures systemd ordering reflects libpod container dependency graph.
- **Risks**
  - `--template` unsupported for pods (hard error path).
  - `--new` requires reliable pod create command format (`pod create` detection).
  - Empty `RequiredServices` yields explicit empty `Wants=`/`Before=` lines in output.
- **Study notes**
  - Key distinction: pod service is infra-container anchored; other container services bind/order against either infra service or sibling services based on graph deps.

### `sources/virtualization-containers/podman/pkg/systemd/generate/pods_test.go`
- **Purpose**: Golden tests for pod unit rendering and helper behavior.
- **Important coverage**
  - `hasPodExitPolicy` detection.
  - Restart-policy validation for pod path.
  - Pod unit output with/without header, prefix variations, custom dependency directives.
  - `--new` behavior: synthesized `ExecStartPre pod create`, root-arg propagation, `--replace=false` normalization to `--replace`, preserving explicit exit policy, handling braces in labels, stripping existing infra/pod ID file flags.
  - `RestartSec` and no-name pod creation cases.
- **Dependencies**: `testing`, `testify/assert`, `entities`.
- **Integration role**: Validates pod generator output contract and command-rewrite invariants, complementing container-side tests.
- **Risks/gaps**
  - Similar brittleness from full-string assertions.
  - Limited direct coverage of `PodUnits` graph traversal behavior (most tests target `executePodTemplate` in isolation).

