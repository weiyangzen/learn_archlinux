# Research: sources/virtualization-containers/podman/test/system/221-healthcheck-transient.bats

Source group: `group-034876-f34d25f2be56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/system/220-healthcheck.bats`
- **Purpose:** End-to-end system tests for Podman healthcheck behavior: status transitions, failure actions, wait conditions, logging destinations, log retention limits, startup healthchecks, and error paths.
- **Important symbols/config:** `_check_health` (event-driven health-state verifier with timeout), `_create_container_with_health_log_settings`, `_check_health_log`; key flags include `--health-*`, `--health-on-failure`, `--health-log-destination`, `--ignore-result`.
- **Dependencies:** `helpers`, `helpers.systemd`, `run_podman`, `systemctl`, `journalctl`, `jq`, `timeout`, shell regex assertions.
- **Integration role:** Verifies interaction across Podman health subsystem, systemd timer/service units for periodic checks, event stream reporting, and cleanup/no-leak guarantees (including regression checks for linked issues).
- **Risks:** Timing-sensitive/event-order flakes; regex-based assertions can mask subtle mismatches; behavior varies under remote/rootless/journald availability.
- **Study notes:** Focus on health state machine (`starting/healthy/unhealthy/stopped`), failure policy semantics (`none/kill/restart/stop`), and how systemd units are created/cleaned around healthcheck scheduling.

### `sources/virtualization-containers/podman/test/system/221-healthcheck-transient.bats`
- **Purpose:** Validates healthcheck behavior when containers run with `--transient-store`.
- **Important symbols/config:** Test `podman healthcheck --transient-store`; teardown forcibly removes transient-store containers.
- **Dependencies:** `helpers`, `helpers.systemd`, `systemctl`, local-only mode (`skip_if_remote`).
- **Integration role:** Ensures generated systemd healthcheck units include `--transient-store=true`, so healthcheck subprocesses read the correct volatile DB.
- **Risks:** Coupled to exact systemd command-line content; local-only behavior means remote transport coverage is intentionally absent.
- **Study notes:** Useful for understanding store selection propagation into spawned healthcheck commands.

### `sources/virtualization-containers/podman/test/system/250-systemd.bats`
- **Purpose:** Broad validation of `podman generate systemd` and resulting unit behavior for containers/pods/templates/autoupdate/restart semantics.
- **Important symbols/config:** `service_setup`, `service_cleanup`, `mv-safely`; verifies restart policy translation, env passing, template constraints, kube template service behavior, deprecation output, cgroup/rootless netns behavior.
- **Dependencies:** `helpers`, `helpers.systemd`, `helpers.network`, systemd lifecycle commands.
- **Integration role:** Main regression harness for Podman↔systemd generated unit compatibility and service lifecycle correctness.
- **Risks:** Heavy dependence on systemd state transitions and timing; rootless/runtime-specific branches (`crun`, pasta/netns) can be flaky across distros.
- **Study notes:** Map tests by feature area: generate output correctness, unit activation semantics, template rules, autoupdate labels, and kill/timeout propagation.

### `sources/virtualization-containers/podman/test/system/251-system-service.bats`
- **Purpose:** Tests `podman system service` endpoint parsing, transport behavior, hijack/streaming, survival semantics, and TLS validation/error handling.
- **Important symbols/config:** `_podman_system_service` launcher via `systemd-run`; many negative TLS cases (`--tls-key`, `--tls-cert`, `--tls-client-ca`) and expected failure strings.
- **Dependencies:** `helpers`, `helpers.systemd`, `helpers.network`, local-only API service tests.
- **Integration role:** Ensures API server startup and security controls are enforced before higher-level remote/client tests run.
- **Risks:** Assertion strings are tightly coupled to error text from TLS stack/Go runtime; can break with wording changes.
- **Study notes:** Read as a matrix: endpoint scheme validation, basic transport behavior, then TLS config hardening.

