# Research: sources/virtualization-containers/podman/test/system/950-preexec-hooks.bats

Source group: `group-034878-b3ce26141ef8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/system/800-config.bats`
- **Purpose**: System-level coverage of Podman config resolution and overrides, especially `CONTAINERS_CONF` and `--module` behavior.
- **Important symbols/config**: `CONTAINERS_CONF`, `CONTAINERS_CONF_OVERRIDE`, `XDG_CONFIG_HOME`, module TOML fields (`[containers]`, `[engine]`, `compose_providers`, `env_host`, `privileged`, append semantics via `{append=true|false}`).
- **Dependencies**: `helpers` (`run_podman`, `assert`, `is`, skip helpers), `/proc/$pid/environ` and `/proc/$pid/cmdline` introspection, runtime info from `podman info`.
- **Integration role**: Validates CLI/default config merge semantics, module lookup order, conmon exit-command argument propagation, and push-help defaults derived from config.
- **Risks**: Highly string-sensitive error assertions; Linux `/proc` assumptions; remote/rootless branching can hide regressions in unsupported modes.
- **Study notes**: Good reference for expected precedence rules and module append behavior; includes regression checks for cleanup race (`--rm` + exit-cmd).

## `sources/virtualization-containers/podman/test/system/850-compose.bats`
- **Purpose**: Smoke tests for `podman compose` provider handoff (not deep compose functionality).
- **Important symbols/config**: `PODMAN_COMPOSE_PROVIDER`, `compose_providers`, `compose_warning_logs`, expected env forwarding (`DOCKER_HOST`, `DOCKER_BUILDKIT=0`, `DOCKER_CONFIG`).
- **Dependencies**: `helpers`, fake shell provider script, runtime context from `PODMAN`, remote transport variables.
- **Integration role**: Verifies provider selection precedence (env vs config), argument passthrough, exit code passthrough, and environment shaping for external provider.
- **Risks**: Regex-based output checks can be brittle; socket URL expectations depend on remote transport and `--url` parsing.
- **Study notes**: Clear contract sample for third-party compose providers invoked by Podman.

## `sources/virtualization-containers/podman/test/system/900-ssh.bats`
- **Purpose**: Placeholder/disabled test scaffold for native SSH system connection in remote mode.
- **Important symbols/config**: `setup()` gates on `is_remote`; `PODMAN_ROOTLESS_USER`; `podman --ssh=native system connection add`.
- **Dependencies**: `helpers`, `helpers.network`, host `ssh` binary.
- **Integration role**: Minimal; currently skipped with explicit FIXME comments.
- **Risks**: Effectively no active coverage; documented ambiguity in intended assertion and error messaging.
- **Study notes**: Indicates technical debt area for remote SSH connection testing.

## `sources/virtualization-containers/podman/test/system/950-preexec-hooks.bats`
- **Purpose**: Validates Podman preexec hook gating and hook exit-code behavior.
- **Important symbols/config**: sentinel file `/etc/containers/podman_preexec_hooks.txt`; `PODMAN_PREEXEC_HOOKS_DIR`; hook script returns `42`/`43` based on argv match.
- **Dependencies**: `helpers`, `helpers.network`, passwordless `sudo`, writable hook dir in tmp.
- **Integration role**: Ensures hooks run only when sentinel exists, and are ignored once sentinel is removed.
- **Risks**: Requires elevated host mutation (`/etc/...`), can fail on sudo policy; strong assumption sentinel should never preexist.
- **Study notes**: Useful for understanding deployment safety model: hooks are globally gated by a host-side allow file.

## `sources/virtualization-containers/podman/test/system/README.md`
- **Purpose**: Contributor/operator guide for system tests and helper conventions.
- **Important symbols/config**: naming convention `NNN-name.bats`, recommended fail-fast `00x` run order, helper function contract (`run_podman`, `assert`, `parse_table`, skip helpers).
- **Dependencies**: BATS plus external tools (`jq`, `skopeo`, `openssl`, etc.).
- **Integration role**: Defines expected workflow for writing/debugging tests and interpreting failure logs.
- **Risks**: Some content marked TBD; may lag helper implementation details.
- **Study notes**: Start here for suite mental model; then inspect `helpers.bash` and `helpers.t` for concrete behavior.

