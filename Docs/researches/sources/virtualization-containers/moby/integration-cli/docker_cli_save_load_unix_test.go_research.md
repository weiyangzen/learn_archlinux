# Research: sources/virtualization-containers/moby/integration-cli/docker_cli_save_load_unix_test.go

Source group: `group-032695-37d7f23a5ee6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_rmi_test.go`

**Purpose**
- Integration coverage for `docker rmi` behavior across tags, image IDs, force-delete rules, running/stopped containers, parent/child image relationships, and error-message contracts.

**Important symbols / configuration**
- Suite: `DockerCLIRmiSuite` with shared lifecycle hooks (`TearDownTest`, `OnTimeout`) delegated to `DockerSuite`.
- Helpers heavily used: `cli.DockerCmd`, `dockerCmdWithError`, `inspectField`, `runSleepingContainerInImage`, `getIDByName`.
- Env gates / platform checks: `testEnv.DaemonInfo.OSType == "windows"`, `skip.If(...UsingSnapshotter())`.
- Assertions depend on exact CLI/daemon text (e.g., conflict and force-delete strings).

**Dependencies**
- Internal test packages: `integration-cli/cli`, `integration-cli/cli/build`.
- Assertion stack: `gotest.tools` (`assert`, `cmp`, `icmd`, `skip`).
- ID formatting dependency: `stringid.TruncateID`.

**Integration role**
- Validates user-facing deletion semantics and safety boundaries:
  - cannot delete in-use images (especially running containers),
  - tag vs image-ID delete differences,
  - force flag behavior with multi-repo tags,
  - preservation/removal of tags and image presence in `docker images`.

**Risks / fragility**
- Many checks assert exact error substrings; prone to break on wording changes.
- Several tests are explicitly skipped/fixed-broken (BuildKit/snapshotter behavior drift).
- Line-count-based image list assertions (`strings.Count("\n")`) are brittle to output format changes.

**Study notes**
- Good map of historical regressions (`#14116`, `#13422`, `#18873`) and expected conflict precedence rules.
- Useful for understanding “untag vs delete image object” behavior in multi-tag scenarios.

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_run_test.go`

**Purpose**
- Large end-to-end matrix for `docker run` CLI behavior: process lifecycle, exit codes, I/O/TTY, networking modes, links, DNS, mounts/volumes, permissions/capabilities, cgroups/resource flags, security flags, restart/autoremove, and Windows-specific options.

**Important symbols / configuration**
- Suite: `DockerCLIRunSuite` (`TearDownTest`, `OnTimeout` via `DockerSuite`).
- Central helpers: `cli.DockerCmd`, `dockerCmdWithError`, `inspectField`, `inspectFieldJSON`, `waitInspect`, `runSleepingContainer`, `testRequires`.
- Broad use of gates:
  - platform: `DaemonIsLinux` / `DaemonIsWindows`,
  - environment: `testEnv.IsLocalDaemon`, `Network`, `NotUserNamespace`,
  - feature toggles: `UserNamespaceROMount`, AppArmor-related checks, API version env overrides.

**Dependencies**
- Docker API/client types (`client`, `network.PortMap`) for deep inspection.
- Test infra (`daemon`, `testdaemon`, `fakecontext`, `specialimage`, `poll`, `icmd`).
- Host integration deps: `os/exec`, `/proc`, filesystem manipulation, socket binding.

**Integration role**
- Acts as legacy compatibility/specification suite for real CLI+daemon interactions.
- Confirms command-line flag semantics and conflict detection across many permutations.
- Guards historical regressions for mount ordering, net namespace sharing, `--rm`, DNS handling, startup failures/leak prevention.

**Risks / fragility**
- Very environment-sensitive (kernel features, AppArmor/seccomp, cgroups mode, host DNS, network access).
- Many assertions depend on exact stderr/output text and specific exit codes.
- Some tests manipulate host state (`/etc/resolv.conf`, host ports); higher flake/side-effect risk.
- Contains known skips / FIXME paths (BuildKit/cgroupsv2/containerd migration gaps).

**Study notes**
- This file is effectively behavioral documentation for `docker run`.
- Pay attention to tests around conflicting options (`--net=container` with DNS/ports, `-a` with `-d`) and readonly-rootfs exceptions for network files.

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_run_unix_test.go`

**Purpose**
- Unix-only extensions for `docker run`: PTY attach/detach flows, cgroup tunables, seccomp/AppArmor behavior, tmpfs/sysctl handling, device semantics, capability effects, and no-new-privileges checks.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- PTY-driven interaction via `github.com/creack/pty` for realistic attach/detach tests.
- Security test tooling:
  - seccomp profile JSON generation and load,
  - `ensureSyscallTest` / `ensureNNPTest` fixtures,
  - apparmor/seccomp feature gates.
