# Research: sources/virtualization-containers/podman/test/compose/etc_hosts/docker-compose.yml

Source group: `group-034813-2a4601caabf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/compose/etc_hosts/README.md`
- **Purpose:** Defines the test intent for `/etc/hosts` behavior in Podman Compose when host `/etc/hosts` contains `foobar` and container/network alias also uses `foobar`.
- **Important points:** Validation requires only one `foobar` entry inside container, and it must map to the container/network alias IP (not host loopback).
- **Dependencies:** Relies on surrounding compose test harness and container DNS/hosts generation behavior.
- **Integration role:** Acts as spec for `setup.sh`, `docker-compose.yml`, and `tests.sh`.
- **Risks:** Ambiguity if runtime behavior changes across Podman/network backends; README does not describe cleanup failure handling.
- **Study notes:** Core behavioral contract is “do not copy host `/etc/hosts` entries into container hosts file.”

## FILE: `sources/virtualization-containers/podman/test/compose/etc_hosts/docker-compose.yml`
- **Purpose:** Defines service/network setup to force hostname+alias collision case.
- **Important symbols/config:**
  - `services.test.image: alpine`
  - `command: ["top"]` keeps container running
  - `hostname: foobar`
  - network alias `foobar` on `net1`
  - `net1` bridge subnet `10.123.0.0/24`
- **Dependencies:** Compose v3.3 parsing, Podman compose compatibility, bridge networking/IPAM.
- **Integration role:** Produces deterministic `10.123.0.x` address pattern used by regex checks in `tests.sh`.
- **Risks:** Static subnet can collide with existing local routes; container name assumption in tests depends on compose naming conventions.
- **Study notes:** Test intentionally aligns hostname and alias to verify precedence and generated `/etc/hosts` content.

## FILE: `sources/virtualization-containers/podman/test/compose/etc_hosts/hosts`
- **Purpose:** Host-side fixture file bound onto `/etc/hosts` during test setup.
- **Important symbols/config:** Includes `127.0.0.1 foobar`, which should *not* leak into container `/etc/hosts`.
- **Dependencies:** `setup.sh` bind-mount step.
- **Integration role:** Negative-control input proving host entries are ignored for container host mapping.
- **Risks:** Modifying host `/etc/hosts` semantics (even via bind mount) is sensitive if teardown fails.
- **Study notes:** Minimal fixture isolates exactly one conflicting hostname.

## FILE: `sources/virtualization-containers/podman/test/compose/etc_hosts/setup.sh`
- **Purpose:** Pre-test hook that bind-mounts fixture `hosts` file over `/etc/hosts`.
- **Important symbols/config:**
  - `is_rootless` branch
  - rootful: `mount --bind ... /etc/hosts`
  - rootless: `$PODMAN_BIN unshare mount --bind ... /etc/hosts`
- **Dependencies:** Test harness variables/functions (`is_rootless`, `$TEST_ROOTDIR`, `$PODMAN_BIN`), mount namespace behavior.
- **Integration role:** Establishes controlled host `/etc/hosts` state before compose up/test assertions.
- **Risks:** Mount/unshare failures can invalidate test or leak state; assumes required privileges and namespaces are available.
- **Study notes:** Rootless path uses Podman user namespace to emulate privileged mount operation.

## FILE: `sources/virtualization-containers/podman/test/compose/etc_hosts/teardown.sh`
- **Purpose:** Post-test cleanup to unmount `/etc/hosts` bind mount.
- **Important symbols/config:**
  - rootful: `umount /etc/hosts`
  - rootless: `$PODMAN_BIN unshare umount /etc/hosts`
- **Dependencies:** Same rootless/rootful helpers as setup.
- **Integration role:** Restores host environment after test.
- **Risks:** Cleanup failure can affect subsequent tests/system behavior; no explicit retry/error handling shown.
- **Study notes:** Symmetric with setup; correctness depends on always running teardown.

## FILE: `sources/virtualization-containers/podman/test/compose/etc_hosts/tests.sh`
- **Purpose:** Asserts container `/etc/hosts` and name resolution behavior for `foobar`.
- **Important symbols/config:**
  - `ctr_name="etc_hosts-test-1"`
  - `podman exec ... grep "foobar" /etc/hosts`
  - regex check: `10\.123\.0\.` (must map to network subnet)
  - `getent hosts foobar | awk '{print $1}'` then same regex check
  - `like "$output" ...` suggests shared assertion helper.
- **Dependencies:** Running container with expected compose-derived name, `getent` availability, assertion framework variables (`$output`, `$testname`, `like`).
- **Integration role:** Verifies both file content path (`/etc/hosts`) and resolver path (`getent`) agree on alias IP.
- **Risks:** Name hardcoding may break if compose project naming differs; regex checks subnet prefix only, not uniqueness/count.
- **Study notes:** Two checks cover complementary failure modes: stale host entry leakage vs incorrect runtime resolution.

