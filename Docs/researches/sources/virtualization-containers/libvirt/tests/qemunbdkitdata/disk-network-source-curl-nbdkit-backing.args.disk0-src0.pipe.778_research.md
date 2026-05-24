# Research: sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl-nbdkit-backing.args.disk0-src0.pipe.778

Source group: `group-029791-8b17d806773e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-cdrom-network.args.disk0-src0`
- Purpose: Fixture command for serving a CD-ROM ISO over NBD via `nbdkit` curl plugin using plain FTP.
- Important symbols/configuration: `--readonly`, `protocols=ftp`, `url=ftp://...:21/...file.iso`, unix socket path scoped to `disk0-src0`.
- Dependencies: `nbdkit`, curl plugin, reachable FTP endpoint.
- Integration role: Expected argv output for libvirt test path that converts network CD-ROM source into local NBD socket backend.
- Risks: FTP is cleartext/insecure; test only validates arg construction, not transport safety.
- Study notes: Baseline unauthenticated FTP case.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-cdrom-network.args.disk1-src0`
- Purpose: FTPS-authenticated CD-ROM source fixture.
- Important symbols/configuration: `protocols=ftps`, `url=ftps://...:990/...`, `user=testuser`, `password=-777`.
- Dependencies: `nbdkit` curl plugin with TLS support; secret delivery for `password` token.
- Integration role: Verifies credentialed FTPS mapping for optical media sources.
- Risks: `password=-777` implies indirection; wrong FD/pipe wiring breaks auth.
- Study notes: Combines secure protocol + credential injection placeholder.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-cdrom-network.args.disk1-src0.pipe.778`
- Purpose: Secret payload fixture for `password=-777`.
- Important symbols/configuration: Contains one secret string `iscsi-mycluster_myname-secret`.
- Dependencies: Test harness that binds placeholder to this pipe content.
- Integration role: Decouples sensitive value from main args fixture.
- Risks: Name suggests iSCSI-themed secret reused across protocols; can confuse semantic intent.
- Study notes: Confirms tests cover FD/pipe-based secret passing.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-cdrom-network.args.disk2-src0`
- Purpose: HTTPS-authenticated CD-ROM source with query string.
- Important symbols/configuration: `protocols=https`, quoted URL with `?test=val`, `user=testuser`, `password=-779`, `--readonly`.
- Dependencies: TLS-capable curl plugin, secret pipe for `-779`.
- Integration role: Validates URL quoting/query preservation and auth handling.
- Risks: Query escaping regressions; mismatched pipe index for password.
- Study notes: Good edge case for shell quoting in generated command lines.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-cdrom-network.args.disk2-src0.pipe.780`
- Purpose: Secret fixture for disk2 password indirection.
- Important symbols/configuration: Same secret token text as other pipe file.
- Dependencies: Pipe/FD mapping logic.
- Integration role: Supports secure arg fixture without inline password.
- Risks: Off-by-one numbering between `-779` and `.pipe.780` can hide mapping assumptions.
- Study notes: Numbering likely reflects FD conventions rather than literal equality.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-http.args.disk0-src0`
- Purpose: HTTP image source fixture with explicit timeout.
- Important symbols/configuration: `protocols=http,https`, `url=http://...:80/test.img`, `timeout=1234`.
- Dependencies: curl plugin supports timeout option.
- Integration role: Checks propagation of timeout and protocol allowlist.
- Risks: Timeout units/semantics can drift across versions.
- Study notes: Mixed protocol allowlist even with HTTP URL.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-http.args.disk1-src0`
- Purpose: HTTPS-only image source fixture.
- Important symbols/configuration: `protocols=https`, URL on port `443`, no auth/cookies.
- Dependencies: curl plugin, TLS.
- Integration role: Minimal secure HTTP(S) path regression guard.
- Risks: Limited coverage of validation flags/certs.
- Study notes: Clean control case for HTTPS without extras.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-http.args.disk2-src0`
- Purpose: HTTP source fixture with cookie passed via placeholder.
- Important symbols/configuration: `cookie=-777`, nonstandard port `1234`, `protocols=http,https`.
- Dependencies: curl plugin cookie option + pipe secret injection.
- Integration role: Verifies externalized cookie handling.
- Risks: Cookie parsing/escaping issues if payload has quotes/semicolons.
- Study notes: Paired with pipe fixture to test complex cookie string.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-http.args.disk2-src0.pipe.778`
- Purpose: Cookie header payload fixture.
- Important symbols/configuration: `test=testcookievalue; test2="blurb"`.
- Dependencies: Harness must pass raw value unchanged.
- Integration role: Ensures quoted cookie attributes survive transfer.
- Risks: Quote stripping or shell-escape mistakes.
- Study notes: Useful for validating delimiter handling.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-http.args.disk3-src0`
- Purpose: HTTPS source fixture with query params, cookie indirection, and disabled cert verification.
- Important symbols/configuration: quoted URL with `par=val&other=ble`, `cookie=-779`, `sslverify=false`.
- Dependencies: curl plugin options for cookie + SSL verification toggle.
- Integration role: Tests insecure override path in argument generation.
- Risks: `sslverify=false` is security-sensitive; should remain test-only/explicit.
- Study notes: Exercises multiple optional flags together.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-http.args.disk3-src0.pipe.780`
- Purpose: Cookie payload for disk3 HTTP fixture.
- Important symbols/configuration: Same cookie string format as other pipe cookie fixture.
- Dependencies: FD/pipe mapping.
- Integration role: Supports `cookie=-779` secret indirection.
- Risks: Reused payload can mask case-specific regressions.
- Study notes: Confirms consistency across similar scenarios.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl-nbdkit-backing.args.disk0-src0`
- Purpose: Primary qcow2 network source (with backing chain scenario) via HTTPS + cookie.
- Important symbols/configuration: `--readonly`, `url=...disk1.qcow2`, `cookie=-777`.
- Dependencies: curl plugin, cookie pipe.
- Integration role: One of multiple source entries for same disk, modeling backing file workflows.
- Risks: Multi-source ordering mistakes can break backing chain interpretation.
- Study notes: `src0` implies primary/top image in chained setup.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl-nbdkit-backing.args.disk0-src0.pipe.778`
- Purpose: Cookie payload for `disk0-src0` in backing-chain test.
- Important symbols/configuration: `cookie1=...; cookie2=...`.
- Dependencies: secret pipe wiring.
- Integration role: Validates per-source cookie assignment.
- Risks: Cookie reuse across src levels can hide misrouting bugs.
- Study notes: Distinct cookie set from `src1` helps detect cross-wiring.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl-nbdkit-backing.args.disk0-src1`
- Purpose: Backing image source fixture for same logical disk.
- Important symbols/configuration: URL points to `backing.qcow2`, `cookie=-779`, own socket `disk0-src1`.
- Dependencies: Additional nbdkit instance/source entry handling.
- Integration role: Confirms libvirt can emit separate nbdkit args per source layer.
- Risks: Source index confusion (`src0` vs `src1`) during orchestration.
- Study notes: Key multi-layer integration case.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl-nbdkit-backing.args.disk0-src1.pipe.780`
- Purpose: Cookie payload for backing source (`src1`).
- Important symbols/configuration: `cookie3=...; cookie4=...`.
- Dependencies: FD mapping for `-779`.
- Integration role: Differentiates backing-layer auth data from primary layer.
- Risks: Incorrect association may still pass if endpoints ignore cookies.
- Study notes: Intentional distinct values improve test discrimination.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk0-src0`
- Purpose: Simple HTTPS ISO source with cookie, read-only mode.
- Important symbols/configuration: `url=...disk1.iso`, `cookie=-777`, `--readonly`.
- Dependencies: curl plugin + cookie pipe.
- Integration role: Base case for `network source -> nbdkit curl` translation.
- Risks: None beyond normal secret placeholder mapping.
- Study notes: Canonical single-source HTTPS example.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk0-src0.pipe.778`
- Purpose: Cookie payload for previous fixture.
- Important symbols/configuration: two-cookie header string.
- Dependencies: harness secret injection.
- Integration role: Externalizes cookie from command args.
- Risks: Header formatting must remain exact.
- Study notes: Reused cookie pattern across files indicates shared test style.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk1-src0`
- Purpose: HTTPS source with query string, user/password auth, cookie, and disabled cert verification.
- Important symbols/configuration: `user=myname`, `password=-779`, `cookie=-781`, `sslverify=false`, quoted URL.
- Dependencies: curl plugin supports combined auth/cookie/SSL flags; two separate pipe secrets.
- Integration role: Complex option-combination regression case.
- Risks: Multi-secret FD mapping errors; insecure SSL override.
- Study notes: Valuable for verifying deterministic ordering of multiple sensitive args.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk1-src0.pipe.780`
- Purpose: Password payload for `password=-779`.
- Important symbols/configuration: secret text value only.
- Dependencies: pipe-to-arg resolver.
- Integration role: Supplies auth credential out-of-band.
- Risks: Semantic mismatch in secret naming vs transport may reduce readability.
- Study notes: Keep track of which placeholder each pipe satisfies.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk1-src0.pipe.782`
- Purpose: Cookie payload for `cookie=-781`.
- Important symbols/configuration: two-cookie header string.
- Dependencies: separate secret channel from password.
- Integration role: Ensures concurrent secret inputs are handled independently.
- Risks: Pipe index collisions in harness implementation.
- Study notes: Good test for multiple pipe inputs per single command.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk2-src0`
- Purpose: HTTP/HTTPS-allowed source over plain HTTP with read-only and cookie placeholder.
- Important symbols/configuration: `url=http://...:8080/...`, `cookie=-783`, `protocols=http,https`.
- Dependencies: curl plugin + cookie pipe.
- Integration role: Covers non-TLS URL with protocol allowlist and complex cookie input.
- Risks: HTTP exposure (test fixture only); cookie placeholder mapping.
- Study notes: Port `8080` adds non-default endpoint coverage.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk2-src0.pipe.784`
- Purpose: Multi-cookie payload fixture.
- Important symbols/configuration: three cookie pairs in one header string.
- Dependencies: exact raw pass-through behavior.
- Integration role: Stresses cookie length/format handling.
- Risks: Separator parsing bugs with multiple fields.
- Study notes: Stronger delimiter edge case than two-cookie fixtures.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk3-src0`
- Purpose: FTP ISO source fixture, read-only.
- Important symbols/configuration: `protocols=ftp`, `url=ftp://...:20/...`.
- Dependencies: curl plugin FTP support.
- Integration role: Non-HTTP family coverage in curl-backed network sources.
- Risks: FTP port/protocol quirks; insecure transport.
- Study notes: Complements HTTP/HTTPS and FTPS cases.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-source-curl.args.disk4-src0`
- Purpose: FTPS ISO source fixture.
- Important symbols/configuration: `protocols=ftps`, `url=ftps://...:22/...`, read-only.
- Dependencies: FTPS support in curl plugin.
- Integration role: Secure FTP variant coverage.
- Risks: Unusual port `22` for FTPS may be intentional edge case; could confuse expectations.
- Study notes: Tests protocol parsing more than real-world port defaults.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-ssh-key.args.disk0-src0`
- Purpose: SSH-backed disk source using agent-based key auth.
- Important symbols/configuration: leading env `SSH_AUTH_SOCK=...`, plugin `ssh`, `known-hosts=...`, explicit host/port/path/user.
- Dependencies: `nbdkit` ssh plugin, SSH agent socket, known-hosts file.
- Integration role: Verifies env-var propagation plus ssh-plugin argument construction.
- Risks: Env var omission/regression would break agent auth path.
- Study notes: Distinct from identity-file auth tested in next file.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-ssh-key.args.disk1-src0`
- Purpose: SSH-backed source using explicit private key file.
- Important symbols/configuration: `identity=/path/to/id_rsa`, `user=myuser2`, `known-hosts=...`.
- Dependencies: ssh plugin, readable private key path, known-hosts.
- Integration role: Confirms identity-file auth mode serialization.
- Risks: Path quoting/escaping for identity files.
- Study notes: Pairs with agent-auth fixture for key-based mode matrix.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-ssh-password.args.disk0-src0`
- Purpose: SSH source with password auth via placeholder.
- Important symbols/configuration: `password=-777`, `user=testuser`, `known-hosts=/path/to/knownhosts`.
- Dependencies: ssh plugin password option + pipe secret injection.
- Integration role: Covers non-key SSH auth argument generation.
- Risks: Secret FD mapping failure; password auth may be disabled in some SSH server configs (runtime concern).
- Study notes: Keeps host verification enabled via known-hosts.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-ssh-password.args.disk0-src0.pipe.778`
- Purpose: Secret payload for SSH password placeholder.
- Important symbols/configuration: one-line secret token.
- Dependencies: harness-managed pipe input.
- Integration role: Supplies password out-of-band.
- Risks: Reused secret literal across tests can reduce semantic clarity.
- Study notes: Same secret form as curl password fixtures.

### `sources/virtualization-containers/libvirt/tests/qemunbdkitdata/disk-network-ssh.args.disk0-src0`
- Purpose: Minimal SSH network source fixture without explicit auth material.
- Important symbols/configuration: plugin `ssh`, host/port/path, `known-hosts` only.
- Dependencies: ssh plugin, default SSH auth mechanisms in runtime environment.
- Integration role: Baseline ssh command-shape regression case.
- Risks: Implicit auth method not visible in fixture; behavior depends on runtime defaults.
- Study notes: Useful control against key/password-specific variants.