- Resource checks rely on cgroup file reads and inspect fields.

**Dependencies**
- Linux host primitives: `syscall.Stat_t`, mount operations, `/proc` and `/sys/fs/cgroup`.
- Seccomp profile source: `github.com/moby/profiles/seccomp`.
- Shared test utilities (`cli`, `testutil`, `skip`, `icmd`).

**Integration role**
- Verifies Unix kernel/runtime contract as exposed by Docker CLI flags.
- Cross-validates flag-to-kernel effect (e.g., cpu quota, blkio, pids, tmpfs options, seccomp denials).

**Risks / fragility**
- Strongly kernel/config dependent (cgroup v1 vs v2, seccomp/apparmor availability, userns behavior).
- Multiple tests carry `FIXME` skips for cgroupsv2 or validation differences.
- PTY timing-sensitive paths can be flaky under load.

**Study notes**
- Good source for security posture expectations (default seccomp/AppArmor, capability drop behavior).
- Highlights precedence and validation edge cases (`--cpus` vs `--cpu-quota/--cpu-period`, invalid detach keys).

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_save_load_test.go`

**Purpose**
- Integration coverage for `docker save`/`docker load`: archive structure, tag/ID semantics, multi-name saves, parent relationships, error paths, and snapshotter differences.

**Important symbols / configuration**
- Suite: `DockerCLISaveLoadSuite` with shared teardown/timeout delegation.
- Core helpers: `RunCommandPipelineWithOutput`, `deleteImages`, `loadSpecialImage`, `inspectField`.
- Snapshotter-aware branches (`testEnv.UsingSnapshotter()`) change expected archive files and metadata comparison behavior.

**Dependencies**
- Docker image inspect API structs: `image.InspectResponse`.
- External tooling in tests: `xz`, `gzip`, `tar`, `grep`.
- Internal test image fixture: `specialimage.EmptyFS`.

**Integration role**
- Ensures archive import/export preserves intended identity/metadata behavior and emits correct user-facing load messages.
- Covers important negative paths (`No such image`, malformed stdin streams, legacy/unsupported archive cases).

**Risks / fragility**
- Depends on host binaries (`xz/gzip/tar/grep`) and Unix-like command pipelines.
- Some tests intentionally document broken/legacy behavior and are skipped.
- Deep equality of inspect output can drift with backend changes (handled partially for snapshotter metadata).

**Study notes**
- Useful reference for how save/load differs when input is image ID vs tagged name.
- Parent linkage test documents graphdriver-era semantics not supported in containerd snapshotter mode.

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_save_load_unix_test.go`

**Purpose**
- Unix-only save/load behavior focused on stdin/stdout/TTY semantics and progress messaging.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- PTY usage (`pty.Open`) to verify TTY protection behaviors:
  - `docker save` refusing TTY output,
  - `docker load` failing on empty stdin.
- Additional test for load conflict/progress message when image tag already exists.

**Dependencies**
- `os/exec`, `context.WithTimeout`, `icmd` for command orchestration.
- Shared save/load helpers and `testEnv` snapshotter guard.

**Integration role**
- Validates CLI UX safeguards around stream handling and interactive misuse.
- Confirms save/load roundtrip via file/stdin path keeps image identity.

**Risks / fragility**
- TTY and timing-based checks can be flaky.
- Progress text assertions may break with wording/output format changes.
- One test skipped for snapshotter TODO.

**Study notes**
- Captures subtle CLI ergonomics not covered by pure API tests (refusal messages, empty stdin diagnostics).

---

## FILE: `sources/virtualization-containers/moby/integration-cli/docker_cli_search_test.go`

**Purpose**
- Coverage for `docker search` command behavior against central registry: baseline results, filters, invalid filter handling, and `--limit` constraints.

**Important symbols / configuration**
- Suite: `DockerCLISearchSuite` with standard `DockerSuite` teardown/timeout hooks.
- Uses `cli.DockerCmd` and `dockerCmdWithError` with line-count and prefix checks to validate output filtering.
- Filter cases: `stars`, `is-official`, `is-automated`; limit cases include boundary checks.

**Dependencies**
- Network/registry availability is implicit (central registry query).
- Assertions via `gotest.tools/assert`.

**Integration role**
- Ensures user-visible search filtering/format behavior and error handling remain stable.
- Protects against regressions in filter parsing and limit enforcement.

**Risks / fragility**
- External dependency on live registry content and ranking; output-sensitive checks may drift.
- Existing note indicates inconsistency for negative limit handling (`-1`) vs expected validation.

**Study notes**
- This is partly a contract test for CLI output shape, not just API correctness.
- Keep in mind these tests are sensitive to registry-side data changes.

