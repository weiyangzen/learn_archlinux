# Research: sources/virtualization-containers/moby/integration/config/config_test.go

Source group: `group-032710-1cd3044e474b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/config/config_test.go`

**Purpose**
- End-to-end integration coverage for Swarm Config APIs and runtime behavior: create/list/inspect/update/remove, filter semantics, ID/name resolution, and templated config rendering inside service tasks.

**Important symbols / configuration**
- `TestConfigInspect`: verifies `ConfigInspect` returns expected spec name and that `result.Raw` JSON round-trips to `swarmtypes.Config`.
- `TestConfigList`: validates empty list, creation of two configs, and filters (`name`, `id`, `label`, `label=key=value`).
- `createConfig(...)`: shared helper around `ConfigCreate`; asserts non-empty returned ID.
- `TestConfigsCreateAndDelete`: delete flow, not-found error shape (`cerrdefs.IsNotFound` + message contains identifier), and label persistence.
- `TestConfigsUpdate`: verifies updates by full ID, full name, and ID prefix; confirms daemon rejects data mutation (`only updates to Labels are allowed`).
- `TestTemplatedConfig`: creates secret + referenced config + templated config (`Templating: Driver{Name:"golang"}`), mounts into a Swarm service, checks rendered file content and tmpfs mount behavior.
- `TestConfigCreateResolve` (Linux-only): regression for identifier resolution ambiguity (name equal to another config’s ID), ensuring remove lookup rules are strict.
- `configNamesFromList`: normalized comparison helper (extract names + sort).

**Dependencies**
- Moby client API types/options: `client.Config*`, `client.SecretCreateOptions`, `swarmtypes.*`.
- Swarm integration harness: `integration/internal/swarm` (`NewSwarm`, service/task helpers, exec helpers, polling checks).
- Test infra: `testutil.StartSpan`, `skip.If`, `poll.WaitOn`, `gotest.tools/assert/cmp`.
- Stream decode for exec output: `stdcopy.StdCopy`.
- Error typing: `containerd/errdefs`.

**Integration role**
- Acts as behavioral contract tests between Docker client calls and Swarm manager/runtime implementation.
- Protects API matching for CLI/user expectations around identifier lookup, immutable fields, and filtering.
- Validates runtime config templating pipeline (secret/config references + mount semantics), not just control-plane metadata.

**Risks / fragility points**
- Environment-sensitive: most tests skip on Windows; some are Linux-only.
- Templated config test depends on service scheduling and task startup timing (`1m` timeout); potential CI flake under load.
- Assertions rely on specific daemon error text fragments (could break if wording changes).
- Prefix-ID update/remove behavior is intentional but can be sensitive to future lookup-rule changes.

**Study notes**
- Cross-read Swarm helper implementations used here (`CreateService`, `ExecTask`, task polling) to understand orchestration assumptions.
- Compare with daemon-side config update/remove resolution logic to map each assertion to backend code path.
- Use this file as reference when changing config API semantics, especially label-only updates and ID/name disambiguation.

## FILE: `sources/virtualization-containers/moby/integration/config/main_test.go`

**Purpose**
- Test-suite bootstrap for `integration/config`: initialize tracing + execution environment once, enforce image prerequisites, and provide per-test context/cleanup wrapper.

**Important symbols / configuration**
- Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
- `TestMain`:
- `testutil.ConfigureTracing()` + root OTel span.
- `environment.New(ctx)` to detect test daemon environment.
- `environment.EnsureFrozenImagesLinux(ctx, testEnv)` to precondition Linux image state.
- `testEnv.Print()` then `m.Run()`, status propagation to span, shutdown, `os.Exit(code)`.
- `setupTest(t)`:
- Creates child span (`testutil.StartSpan`).
- Applies environment guards (`environment.ProtectAll`).
- Registers cleanup via `testEnv.Clean(ctx, t)`.

**Dependencies**
- Internal test infra: `internal/testutil`, `internal/testutil/environment`.
- OpenTelemetry: `otel`, `codes`.
- Standard `testing`, `context`, `os`.

**Integration role**
- Provides consistent lifecycle and isolation guarantees for all config integration tests.
- Centralizes environment protection/cleanup, reducing per-test boilerplate and contamination across tests.
- Connects integration tests to tracing for debuggability in CI.

**Risks / fragility points**
- `panic` on environment init/precondition failure stops entire package test run immediately.
- Correctness depends on `ProtectAll`/`Clean` semantics; if those drift, tests may leak state.
- Linux image freezing precondition may fail in constrained CI environments.

**Study notes**
- If adding new tests, always use `setupTest(t)` rather than raw contexts.
- For failures before `m.Run`, inspect `TestMain` preconditions first (environment discovery and frozen-image check).
- Tracing span status is used as failure signal; useful when correlating CI logs with test setup failures.

