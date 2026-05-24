# Research: sources/desktop/qtbase/mkspecs/features/data/testserver/docker-compose-common.yml

Source group: `group-013793-f3a407a303bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/features/data/testserver/Dockerfile`

### Purpose
Template multi-stage Dockerfile for Qt testserver setup. It takes a pre-provisioned base image and overlays shared/service test assets plus runtime startup behavior.

### Important symbols / configuration
- `ARG provisioningImage` + `FROM $provisioningImage as testserver_tier2`
  - Build is parameterized by an externally supplied base image.
- `ARG serviceDir`, `ARG shareDir=$serviceDir`
  - Controls which service data is copied and where it is merged.
- `COPY $serviceDir $shareDir service/`
  - Merges service-specific + shared data into `service/` in image.
- `startup.sh` generated in `RUN echo ... > startup.sh`
  - Executes all command args (`for RUN_CMD; do $RUN_CMD; done`)
  - Restarts `dbus` and `avahi-daemon`
  - Sleeps forever (`sleep infinity`) to keep container alive.
- Avahi rewrite:
  - `domain-name=${test_domain:-test-net.qt.local}`
  - `publish-aaaa-on-ipv4=no`
  - `use-ipv6=no`
  - Targets `/etc/avahi/avahi-daemon.conf`.

### Dependencies
- Docker build-time args supplied by compose.
- Base image must contain:
  - `bash`, `service` command
  - `dbus` and `avahi-daemon` services
  - `/etc/avahi/avahi-daemon.conf`.
- Uses `sed` with expected default config line patterns.

### Integration role
Acts as shared build layer for module-specific testserver images. It standardizes startup behavior and network discovery configuration across services while allowing per-service data injection.

### Risks
- Fragile `sed` replacements if upstream avahi config format changes.
- Startup script depends on SysV-style `service`; may fail on minimal/non-init images.
- `sleep infinity` hides process-exit signals from actual service commands unless monitored elsewhere.
- IPv6 explicitly disabled; may mask issues in IPv6-capable test environments.

### Study notes
- The design assumes Compose-driven parameterization rather than standalone Dockerfile use.
- Comment explicitly ties IPv6 disablement to Windows connection instability mitigation.

---

## FILE: `sources/desktop/qtbase/mkspecs/features/data/testserver/docker-compose-common.yml`

### Purpose
Shared Compose v2.1 template for Qt testserver services, intended to be extended by module-local `docker-compose.yml` files.

### Important symbols / configuration
- `version: '2.1'`
  - Chosen to support `extends` behavior referenced in comments.
- `x-services: &default-service`
  - Reusable anchor defining common service config:
    - `domainname: ${TEST_DOMAIN}`
    - shared Docker build context + Dockerfile path `${SHARED_DATA}/Dockerfile`
    - build arg `test_domain: ${TEST_DOMAIN}`
    - `entrypoint: ./startup.sh`
- `services.bridge-network: *default-service`
  - Default bridged network variant.
- `services.host-network`
  - Inherits default (`<< : *default-service`)
  - `network_mode: "host"`
  - `extra_hosts`: maps `qt-test-server.${TEST_DOMAIN}` to `${MACHINE_IP}`.

### Dependencies
- Environment variables: `TEST_DOMAIN`, `SHARED_DATA`, optionally `MACHINE_IP`.
- Extended by downstream module compose files (example shown in comments).
- Relies on shared Dockerfile behavior (startup script and avahi domain arg).

### Integration role
Defines a common network/testserver baseline used across multiple Qt modules. It centralizes build args and entrypoint so downstream services only declare module-specific overrides (container name, hostname, service command, provisioning image args).

### Risks
- Compose file version `2.1` may be legacy relative to newer Compose specs/tools.
- `network_mode: host` has platform-specific behavior (not uniformly supported, especially outside Linux).
- Missing/incorrect env vars can break host mapping or domain setup silently.
- `extra_hosts` assumes reachable `${MACHINE_IP}` and stable host networking.

### Study notes
- Dual service pattern (`bridge-network` and `host-network`) indicates tests may require both isolated and host-stack networking modes.
- Use of anchors reduces duplication but may obscure effective config for readers unfamiliar with YAML merge semantics.