### `sources/virtualization-containers/podman/test/system/252-quadlet.bats`
- **Purpose:** Large integration suite for Quadlet conversion and runtime behavior across `.container/.volume/.network/.kube/.pod/.image/.artifact/.build` with systemd.
- **Important symbols/config:** `run_quadlet`, `service_setup`, `service_cleanup`, `wait_for_journal`, secret helpers; validates dependency wiring, template instances, SELinux labels, rootfs, drop-ins, image/artifact pull flows, kube exit propagation.
- **Dependencies:** `helpers`, `helpers.network`, `helpers.registry`, `helpers.systemd`, journald availability, executable `$QUADLET`.
- **Integration role:** Primary contract test for Quadlet-to-systemd translation fidelity and generated unit operational correctness.
- **Risks:** Very timing-sensitive (journal visibility, short-lived services); wide surface area means high maintenance when unit-generation details evolve.
- **Study notes:** Best studied by resource type and dependency model: unit generation correctness first, then runtime state/lifecycle, then advanced features (drop-ins, image/artifact/build chains).

### `sources/virtualization-containers/podman/test/system/253-podman-quadlet.bats`
- **Purpose:** CLI-level tests for `podman quadlet` verbs (`install/list/ls/print/cat/rm`) including filters, formatting, reload behavior, app grouping, URL install, replace semantics.
- **Important symbols/config:** `get_quadlet_install_dir`; checks `.app` tracking files and systemd unit visibility with/without daemon reload.
- **Dependencies:** `helpers`, `helpers.network`, `helpers.registry`, `helpers.systemd`, local systemd filesystem paths.
- **Integration role:** Validates user-facing management workflow for installed quadlets (distinct from raw quadlet conversion tests).
- **Risks:** Path and status expectations differ rootless/rootful; table/text output assertions may break on formatting changes.
- **Study notes:** Separate concerns: install/remove semantics, list/filter/format UX, and file tracking (`.app`) correctness.

### `sources/virtualization-containers/podman/test/system/254-podman-quadlet-multi.bats`
- **Purpose:** Tests multi-document `.quadlets` install flow, parsing boundaries (`---`), required `FileName` metadata, and app-scoped lifecycle.
- **Important symbols/config:** `get_quadlet_install_dir`; validates that mixed assets + multiple quadlet units are tracked under one `.app`.
- **Dependencies:** `helpers`, `helpers.systemd`.
- **Integration role:** Covers batch/application packaging behavior for quadlet installation, including atomic app-level removal by removing one member.
- **Risks:** Parser strictness around comments/empty sections can regress; app ownership semantics are fragile if tracking file format changes.
- **Study notes:** Treat as parser + ownership tests: section extraction, naming, tracking, and grouped cleanup.

### `sources/virtualization-containers/podman/test/system/255-auto-update.bats`
- **Purpose:** Systemd-driven auto-update test suite for policies (`image/registry/local/disabled`), rollback behavior, authfile precedence, pod/kube service integration, and timer-triggered updates.
- **Important symbols/config:** `generate_service`, `_wait_service_ready`, `_confirm_update`; label-based policy and authfile controls.
- **Dependencies:** `helpers`, `helpers.network`, `helpers.registry`, `helpers.systemd`, unit-file generation and journal checks.
- **Integration role:** Verifies the full update pipeline: image change detection, unit restart, rollback on failure, and behavior in dependent services/pods.
- **Risks:** Highly asynchronous; relies on image/tag churn and registry behavior; can flake under load during restart windows.
- **Study notes:** Follow update lifecycle phases: detect pending -> execute update -> confirm container image/ID change -> rollback path validation.

### `sources/virtualization-containers/podman/test/system/260-sdnotify.bats`
- **Purpose:** Validates sdnotify modes (`ignore`, `conmon`, `container`, `healthy`) and kube/service-container notification/exit propagation behavior.
- **Important symbols/config:** `_start_socat`, `_stop_socat`, `_assert_mainpid_is_conmon`; captures raw NOTIFY_SOCKET traffic (`MAINPID`, `READY`, `EXTEND_TIMEOUT_USEC`).
- **Dependencies:** `helpers`, `helpers.network`, `helpers.registry`, systemd presence, `crun` runtime, `socat`.
- **Integration role:** Critical contract tests for readiness signaling between Podman/conmon/container/systemd.
- **Risks:** Socket/log timing races; process cleanup sensitivity (background socat/pkill) and runtime-specific assumptions.
- **Study notes:** Key concept is who owns readiness signal in each mode and how main PID is selected/proxied.

