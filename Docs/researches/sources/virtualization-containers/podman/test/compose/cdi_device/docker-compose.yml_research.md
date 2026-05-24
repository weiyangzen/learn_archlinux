# Research: sources/virtualization-containers/podman/test/compose/cdi_device/docker-compose.yml

Source group: `group-034808-1e3e54a96d4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/compose/cdi_device/README.md`

- **Purpose**: Defines the test intent: verify CDI device injection through Podman Compose by placing a CDI spec under `/etc/cdi` (via tmpfs), then confirming the device appears inside the container.
- **Important symbols/configuration**:  
  - Test precondition: CDI file copied into `/etc/cdi` tmpfs.
  - Skip condition: test is skipped for **rootless** execution.
  - Validation target: CDI device visible in container.
- **Dependencies**: Podman Compose test harness behavior (mounting tmpfs on `/etc/cdi`, skip logic).
- **Integration role**: High-level contract for the test directory; aligns setup + compose + assertion scripts.
- **Risks**: Rootless path is intentionally untested here; coverage gap for non-root environments.
- **Study notes**: This README implies privileged/device access assumptions that are later reflected in compose security settings.

---

## `sources/virtualization-containers/podman/test/compose/cdi_device/device.json`

- **Purpose**: CDI spec defining a synthetic device `vendor.com/device=myKmsg` that bind-mounts host `/dev/kmsg` to container `/dev/kmsg1`.
- **Important symbols/configuration**:
  - `cdiVersion: "0.3.0"`
  - `kind: "vendor.com/device"`
  - Device `name: "myKmsg"`
  - `containerEdits.mounts`: `hostPath=/dev/kmsg`, `containerPath=/dev/kmsg1`, options `["rw","rprivate","rbind"]`
- **Dependencies**: CDI parser/runtime support in Podman; host must expose `/dev/kmsg`.
- **Integration role**: Referenced by compose `device_ids` selector (`vendor.com/device=myKmsg`); concrete payload for CDI injection.
- **Risks**: Hard dependency on kernel message device and mount permissions; may fail on restricted hosts/containers.
- **Study notes**: Test checks device identity (rdev) rather than mere path existence, improving validation quality.

---

## `sources/virtualization-containers/podman/test/compose/cdi_device/docker-compose.yml`

- **Purpose**: Compose workload used to trigger CDI device reservation in Podman.
- **Important symbols/configuration**:
  - Service `test` using `alpine`, command `top` (keeps container running).
  - Volume `/dev:/dev-host` to expose host `/dev` for comparison.
  - `security_opt: [label=disable]` (likely SELinux label bypass for device/mount access).
  - `deploy.resources.reservations.devices` with:
    - `driver: cdi`
    - `device_ids: ['vendor.com/device=myKmsg']`
    - `capabilities: []`
- **Dependencies**: Compose-to-Podman translation supporting `deploy.resources.reservations.devices` + CDI driver semantics.
- **Integration role**: Binds CDI spec to runtime container and provides host-device reference path for test assertions.
- **Risks**: `deploy` fields are inconsistently supported across compose implementations; this is Podman-specific behavior under test.
- **Study notes**: Empty `capabilities` suggests selection is purely by CDI id, not capability matching.

---

## `sources/virtualization-containers/podman/test/compose/cdi_device/setup.sh`

- **Purpose**: Test setup step installing CDI spec into test harness CDI directory.
- **Important symbols/configuration**:
  - `cp device.json $WORKDIR/cdi`
- **Dependencies**: Harness-provided `$WORKDIR` and expected `$WORKDIR/cdi` consumption path.
- **Integration role**: Ensures CDI registry input is present before compose up/test execution.
- **Risks**: No directory existence/error handling shown; relies on harness guarantees.
- **Study notes**: Minimal setup script indicates most environment orchestration is external to this folder.

---

## `sources/virtualization-containers/podman/test/compose/cdi_device/tests.sh`

- **Purpose**: Runtime assertion that injected `/dev/kmsg1` maps to the same device identity as host `/dev/kmsg`.
- **Important symbols/configuration**:
  - `ctr_name="cdi_device-test-1"` (expected compose container naming pattern).
  - First `podman exec ... stat ... /dev-host/kmsg` stores expected major:minor hex (`%t:%T`).
  - Second `podman exec ... stat ... /dev/kmsg1` compared via `is "$output" "$expected" ...`.
- **Dependencies**: Podman CLI, running container name convention, harness globals/functions (`output`, `is`, `testname`).
- **Integration role**: Final verification step connecting compose config + CDI spec + setup actions.
- **Risks**:
  - Brittle hardcoded container name if naming convention changes.
  - Assumes `/dev-host/kmsg` and `/dev/kmsg1` both accessible in-container.
- **Study notes**: Using `stat` device numbers validates actual device mapping correctness, not just mount presence.

