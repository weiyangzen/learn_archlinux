# Research: sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.varlinkctl-network.sh

Source group: `group-009173-696cf450bb33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/units/TEST-70-TPM2.cryptsetup.sh`
- **Purpose:** End-to-end TPM2 + LUKS2 unlock/enroll coverage (`systemd-cryptenroll`, `systemd-cryptsetup`) across PCR policies, PIN, token-plugin, seal-key handles, and `systemd-repart` interop.
- **Important symbols/config:** `cryptsetup_has_token_plugin_support()`, `tpm_check_failure_with_wrong_pin()`, `PERSISTENT_HANDLE`, `SYSTEMD_CRYPTSETUP_USE_TOKEN_MODULE`, many `--tpm2-*` options.
- **Dependencies:** `cryptsetup`, `systemd-cryptenroll`, `systemd-cryptsetup`, `tpm2-tools`, `openssl`, `systemd-repart`, `systemd-dissect`, helper funcs from `util.sh`.
- **Integration role:** Validates policy semantics (PCR-bound, signed, PIN, handle selection) and failure behavior expected by systemd TPM unlock stack.
- **Risks:** Hardware/firmware variability; DA lockout handling sensitivity; token-plugin presence conditional; stateful TPM PCR mutation can cause flaky follow-up if cleanup fails.
- **Study notes:** Good reference for practical TPM enrollment permutations and negative-test patterns with `(! cmd)`.

### `sources/base-system/systemd/test/units/TEST-70-TPM2.measure.sh`
- **Purpose:** Verifies `systemd-measure` hash calculation, JSON output, policy digest/signature behavior, and usage in `systemd-creds` + cryptsetup signed PCR unlock.
- **Important symbols/config:** `SD_MEASURE`, `MEASURE_BANKS`, `--phase`, `--append`, signature files `/tmp/pcrsign.sig*`.
- **Dependencies:** `systemd-measure`, `jq`, `openssl`, `tpm2-tools`, `systemd-creds`, `systemd-cryptenroll`, `systemd-cryptsetup`.
- **Integration role:** Connects measurement/signing pipeline to actual decryption workflows and tests dedup semantics for signature bundles.
- **Risks:** Crypto backend differences (SHA1 deprecation, OpenSSL behavior), TPM PCR availability, strict golden-hash comparisons.
- **Study notes:** Strong example of online vs offline signature equivalence testing.

### `sources/base-system/systemd/test/units/TEST-70-TPM2.nvpcr.sh`
- **Purpose:** Tests NvPCR setup/extension path, priority ordering, Varlink extension API, and verity-triggered NvPCR measurement logging.
- **Important symbols/config:** `SYSTEMD_FORCE_MEASURE=1`, `/run/nvpcr/*.nvpcr` definitions, `priority` field checks.
- **Dependencies:** `systemd-tpm2-setup`, `systemd-pcrextend`, `systemd-analyze`, `jq`, `openssl`, `varlinkctl`, `systemd-repart`, `systemd-dissect`.
- **Integration role:** Ensures persistent TPM NV-backed PCR-like measurement plumbing works and logs expected events.
- **Risks:** Environment-dependent measured-boot conditions; socket activation condition may skip latter test parts.
- **Study notes:** Useful for understanding policy-independent measurement chains (`anchor + new_digest`).

### `sources/base-system/systemd/test/units/TEST-70-TPM2.pcrextend.sh`
- **Purpose:** CLI and Varlink coverage for `systemd-pcrextend`, including argument validation and event-log correctness.
- **Important symbols/config:** `SYSTEMD_FORCE_MEASURE`, record counting in `/run/log/systemd/tpm2-measure.log`, socket override to clear `ConditionSecurity`.
- **Dependencies:** `systemd-pcrextend`, `tpm2-tools`, `jq`, `openssl`, `varlinkctl`, `systemctl`.
- **Integration role:** Validates that measurements affect PCRs exactly as expected and are logged with correct digest metadata.
- **Risks:** Assumes writable `/etc/machine-id`, mutable PCRs, and predictable event log format (json-seq with RS separators).
- **Study notes:** Shows how to mathematically recompute expected PCR extension outputs.