## `sources/virtualization-containers/podman/test/system/build-systemd-image`
- **Purpose**: Builds multi-arch Fedora-based `systemd-image` used by systemd-oriented tests.
- **Important symbols/config**: `PODMAN`, date tag `YMD`, reproducibility metadata (`created_at`, `--timestamp`), arch list `amd64 arm64 ppc64le s390x`.
- **Dependencies**: Podman manifest/build support, Git metadata commands, Fedora base image, potential qemu-user-static for emulation.
- **Integration role**: Produces CI test artifact `quay.io/libpod/systemd-image:<YMD>` with systemd and tzdata installed.
- **Risks**: Manual push step; host/toolchain dependence for cross-arch builds.
- **Study notes**: Straightforward pipeline; compare with `build-testimage` for more nuanced reproducibility constraints.

## `sources/virtualization-containers/podman/test/system/build-testimage`
- **Purpose**: Builds main multi-purpose CI test image plus a special zero-padded “nonlocal pull” image tag.
- **Important symbols/config**: dual-stage `Containerfile1/2`, `testimage-id` timestamp pinning, helper scripts (`pause`, `healthcheck`, `bytecheck`), manifest/tag logic for `:YYYYMMDD` and `:0000000X`.
- **Dependencies**: Podman, `skopeo`, `jq`, Alpine per-arch repos (`arm64v8` special case), manifest operations.
- **Integration role**: Central artifact producer for most system tests (`IMAGE` in helpers), with explicit accommodations for history/timestamp tests.
- **Risks**: External registry/tag discovery dependency; cross-arch and timestamp behavior are fragile and carefully worked around.
- **Study notes**: Key file for understanding why certain test expectations (created time, file mtimes, nonlocal pulls) exist.

## `sources/virtualization-containers/podman/test/system/helpers.bash`
- **Purpose**: Core test harness: setup/teardown, command execution, assertions, leak checks, utility helpers.
- **Important symbols/config**: `run_podman`, `assert`, `is` (deprecated), `basic_setup/basic_teardown`, `_prefetch`, `clean_setup`, `leak_check`, image env vars (`IMAGE`, `SYSTEMD_IMAGE`, `PODMAN_NONLOCAL_IMAGE_FQN`), remote transport flags.
- **Dependencies**: BATS runtime variables, `timeout`, `skopeo`, host tooling (`journalctl`, `findmnt`, `openssl`, etc.), shared state files in `$BATS_SUITE_TMPDIR`.
- **Integration role**: Foundation for almost every `.bats` test; enforces command logging, exit-code checks, warning policy, and environment hygiene.
- **Risks**: Large, stateful shell surface; global variables and dynamic function redefinition (`bail-now`) can be hard to reason about; brittle text parsing possible.
- **Study notes**: Highest-priority file to study for test behavior semantics and debugging methodology.

## `sources/virtualization-containers/podman/test/system/helpers.network.bash`
- **Purpose**: Networking utilities for capability checks, address/route extraction, and port allocation/locking.
- **Important symbols/config**: `has_ipv4/has_ipv6`, `random_rfc1918_subnet`, `subnet_in_use` (generated Perl helper), `random_free_port`, `reserve_port`, `port_is_bound/free`.
- **Dependencies**: `ip`, `jq`, `ss`, `shuf`, Perl availability for subnet logic, shared `PORT_LOCK_DIR`.
- **Integration role**: Prevents test collisions and supports network setup across parallel/serial runs.
- **Risks**: Port race windows still possible outside lock scope; parsing assumes Linux tool outputs.
- **Study notes**: `subnet_in_use` implementation is intentionally complex; `helpers.t` includes direct regression coverage for it.

