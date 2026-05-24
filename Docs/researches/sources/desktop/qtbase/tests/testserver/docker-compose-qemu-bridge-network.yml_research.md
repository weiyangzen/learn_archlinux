# Research: sources/desktop/qtbase/tests/testserver/docker-compose-qemu-bridge-network.yml

Source group: `group-017435-505a428a9bca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/testserver/docker-compose-bridge-network.yml`

- **Purpose**
  - Baseline Docker Compose topology for Qt test server services on a bridge-style setup.
  - Provides multi-protocol backends used by network-related tests (HTTP(S), proxy, FTP, SOCKS, IMAP, echo, packet filtering scenarios).

- **Important symbols / configuration**
  - Compose schema: `version: '2.1'`.
  - Shared base service config via `extends` from `${SHARED_DATA}/docker-compose-common.yml` and `${SHARED_SERVICE}`.
  - Image-build args per service: `provisioningImage`, `shareDir`, `serviceDir`.
  - Runtime scripts standardized with `entrypoint: service/startup.sh` plus service-specific `command`.
  - Env-expanded hostnames: `${HOST_NAME:-...}`; DNS-style links use `${TEST_DOMAIN}`.
  - `iptables` adds Linux caps: `NET_ADMIN`, `NET_RAW`.

- **Dependencies**
  - Intra-stack startup dependencies via `depends_on`:
    - `squid -> apache2`
    - `ftp-proxy -> vsftpd`
    - `danted -> apache2, vsftpd, ftp-proxy`
  - Cross-service name resolution via `external_links` (notably from `squid` and `danted`).

- **Integration role**
  - Acts as the canonical full service set; comments indicate image tag lifecycle coupling with provisioning (`latest` vs SHA1-tagged images).
  - Other compose variants are expected to stay aligned with this service definition.

- **Risks**
  - Tag-management procedure is manual; mismatch between compose tags and built images can cause stale test environments.
  - Heavy reliance on external env vars (`SHARED_DATA`, `SHARED_SERVICE`, `TEST_DOMAIN`) makes failures opaque if unset.
  - `depends_on` does not imply service readiness, only start order.
  - `external_links` + older compose format (`2.1`) may be brittle across newer Docker tooling.

- **Study notes**
  - Treat this file as the reference when diffing host/QEMU variants.
  - To understand behavior, inspect `service/*.sh` scripts and `docker-compose-common.yml` (actual network/base options live there).

---

## `sources/desktop/qtbase/tests/testserver/docker-compose-host-network.yml`

- **Purpose**
  - Host-network-oriented compose variant for test execution where host-bound addressing/certs are required.

- **Important symbols / configuration**
  - Same base structure as bridge file (`extends`, build args, startup scripts).
  - Apache adds `environment: test_cert="qt-test-server-host-network-cacert.pem"` to switch cert material.
  - `danted` injects explicit interface/address env vars from `${MACHINE_IP}`:
    - `danted_internal`, `danted_external`, `danted_auth_internal`, `danted_auth_external`.

- **Dependencies**
  - Same startup dependency chain for common services (`squid`, `ftp-proxy`, `danted`).
  - No `external_links` declarations here.
  - Service set is reduced vs bridge variant (only `apache2`, `squid`, `vsftpd`, `ftp-proxy`, `danted`).

- **Integration role**
  - Specialized runtime profile for host-network scenarios, especially TLS trust path and SOCKS proxy bind identity.
  - Reuses same image/build pipeline as baseline, so drift should be mostly runtime-env differences.

- **Risks**
  - Missing/incorrect `MACHINE_IP` will likely break danted connectivity semantics.
  - Reduced service inventory means tests requiring `cyrus`, `iptables`, or `echo` likely need another compose profile.
  - Quoted env assignment style for `test_cert` may behave differently across tooling if parsing assumptions change.

- **Study notes**
  - Validate which test suites select this compose file and which assume full service inventory.
  - Confirm host-network assumptions in shared/common config (not visible in this file).

---

## `sources/desktop/qtbase/tests/testserver/docker-compose-qemu-bridge-network.yml`

- **Purpose**
  - QNX QEMU-specific bridge config that explicitly publishes container ports to `172.31.1.1` so guest/containers can communicate.

- **Important symbols / configuration**
  - Declares strict sync requirement with baseline bridge file.
  - Adds `ports` mappings for each service (HTTP/HTTPS, proxy ports, FTP ports, SOCKS, IMAP/IMAPS, echo TCP/UDP, etc.).
  - Keeps same build/startup model as bridge file (`extends`, build args, startup scripts).
  - Retains `iptables` capabilities `NET_ADMIN` and `NET_RAW`.

- **Dependencies**
  - Same dependency graph and `external_links` patterns as bridge variant.
  - Additional network dependency on fixed host IP `172.31.1.1` and availability of mapped ports.

- **Integration role**
  - Environment adapter: functionally equivalent service graph to bridge baseline, but with explicit host-bound exposure for QEMU networking constraints.
  - Enables protocol tests from emulated targets that cannot rely on default Docker bridge DNS/routing alone.

- **Risks**
  - Explicit warning already identifies main risk: config drift from baseline bridge file.
  - Fixed bind IP/ports increase collision risk on shared CI hosts.
  - Security surface is larger due to broad published ports.
  - Any QEMU network-topology change may invalidate hardcoded `172.31.1.1`.

- **Study notes**
  - Maintain with side-by-side diff against `docker-compose-bridge-network.yml` after any service or command change.
  - Verify port list completeness against test expectations (especially multi-port services like squid/echo/ftp).