### `sources/base-system/systemd/test/units/TEST-70-TPM2.pcrlock.sh`
- **Purpose:** Full `systemd-pcrlock` lifecycle test: component locking, policy generation, recovery PIN, unlock behavior, credential distribution, Varlink API.
- **Important symbols/config:** `PCRS="1+2+3+4+5+16"`, crafted measure log seed, `--pcrlock` files under `/var/lib/pcrlock.d`, recovery `PIN=huhu`.
- **Dependencies:** `systemd-pcrlock`, `systemd-pcrextend`, `systemd-measure`, `systemd-cryptenroll`, `systemd-cryptsetup`, `jq`, `openssl`, `varlinkctl`.
- **Integration role:** Tests policy authoring and consumption path used for TPM unlock hardening.
- **Risks:** Heavy state mutation (PCRs, policy files, credentials); high coupling to event-log consistency.
- **Study notes:** Best script here for learning pcrlock operational flow and failure-recovery loop.

### `sources/base-system/systemd/test/units/TEST-70-TPM2.sh`
- **Purpose:** Wrapper that runs TPM2 subtests via test harness.
- **Important symbols/config:** `run_subtests`, `/testok` sentinel.
- **Dependencies:** `test-control.sh`.
- **Integration role:** Entry point for grouped TPM2 suite execution.
- **Risks:** Minimal; subtest failures propagate.
- **Study notes:** Standard harness pattern.

### `sources/base-system/systemd/test/units/TEST-70-TPM2.tpm2-setup.sh`
- **Purpose:** Basic CLI validation for `systemd-tpm2-setup` including repeated idempotent calls and invalid args.
- **Important symbols/config:** `SD_TPM2SETUP`, `--early=yes/no`, `--tpm2-device=*`.
- **Dependencies:** `systemd-tpm2-setup`.
- **Integration role:** Sanity coverage for setup utility before deeper TPM tests.
- **Risks:** Device-path/environment variance.
- **Study notes:** Focused command-surface smoke test.

### `sources/base-system/systemd/test/units/TEST-71-HOSTNAME.sh`
- **Purpose:** Comprehensive `hostnamectl`/`systemd-hostnamed` behavior test: hostname, chassis, DMI fields, NSS myhostname, varlink parity, wildcard hostnames, alternate config paths, GetMachineInfo cache.
- **Important symbols/config:** many testcases (`testcase_hostname`, `testcase_chassis`, `testcase_nss-myhostname`, etc.), service overrides with `SYSTEMD_ETC_*`.
- **Dependencies:** `hostnamectl`, `systemctl`, `jq`, `busctl`, `iproute2`, `sysctl`, `getent`, helper asserts/utilities.
- **Integration role:** Validates host identity management and name-resolution semantics across D-Bus + NSS layers.
- **Risks:** Network-state mutation, IPv6 toggling, DMI emulation assumptions, distro differences.
- **Study notes:** Key reference for hostnamed API/behavior matrix and fallback rules.

### `sources/base-system/systemd/test/units/TEST-72-SYSUPDATE.sh`
- **Purpose:** Large integration suite for `systemd-sysupdate`/`updatectl`: version acquisition/install/rotation/repair, optional features, URL sources, checksum freshness, partial-state recovery, sector-size variance.
- **Important symbols/config:** `new_version()`, `update_now()`, `verify_version*()`, transfer files in `/run/sysupdate.d`, feature toggles, `SHA256SUMS`.
- **Dependencies:** `systemd-sysupdate`, optional `updatectl/systemd-sysupdated`, `sfdisk`, `losetup`, `gzip`, `tar`, `sha256sum`, `jq`.
- **Integration role:** End-to-end contract for update orchestration logic and on-disk object lifecycle.
- **Risks:** Complex state machine; storage/loop-device requirements; time-sensitive BEST-BEFORE checks.
- **Study notes:** Primary script for understanding sysupdate transfer model (`Source/Target` matching and instance retention).