## `sources/virtualization-containers/podman/test/system/helpers.registry.bash`
- **Purpose**: On-demand local authenticated TLS registry lifecycle for login/auth tests.
- **Important symbols/config**: `start_registry`, `stop_registry`, `pause_registry`, `unpause_registry`, `PODMAN_LOGIN_WORKDIR`, auth/cert generation, isolated storage via `podman_isolation_opts`.
- **Dependencies**: `openssl`, `htpasswd`, Podman networking/container runtime, `wait_for_port`, test image registry mirror.
- **Integration role**: Shared infrastructure for tests needing deterministic private registry behavior.
- **Risks**: Concurrency coordination via filesystem flag can still race; cleanup includes unmount heuristics and root/rootless branching.
- **Study notes**: Good example of isolation strategy (`vfs` + dedicated root/runroot/tmpdir) to avoid polluting suite state.

## `sources/virtualization-containers/podman/test/system/helpers.sig-proxy.bash`
- **Purpose**: Common logic for signal-proxy tests: wait for container readiness, signal controller process, verify graceful container exit.
- **Important symbols/config**: `SLEEPLOOP` test payload; `_test_sigproxy(cname, kidpid)`.
- **Dependencies**: `run_podman`, `wait_for_ready`, host `kill`.
- **Integration role**: Encapsulates repetitive timing-sensitive flow for sig-proxy scenarios.
- **Risks**: Polling/timeouts may flake under load; assumes `INT` path outputs `BYE`.
- **Study notes**: Minimal but useful reusable flow for async/signal assertions.

## `sources/virtualization-containers/podman/test/system/helpers.systemd.bash`
- **Purpose**: Systemd-specific wrappers and helpers for rootful/rootless test contexts.
- **Important symbols/config**: `UNIT_DIR` selection, `_DASHUSER`, wrapped `systemctl/journalctl/systemd-run`, `systemctl_start` enhanced diagnostics, `install_kube_template`, `quadlet_to_service_name`.
- **Dependencies**: systemd/journalctl availability, timeout helper, rootless journal behavior detection.
- **Integration role**: Normalizes systemd interactions across environments and improves failure observability.
- **Risks**: Behavior diverges based on journald `--user` support; unit-path assumptions may vary by distro/setup.
- **Study notes**: `quadlet_to_service_name` is a key mapping helper for unit filename-to-service expectations.

## `sources/virtualization-containers/podman/test/system/helpers.t`
- **Purpose**: Regression test script for helper functions outside BATS suite proper.
- **Important symbols/config**: tests for `parse_table`, `dprint`, `remove_same_dev_warning`, `random_free_port`, `subnet_in_use`, `assert`; TAP-like `ok/not ok` output.
- **Dependencies**: sources `helpers.bash` and `helpers.network.bash`; temporary dirs; override of `ip()` during subnet tests.
- **Integration role**: Protects fragile helper logic from silent regressions.
- **Risks**: Custom harness not full BATS; environment assumptions (e.g., port availability) can affect determinism.
- **Study notes**: Best executable spec for edge-case behavior of helper APIs used by many tests.

## `sources/virtualization-containers/podman/test/system/setup_suite.bash`
- **Purpose**: Suite-wide setup/teardown orchestration for all system tests.
- **Important symbols/config**: `setup_suite`, `teardown_suite`, remote transport bootstrap (`REMOTESYSTEM_*`, `gen-tls`, `start-suite-podman-system-service`), registry env priming, leak canary `all-tests-passed`, netns snapshot checks.
- **Dependencies**: `helpers`, `helpers.network`, `helpers.registry`, BATS suite tempdirs, remote service lifecycle.
- **Integration role**: Establishes baseline environment, shared credentials/ports, and end-of-suite leak validation.
- **Risks**: Explicitly notes race in choosing registry port; teardown correctness depends on canary and prior failures.
- **Study notes**: Read alongside `helpers.bash` teardown/leak logic to understand full suite hygiene guarantees.