### `sources/virtualization-containers/podman/test/system/270-socket-activation.bats`
- **Purpose:** Tests Podman API service started via systemd socket activation, including rootless pause/ns-handle disruption scenarios.
- **Important symbols/config:** Dynamically generated `.service`/`.socket` units; `_PING` via curl over unix socket.
- **Dependencies:** `helpers`, `helpers.registry`, `helpers.systemd`, systemd unit management.
- **Integration role:** Ensures API availability and resilience when activation happens on-demand, even after pause-process disruptions.
- **Risks:** Rootless namespace internals are brittle; test manipulates low-level pause/ns files.
- **Study notes:** Good reference for custom socket-activated unit composition (`ListenStream`, short service timeout).

### `sources/virtualization-containers/podman/test/system/271-tcp-cors-server.bats`
- **Purpose:** Verifies TCP API service CORS header behavior and security warning logging.
- **Important symbols/config:** `system service --cors="*"` vs default; asserts `Access-Control-Allow-Origin` presence/absence.
- **Dependencies:** `helpers`, `helpers.network`, curl verbose output parsing.
- **Integration role:** Confirms HTTP-level API response headers align with CLI config and that insecure TCP usage warns users.
- **Risks:** Header parsing depends on curl output format; timing around background service startup/kill.
- **Study notes:** Small, focused check for API gateway/browser-facing behavior.

### `sources/virtualization-containers/podman/test/system/272-system-connection.bats`
- **Purpose:** Remote-only tests for `podman system connection`/`context` management and connection-selection precedence.
- **Important symbols/config:** `run_podman_remote` strips CI-injected `--url`; tests add/ls/use/rm, tcp/tls/mtls/ssh, env-vs-CLI priority.
- **Dependencies:** `helpers`, `helpers.network`, remote execution environment with TLS fixtures and optional ssh-agent.
- **Integration role:** Validates remote client UX and correctness of connection resolution logic.
- **Risks:** Environment-sensitive (ssh availability, socket defaults, mount cleanup quirks); regex checks for transport-specific errors.
- **Study notes:** Priority model at end is key: CLI flags > env vars > active service config > fallback URI.

### `sources/virtualization-containers/podman/test/system/273-remote-spot-check.bats`
- **Purpose:** Transport smoke tests for remote connectivity (`unix`, `tcp`, `tls`, `mtls`) including streaming command behavior.
- **Important symbols/config:** Starts user-level system service per transport; checks both `CONTAINER_HOST` env and `--url` flag.
- **Dependencies:** `helpers`, `helpers.systemd`, `helpers.network`, TLS cert fixtures.
- **Integration role:** Fast sanity layer confirming remote data path works across supported transports.
- **Risks:** Certificate/port setup or user-systemd instability can cause broad failures; mainly smoke-level coverage.
- **Study notes:** Useful as a minimal connectivity matrix before deeper remote suites.

### `sources/virtualization-containers/podman/test/system/280-update.bats`
- **Purpose:** Tests `podman update` for cgroup resource flags, restart policy changes, healthcheck update flags, device validation, and ulimit updates.
- **Important symbols/config:** Big table-driven cgroup assertions (`cpu`, `memory`, `io`), loop device setup for block-device tests, healthcheck flag matrix, `--ulimit` behavior including `host` and `-1`.
- **Dependencies:** `helpers`, host cgroup layout (`v1/v2`), root/rootless differences, `losetup` for block-device coverage.
- **Integration role:** Ensures runtime-mutability of container settings and guardrails against invalid updates.
- **Risks:** Kernel/distro cgroup file differences and scheduler-specific files (`io.bfq.weight`) can skip or flake tests; restart-required semantics for some updates can be overlooked.
- **Study notes:** Read in three layers: cgroup writes, config-field mutations (`inspect`), and behavioral confirmation after restart.