### `sources/base-system/systemd/test/units/TEST-73-LOCALE.sh`
- **Purpose:** Broad `localectl`/`systemd-localed` tests: locale write paths, keymap conversions, validation, locale-gen interactions, alternate config paths.
- **Important symbols/config:** `SYSTEMD_KBD_MODEL_MAP` override, D-Bus policy override for Debian-like systems, many conversion/validation testcases.
- **Dependencies:** `localectl`, `systemctl`, `jq`, `busctl`, locale/keymap tooling, helper functions.
- **Integration role:** Ensures locale and keyboard config semantics across distro variants and conversion paths.
- **Risks:** Distro-specific behavior (Debian patches, xkbcommon availability), installed locale/keymap inventory variability.
- **Study notes:** Good map of expected config-file precedence and `--no-convert` behavior.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.ask-password.sh`
- **Purpose:** Verifies `systemd-ask-password` CLI and Varlink path with an automated TTY agent.
- **Important symbols/config:** `SYSTEMD_ASK_PASSWORD_AGENT_PASSWORD=waldo`, `waldo-ask-pw-agent.service`.
- **Dependencies:** `systemd-ask-password`, `systemd-tty-ask-password-agent`, `varlinkctl`, `jq`.
- **Integration role:** Confirms agent-mediated password flow works via both CLI and API.
- **Risks:** Console/device assumptions.
- **Study notes:** Compact example of synthetic password-agent testing.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.battery-check.sh`
- **Purpose:** Smoke test for `systemd-battery-check`.
- **Important symbols/config:** runs `--help`, `--version`, and permissive normal invocation.
- **Dependencies:** `/usr/lib/systemd/systemd-battery-check`.
- **Integration role:** Basic binary presence/arg-surface validation.
- **Risks:** None significant.
- **Study notes:** Minimal sanity coverage script.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.busctl.sh`
- **Purpose:** Extensive `busctl` functional/negative coverage including JSON output, calls, properties, monitor timing, signal waiting.
- **Important symbols/config:** `PAGER=`, `signal_emit_command()`, timing assertion around `--timeout=500ms`.
- **Dependencies:** `busctl`, `jq`, `systemd-run`, D-Bus services.
- **Integration role:** Validates busctl CLI correctness and stability across many method/property scenarios.
- **Risks:** Race on transient jobs/services; boot-time object churn acknowledged in comments.
- **Study notes:** Rich command cookbook for busctl behavior.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.capsule.sh`
- **Purpose:** Tests capsule unit lifecycle and namespace interaction (`-C foobar`) including cleanup semantics.
- **Important symbols/config:** runtime drop-in for ASan env, checks dynamic user `c-foobar`.
- **Dependencies:** `capsule@.service`, `systemctl`, `busctl`, `systemd-run`, NSS `systemd` module.
- **Integration role:** Verifies capsule activation creates expected runtime/state dirs and control-plane access.
- **Risks:** ASan/user-creation sensitivity.
- **Study notes:** Shows expected capsule resource paths and cleanup behavior.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.cgls.sh`
- **Purpose:** `systemd-cgls` option and target-path coverage.
- **Important symbols/config:** `--xattr`, `--cgroup-id`, unit/user-unit queries.
- **Dependencies:** `systemd-cgls`, `systemd-run`.
- **Integration role:** Confirms cgroup tree rendering and option parsing.
- **Risks:** Layout differences (`init.scope` path variant handled).
- **Study notes:** Straightforward CLI matrix.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.cgtop.sh`
- **Purpose:** `systemd-cgtop` output mode and argument validation checks.
- **Important symbols/config:** ordering loops (`path/tasks/cpu/...`), `-1` shorthand, recursive/depth flags.
- **Dependencies:** `systemd-cgtop`.
- **Integration role:** Ensures non-interactive and batch behaviors remain stable.
- **Risks:** None major.
- **Study notes:** Good for option compatibility quick checks.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.delta.sh`
- **Purpose:** Exercises `systemd-delta` detection types: masked, overridden, equivalent, redirected, etc.
- **Important symbols/config:** synthetic units under `/run` + `/etc`, drop-ins, symlink manipulations.
- **Dependencies:** `systemd-delta`, `systemctl`.
- **Integration role:** Validates configuration layering/delta classification logic.
- **Risks:** One intentional typo-like symlink target (`overidden`) may reflect regression test behavior.
- **Study notes:** Useful to understand unit override taxonomy.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.detect-virt.sh`
- **Purpose:** Minimal `systemd-detect-virt --chroot` behavior check via `SYSTEMD_IN_CHROOT`.
- **Important symbols/config:** env toggles to force positive/negative results.
- **Dependencies:** `systemd-detect-virt`.
- **Integration role:** Sanity for chroot detection path.
- **Risks:** Minimal.
- **Study notes:** Tiny deterministic test.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.escape.sh`
- **Purpose:** Deep `systemd-escape` behavior coverage (escape/unescape/template/path/mangle/invalids), including unicode and path corner cases.
- **Important symbols/config:** helper `check_escape()`, many negative assertions.
- **Dependencies:** `systemd-escape`, assert helpers.
- **Integration role:** Protects unit-name/path escaping guarantees and reversibility rules.
- **Risks:** Encoded-string expectations tightly coupled to implementation.
- **Study notes:** Excellent reference for exact escaping semantics.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.firstboot.sh`
- **Purpose:** Extensive `systemd-firstboot` configuration tests: locale/keymap/timezone/hostname/machine-id/password/shell/cmdline/copy/prompt/credentials/reset and alternate paths.
- **Important symbols/config:** hashed password constants, `ROOT` sandbox tree, `LOCALE_PATH` fallback logic.
- **Dependencies:** `systemd-firstboot`, `openssl`, locale/keymap tooling, `systemd-run`.
- **Integration role:** Verifies firstboot provisioning contract and idempotence/force behavior.
- **Risks:** Highly stateful file setup; distro-specific locale path behavior.
- **Study notes:** Most complete operational map of firstboot switches.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.id128.sh`
- **Purpose:** `systemd-id128` command matrix for show/new/machine-id/boot-id/app-specific transforms and invalid args.
- **Important symbols/config:** known UUID checks, `--app-specific`, `assert_eq` against `/etc/machine-id` and `/proc/.../boot_id`.
- **Dependencies:** `systemd-id128`, `systemd-run`, `jq`.
- **Integration role:** Ensures identifier formatting and derivation consistency.
- **Risks:** None major.
- **Study notes:** Good source for expected output forms (`pretty`, `uuid`, raw).

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.imds.sh`
- **Purpose:** Tests IMDS retrieval/import via direct `systemd-imdsd` and Varlink-backed `systemd-imds`.
- **Important symbols/config:** fake IMDS server unit, drop-in env (`SYSTEMD_IMDS_*`), userdata credential import check.
- **Dependencies:** `systemd-imdsd`, `systemd-imds`, python fake server, networking tools.
- **Integration role:** Validates cloud-metadata ingestion into credstore.
- **Risks:** Requires dummy interface and fake endpoint availability.
- **Study notes:** Demonstrates both “query” and “import credentials” flows.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.keyutil.sh`
- **Purpose:** Covers `systemd-keyutil` certificate/key operations and PKCS#7 generation correctness.
- **Important symbols/config:** generated RSA cert/key, `verify_pkcs7` helpers, hash algorithm loops.
- **Dependencies:** `systemd-keyutil`, `openssl`, helper framework.
- **Integration role:** Tests cryptographic utility features used in signing workflows.
- **Risks:** Hash-default assumptions explicitly tested (non-sha256 mismatch expected without explicit flag).
- **Study notes:** Clear demonstration of detached-signature wrapping into PKCS#7.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.machine-id-setup.sh`
- **Purpose:** `systemd-machine-id-setup` behavior under normal, invalid, and transient (read-only root) conditions.
- **Important symbols/config:** `root_mock/root_cleanup`, `--commit`, `--print`.
- **Dependencies:** `systemd-machine-id-setup`, mount utilities, helper framework.
- **Integration role:** Ensures machine-id fallback/transient commit semantics.
- **Risks:** Mount namespace manipulations can fail in restricted environments.
- **Study notes:** Good for understanding `/run/machine-id` transient pathway.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.machine-tags.sh`
- **Purpose:** Tests machine tags management via `hostnamectl`, unit conditions/asserts, and firstboot credential/CLI handling.
- **Important symbols/config:** `get_tags_from_file()`, tag normalization checks (sorted/dedup), `ConditionMachineTag`.
- **Dependencies:** `hostnamectl`, `systemd-run`, optional `systemd-firstboot`.
- **Integration role:** Validates machine-tag persistence and policy consumption by unit conditions.
- **Risks:** Hostnamed state carryover avoided via explicit reset; still sensitive to service state.
- **Study notes:** Strong reference for tag syntax validation and precedence rules.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.mount.sh`
- **Purpose:** `systemd-mount/systemd-umount` list output and functional mount tests (tmpfs, overlay, bind file), path canonicalization safety.
- **Important symbols/config:** `--canonicalize={no,yes}` validation against symlink/`..` traversals.
- **Dependencies:** `systemd-mount`, `systemd-umount`, `losetup` (optional), filesystem tools.
- **Integration role:** Tests mount helper correctness and security checks.
- **Risks:** Requires mount capability and overlayfs availability.
- **Study notes:** Good coverage of target-inode auto-creation behavior.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.mute-console.sh`
- **Purpose:** Exercises `systemd-mute-console` CLI and Varlink mute operations in executable and socket modes.
- **Important symbols/config:** multiple `systemd-notify --fork` invocations, explicit `--kernel/--pid1`.
- **Dependencies:** `systemd-mute-console`, `varlinkctl`, `systemd-notify`.
- **Integration role:** Confirms console muting control surface works through both interfaces.
- **Risks:** Timing-sensitive short-lived background processes.
- **Study notes:** Useful sample for Varlink-callable standalone executables.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.network-generator.sh`
- **Purpose:** Verifies network-generator consumes credential files into runtime network config files.
- **Important symbols/config:** `LoadCredential=network.*.50-testme` drop-in for `systemd-network-generator.service`.
- **Dependencies:** `systemctl`, `systemd-network-generator`.
- **Integration role:** Tests credential-driven dynamic network config generation.
- **Risks:** Service restart ordering and daemon reload required.
- **Study notes:** Minimal but clear credential-to-config path test.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.networkctl.sh`
- **Purpose:** Broad `networkctl` edit/cat/mask/unmask semantics for file and live-interface views, including drop-ins and runtime configs.
- **Important symbols/config:** random file names for `.network/.netdev/.link`, runtime `EDITOR` scripting, `@ifname:type` selectors.
- **Dependencies:** `networkctl`, `systemd-networkd`, `ip`, `systemd-networkd-wait-online`, helper asserts.
- **Integration role:** Validates config editing UX and mapping between interface and backing unit files.
- **Risks:** Requires networkd active, udev behavior may vary.
- **Study notes:** Very practical guide to `networkctl edit/cat` edge behavior.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.path.sh`
- **Purpose:** Tests `systemd-path` outputs, suffix handling, XDG user-dirs parsing, env-var validity checks.
- **Important symbols/config:** custom `/root/.config/user-dirs.dirs`, absolute-vs-relative `$HOME` behavior.
- **Dependencies:** `systemd-path`, assert helpers.
- **Integration role:** Protects path resolution logic, especially XDG overrides and sanitization.
- **Risks:** Runs as root and assumes `/root` home semantics.
- **Study notes:** Concise spec-like test for user-dir parsing rules.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.pty-forward.sh`
- **Purpose:** Validates `systemd-pty-forward` basic command execution and signal forwarding to child process.
- **Important symbols/config:** generated `/tmp/child` trap script, `/tmp/ready` and `/tmp/int` markers.
- **Dependencies:** `systemd-pty-forward`, `timeout`, shell signals.
- **Integration role:** Confirms PTY relay process correctly propagates SIGINT.
- **Risks:** Timing races handled with `timeout` polling.
- **Study notes:** Good minimal signal-forwarding regression test.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.report.sh`
- **Purpose:** Exercises `systemd-report` metrics/describe/list-sources/generate/upload; validates varlink metric providers and HTTP/HTTPS upload paths.
- **Important symbols/config:** fake report servers, TLS cert generation, extra-header upload check.
- **Dependencies:** `systemd-report`, `varlinkctl`, `jq`, `openssl`, fake python server.
- **Integration role:** End-to-end coverage for telemetry extraction and export.
- **Risks:** Network listener timing and cert trust wiring.
- **Study notes:** Useful for understanding report plugin endpoints and upload invocation.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.run.sh`
- **Purpose:** Massive `systemd-run`/`run0` feature matrix: services/scopes/timers/paths/sockets, env inheritance, identities, properties, interactive modes, PAM/session behavior, job modes.
- **Important symbols/config:** many transient unit checks in `/run/systemd/transient`, `PARENT_FOO`, `run0` alias tests.
- **Dependencies:** `systemd-run`, `systemctl`, `systemd-analyze`, `jq`, `run0`/PAM config, user manager for `testuser`.
- **Integration role:** Core CLI contract/regression suite for transient-unit orchestration.
- **Risks:** Highly environment-dependent (namespaces, PAM, user manager, ASAN exclusions).
- **Study notes:** Primary reference script for advanced `systemd-run` semantics.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.sbsign.sh`
- **Purpose:** Tests `systemd-sbsign` online and offline signing workflows against `systemd-boot` EFI binary.
- **Important symbols/config:** generated cert/key, `--prepare-offline-signing`, `--signed-data*`.
- **Dependencies:** `systemd-sbsign`, `openssl`, `sbverify`, systemd-boot EFI binaries.
- **Integration role:** Validates secure-boot signing helper correctness and signature append behavior.
- **Risks:** Skips where dependencies absent; requires systemd-boot artifacts.
- **Study notes:** Clear offline-signing recipe.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.sh`
- **Purpose:** Wrapper to execute AUX-UTILS subtests.
- **Important symbols/config:** `run_subtests`, `/testok`.
- **Dependencies:** `test-control.sh`.
- **Integration role:** Suite entrypoint.
- **Risks:** None beyond subtests.
- **Study notes:** Standard harness wrapper.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.socket-activate.sh`
- **Purpose:** Tests `systemd-socket-activate` with `--accept`, `--inetd`, `--now`, and negative option combos.
- **Important symbols/config:** port `1234`, `socat` backend checks.
- **Dependencies:** `systemd-socket-activate`, `systemd-notify`, `socat`.
- **Integration role:** Validates one-shot/socket-activation CLI behavior and handoff.
- **Risks:** Port conflicts; socat version differences (`ACCEPT-FD`).
- **Study notes:** Good for understanding option compatibility constraints.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.socket-proxyd.sh`
- **Purpose:** End-to-end `systemd-socket-proxyd` forwarding test using Unix backend and TCP front socket.
- **Important symbols/config:** generated transient units `test-proxyd.{socket,service}`, helper `proxy_echo`.
- **Dependencies:** `systemd-socket-proxyd`, `socat`, `systemd-run`.
- **Integration role:** Confirms proxyd activation and bidirectional payload integrity (including large payload).
- **Risks:** Socket startup timing; service cleanup on failure.
- **Study notes:** Practical minimal deployment pattern.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.ssh.sh`
- **Purpose:** Validates systemd-managed ssh socket endpoints (`.host`, unix-local, machine transport, optional vsock/scp).
- **Important symbols/config:** runtime key generation, root authorized_keys modification, temporary sshd config drop-in.
- **Dependencies:** `ssh`, `sshd`, `ssh-keygen`, `systemctl`, optional `scp`, `vsock_loopback`.
- **Integration role:** Confirms endpoint/socket wiring for ssh transports used by systemd tooling.
- **Risks:** Security-sensitive local auth changes; ASAN skip for known crash path.
- **Study notes:** Includes several transport URI forms for ssh integration testing.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.sysusers.sh`
- **Purpose:** Tests `systemd-sysusers` user lock-state semantics and resilience to non-responsive NSS userdb socket.
- **Important symbols/config:** `u` vs `u!` entries, tmpfs mount over `/run/systemd/userdb`.
- **Dependencies:** `systemd-sysusers`, `userdbctl`, user management tools.
- **Integration role:** Validates account creation flags and NSS fallback robustness.
- **Risks:** Requires root and mutates local users.
- **Study notes:** Good targeted regression for NSS socket hang scenario.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.userdbctl.sh`
- **Purpose:** Broad `userdbctl` coverage: local/foreign IDs, JSON round-trips, `-F` input path, NSS fallback behavior, dynamic-user edge case.
- **Important symbols/config:** foreign UID range checks (`2147352576+`), open_tree syscall filter tests.
- **Dependencies:** `userdbctl`, `systemd-sysusers`, `systemd-run`, `busctl`, `jq`.
- **Integration role:** Protects user/group record lookup semantics across backends.
- **Risks:** User/group creation/deletion and service toggling.
- **Study notes:** Strong reference for “foreign-*” synthetic namespace behavior.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.varlinkctl-job.sh`
- **Purpose:** Tests `io.systemd.Job` Varlink API: list filters, stream requirement, cancel/clear-all, error cases.
- **Important symbols/config:** dynamically created `varlink-test-job.service`, job ID extraction via `jq`.
- **Dependencies:** `varlinkctl`, `systemctl`, `jq`.
- **Integration role:** Verifies job-management API contract in manager Varlink surface.
- **Risks:** Job timing/race around async start.
- **Study notes:** Useful call examples for filtered/non-filtered job enumeration.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.varlinkctl-metrics.sh`
- **Purpose:** Smoke tests for `io.systemd.Metrics` interface discovery and streaming list/describe calls.
- **Important symbols/config:** `varlinkctl info/list-methods/introspect --more call`.
- **Dependencies:** `varlinkctl`, report socket.
- **Integration role:** Ensures metrics Varlink endpoint is callable and introspectable.
- **Risks:** Endpoint availability.
- **Study notes:** Minimal interface probing template.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.varlinkctl-network.sh`
- **Purpose:** Smoke tests `io.systemd.Network` varlink endpoint.
- **Important symbols/config:** `Describe` call.
- **Dependencies:** `varlinkctl`, network Varlink socket.
- **Integration role:** Confirms network varlink service basic operability.
- **Risks:** networkd/socket availability.
- **Study notes:** Very small API liveness check.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.varlinkctl-unit.sh`
- **Purpose:** Very broad `io.systemd.Unit` Varlink tests: listing/filtering, context/runtime subtype presence, property-setting failures, user manager calls, and deep `StartTransient` feature/error matrix.
- **Important symbols/config:** transient cleanup stack, `expect_invalid_parameter()`, JSON construction with `jq -cn`.
- **Dependencies:** `varlinkctl`, `systemctl`, `jq`, `systemd-run`.
- **Integration role:** Major contract test for unit-management API and transient unit creation schema.
- **Risks:** High complexity and timing sensitivity; many environment-dependent unit types.
- **Study notes:** Best source for current `StartTransient` supported/unsupported field behavior.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.varlinkctl.sh`
- **Purpose:** Comprehensive `varlinkctl` CLI and transport tests (unix/exec/ssh-exec/ssh-unix), IDL validation, manager interactions, protocol upgrade, and `serve` mode.
- **Important symbols/config:** fake ssh wrappers, temporary python upgrade server, `--upgrade --exec` flows.
- **Dependencies:** `varlinkctl`, `jq`, `systemctl`, `systemd-socket-activate`, `socat`, Python.
- **Integration role:** Core varlink client tool regression suite across discovery, invocation, streaming, and upgraded raw transport.
- **Risks:** Multi-service/socket timing and manager reexec sequencing.
- **Study notes:** Key reference for advanced varlinkctl patterns and protocol-upgrade semantics.

### `sources/base-system/systemd/test/units/TEST-74-AUX-UTILS.vpick.sh`
- **Purpose:** Tests `systemd-vpick` versioned artifact selection by version/arch/type/property and root-directory resolution interactions.
- **Important symbols/config:** synthetic `.v` trees in `/var/lib/machines`, architecture-conditional expectations, `--resolve`.
- **Dependencies:** `systemd-vpick`, `systemd-dissect`, `systemd-run`, `busctl`, mount utils.
- **Integration role:** Validates version-picking algorithm used for versioned machine/root trees.
- **Risks:** Arch-dependent outputs; bind-mount/symlink resolution behavior.
- **Study notes:** Good executable spec of `.v` naming and precedence rules.

