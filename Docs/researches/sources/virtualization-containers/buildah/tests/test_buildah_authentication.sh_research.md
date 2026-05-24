# Research: sources/virtualization-containers/buildah/tests/test_buildah_authentication.sh

Source group: `group-027310-366ac312aead`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/tests/mkcw.bats`
- **Purpose:** Validates confidential workload image flows (`mkcw`, `commit --cw`, `build --cw`) including encrypted disk output shape and content correctness.
- **Important symbols/config:** `mkcw_check_image()` (core verifier), `--type {sev,snp}` case-insensitivity checks, `--add-file`, `--ignore-attestation-errors`, passphrase/key via `${TEST_SCRATCH_DIR}/key`.
- **Dependencies:** `cryptsetup`, mount/umount, rootful environment, non-container execution, base images (`busybox`, `$SAFEIMAGE`, `alpine`), helper wrappers (`run_buildah`, `run_with_log`).
- **Integration role:** Regression coverage for CW image artifact contract (`disk.img`, `krun-sev.json`, executable `entrypoint`, sticky `/tmp`) and decrypted rootfs integrity.
- **Risks/study notes:** Crypto/mount cleanup is flaky (`luksClose` retry needed); test is highly environment-sensitive (kernel/device-mapper behavior, privileges).

### `sources/virtualization-containers/buildah/tests/mount.bats`
- **Purpose:** Tests `buildah mount` argument parsing, single/multi-container behavior, and mount listing output.
- **Important symbols/config:** `mount-flags-order-verification`, expected exit `125` for CLI misuse, `expect_line_count` and `/tmp` substring checks.
- **Dependencies:** Pulled `alpine`, helper APIs (`_prefetch`, `run_buildah`, `check_options_flag_err`).
- **Integration role:** Verifies CLI UX and basic storage mount orchestration.
- **Risks/study notes:** Output path assertions assume temp-path style mount roots; brittle if mount path formatting changes.

### `sources/virtualization-containers/buildah/tests/namespaces.bats`
- **Purpose:** Broad namespace/idmapping test matrix across `from`, `run`, and `bud` (user/net/ipc/pid/uts/cgroupns interactions).
- **Important symbols/config:** `general_namespace()`, `idmapping_check_map()`, `idmapping_check_permission()`, dynamic `uidmapargs/gidmapargs`, parsing `/proc/self/ns/*`, `/proc/*_map`.
- **Dependencies:** rootful capabilities, namespace support, optional `/etc/subuid`+`/etc/subgid`, runtime override (`RUNC_BINARY`), test Containerfiles.
- **Integration role:** Core behavioral guardrail for namespace defaults, overrides, mapping syntax, ownership propagation, and config-driven namespace policy.
- **Risks/study notes:** Very high combinatorial and environment variance; assumptions like subuid range length `65536` and grep-based parsing can break on host distro differences.

### `sources/virtualization-containers/buildah/tests/overlay.bats`
- **Purpose:** Validates overlay volume mode (`:O`) semantics, including reset behavior across runs and path parsing with colon.
- **Important symbols/config:** rootless+`fuse-overlayfs` gate, `STORAGE_DRIVER != vfs`, source ownership/permission preservation checks, escaped `\:` paths.
- **Dependencies:** `alpine`, filesystem permissions/chown, overlay-capable runtime/storage driver.
- **Integration role:** Ensures overlay mounts are ephemeral for container writes and non-mutating for host lowerdir.
- **Risks/study notes:** Sensitive to filesystem/driver differences; colon escaping tests can fail with shell parsing changes.

### `sources/virtualization-containers/buildah/tests/platforms.bats`
- **Purpose:** Checks platform resolution/inheritance in OCI layout outputs for scratch-based and base-image-based builds.
- **Important symbols/config:** `read_oci_layout_platform()`, `buildah version --json .buildPlatform`, `--platform` matrix (`linux/amd64`, `linux/arm64`, `linux/arm64/v8`).
- **Dependencies:** `jq`, OCI layout push/build flows, `busybox`.
- **Integration role:** Verifies architecture/variant metadata correctness and propagation through derived builds.
- **Risks/study notes:** Assumes manifest index order (`manifests[0]`) and exact blob structure.

### `sources/virtualization-containers/buildah/tests/policy.json`
- **Purpose:** Test signature policy fixture that accepts all images.
- **Important symbols/config:** `"default": [{"type": "insecureAcceptAnything"}]`.
- **Dependencies:** Consumed by many tests via `$WITH_POLICY_JSON` / `--signature-policy`.
- **Integration role:** Removes signature-policy friction so tests focus on other behaviors.
- **Risks/study notes:** Intentionally insecure; should remain test-only.

### `sources/virtualization-containers/buildah/tests/pull.bats`
- **Purpose:** Exhaustive `buildah pull` coverage: transports, policy modes, arch/platform selection, auth, encryption, registries policy, disk-space failures.
- **Important symbols/config:** `--policy {always,missing,never}`, `--all-tags`, `--arch`, `--platform`, `BUILD_REGISTRY_SOURCES`, encrypted pull with `--decryption-key`.
- **Dependencies:** local test registry (`start_registry`), docker daemon for `docker-daemon:` transport, openssl keygen, registry conf fixtures.
- **Integration role:** Primary regression suite for image acquisition behavior and error messaging.
- **Risks/study notes:** Networked/external image reliance can introduce flakiness; exact error-text matching may break on upstream library wording changes.

### `sources/virtualization-containers/buildah/tests/push.bats`
- **Purpose:** Validates `buildah push` across destinations, format conversion, auth paths, compression settings, encryption, and registry policy constraints.
- **Important symbols/config:** `--format {oci,v2s2}`, `--digestfile`, `--compression-format zstd`, `BUILD_REGISTRY_SOURCES`, authfile/cert-dir flows.
- **Dependencies:** optional docker/skopeo, local registry, openssl, policy fixtures.
- **Integration role:** Ensures export/distribution pipeline correctness and parity with configuration precedence (CLI vs `containers.conf`).
- **Risks/study notes:** Registry TLS/auth and compression assertions depend on external tooling output stability.

### `sources/virtualization-containers/buildah/tests/registries-cached.conf`
- **Purpose:** Registry remap config for CI-local cached mirror usage.
- **Important symbols/config:** `unqualified-search-registries`, remaps `docker.io`/`quay.io` to `127.0.0.1:60333`, `docker.io/library` to `/libpod`, `insecure=true`.
- **Dependencies:** CI VM local registry population assumptions.
- **Integration role:** Speeds and stabilizes tests by avoiding remote pull/rate-limit issues.
- **Risks/study notes:** Order-sensitive and environment-coupled to specific port/content layout.

### `sources/virtualization-containers/buildah/tests/registries.bats`
- **Purpose:** Confirms short-name and fully-qualified references resolve to same pulled image.
- **Important symbols/config:** local helper `registrypair()`, compare `.FromImageID`.
- **Dependencies:** retry pull, cleanup (`rm -a`, `rmi -a`), registry resolution config.
- **Integration role:** Guards short-name resolution consistency.
- **Risks/study notes:** Depends on registry alias/search behavior; cleanup-heavy.

### `sources/virtualization-containers/buildah/tests/registries.conf`
- **Purpose:** Main test registries configuration with mirrors and short-name aliases.
- **Important symbols/config:** mirror for `docker.io` to `mirror.gcr.io`, fallback mirror for `docker.io/library` to `quay.io/libpod`, `[aliases]` for common images.
- **Dependencies:** remote mirror availability.
- **Integration role:** Mitigates docker hub throttling and normalizes short-name pulls in tests.
- **Risks/study notes:** External mirror content drift can affect reproducibility.

### `sources/virtualization-containers/buildah/tests/registries.conf.block`
- **Purpose:** Fixture for blocked-registry behavior testing.
- **Important symbols/config:** marks `docker.io`, `registry.fedoraproject.org`, `registry.access.redhat.com` as `blocked=true`.
- **Dependencies:** used by pull policy tests.
- **Integration role:** Validates denial paths and policy errors.
- **Risks/study notes:** Simple static fixture; minimal risk.

### `sources/virtualization-containers/buildah/tests/registries.conf.hub`
- **Purpose:** Minimal fixture forcing unqualified resolution to `docker.io`.
- **Important symbols/config:** `unqualified-search-registries = ["docker.io"]`.
- **Dependencies:** pull/policy-denial tests.
- **Integration role:** Deterministic short-name target in registry policy scenarios.
- **Risks/study notes:** Minimal.

### `sources/virtualization-containers/buildah/tests/rename.bats`
- **Purpose:** Tests container rename success and collisions.
- **Important symbols/config:** rename by ID, same-name rejection, “name already in use” failure.
- **Dependencies:** pulled `alpine`/`busybox`.
- **Integration role:** CLI correctness for container identity lifecycle.
- **Risks/study notes:** Name expectations assume default naming format.

### `sources/virtualization-containers/buildah/tests/rm.bats`
- **Purpose:** Tests container removal semantics: single, multiple, all, conflicts, and error aggregation.
- **Important symbols/config:** `-a/--all` conflicts, ordered multi-error output checks, manifest-removal interaction.
- **Dependencies:** image pulls, manifest commands.
- **Integration role:** Ensures safe and predictable container cleanup paths.
- **Risks/study notes:** Line-by-line output assertions can be brittle.

### `sources/virtualization-containers/buildah/tests/rmi.bats`
- **Purpose:** Comprehensive image removal tests (`rmi`, `--all`, `--force`, `--prune`) including parent/child and cache scenarios.
- **Important symbols/config:** prune behavior for dangling layers, conflicts (`--all` with names or `--prune`), cached-layer count checks.
- **Dependencies:** build/mount/commit workflows, layer cache builds.
- **Integration role:** Validates storage garbage-collection semantics and safety checks.
- **Risks/study notes:** Image-count assertions are sensitive to test-environment residue and cache implementation details.

### `sources/virtualization-containers/buildah/tests/rpc.bats`
- **Purpose:** Smoke tests for `buildah rpc` transport and argument/env forwarding.
- **Important symbols/config:** `rpc -l socket pwd`, `--env LISTENER`, `${GRPCNOOP_BINARY}` behavior.
- **Dependencies:** grpc noop binary availability, socket support.
- **Integration role:** Verifies RPC entrypoint wiring.
- **Risks/study notes:** Small but external-binary dependent.

### `sources/virtualization-containers/buildah/tests/run.bats`
- **Purpose:** Largest `buildah run` behavior suite: args parsing, env/user/group, mounts/volumes, networking/hosts/resolv, runtime flags, capabilities, exit codes, device mapping, hostname/containerenv.
- **Important symbols/config:** many helpers (`skip_if_no_runtime`, `find_oci_runtime`), key flags (`--mount`, `--volume`, `--network`, `--user`, `--valid-exit-codes`, `--runtime-flag`, `--terminal`).
- **Dependencies:** OCI runtime(s), SELinux tooling optional, root/rootless conditions, network availability, helper binaries (`WAIT_BINARY`, crash runtime).
- **Integration role:** Core execution-path regression coverage spanning runtime integration and container filesystem/network mutation rules.
- **Risks/study notes:** High flake surface due to host networking, runtime differences (crun/runc), and strict output matching.

### `sources/virtualization-containers/buildah/tests/sbom.bats`
- **Purpose:** Tests SBOM generation for commit/build across scanner presets and modes.
- **Important symbols/config:** `--sbom` presets (`syft*`, `trivy*`), output targets (`--sbom-output`, `--sbom-image-output`, purl variants), custom scanner commands.
- **Dependencies:** scanner images (`ghcr.io/anchore/syft`, `ghcr.io/aquasecurity/trivy`), build contexts, file compare.
- **Integration role:** Ensures SBOM metadata generation and image/local output consistency.
- **Risks/study notes:** External scanner image/tool changes may alter output content/format.

### `sources/virtualization-containers/buildah/tests/selinux.bats`
- **Purpose:** Validates SELinux labeling behavior for default, `label=disable` (spc), and explicit level settings.
- **Important symbols/config:** reads `/proc/self/attr/current`, checks role/type/range, `--security-opt label=...`.
- **Dependencies:** `selinuxenabled`, `id -Z`, `secon`, SELinux-enabled host.
- **Integration role:** Guards container process label correctness and consistency.
- **Risks/study notes:** Host policy variations can affect exact label strings.

### `sources/virtualization-containers/buildah/tests/sign.bats`
- **Purpose:** Tests image signing flows for commit/build/push/pull and signature stripping behavior.
- **Important symbols/config:** `_gpg_setup()`, temporary `GNUPGHOME`, `--sign-by`, `--remove-signatures`, manifest push signing failure to `dir:`.
- **Dependencies:** `gpg`, registry-independent `dir:` transport, signature file checks.
- **Integration role:** Verifies simple-signing integration and signature persistence semantics.
- **Risks/study notes:** GPG behavior differs by distro/version (`--pinentry-mode loopback` compatibility path included).

### `sources/virtualization-containers/buildah/tests/source-policy.bats`
- **Purpose:** End-to-end tests for source policy engine (`DENY`, `ALLOW`, `CONVERT`, wildcard matching, validation errors, first-match semantics).
- **Important symbols/config:** temporary JSON policy files with `rules[]`, `selector.identifier`, `matchType: WILDCARD`, `updates.identifier` for convert.
- **Dependencies:** build command with `--source-policy-file`, local Dockerfiles, prefetched images.
- **Integration role:** Validates policy enforcement layer for image source governance in builds.
- **Risks/study notes:** Error-string assertions may need updates if validator messages change.

### `sources/virtualization-containers/buildah/tests/source.bats`
- **Purpose:** Tests `buildah source` OCI source-image lifecycle (`create`, `add`, `push`, `pull`).
- **Important symbols/config:** validates `index.json` and blob digests/media types via `jq`, checks layer size/digest mutation across adds.
- **Dependencies:** `jq`, local registry for source push/pull, filesystem diff.
- **Integration role:** Regression coverage for source artifact feature and OCI source metadata integrity.
- **Risks/study notes:** Assumes deterministic directory structure and exact media types.

### `sources/virtualization-containers/buildah/tests/squash.bats`
- **Purpose:** Verifies layer squashing behavior for commit and Dockerfile builds, including cache interactions with `--layers`.
- **Important symbols/config:** `check_lengths()` on `.Docker/.OCIv1 RootFS.DiffIDs` and `History`, staged layer creation/removal checks.
- **Dependencies:** repeated build/commit/mount flows, random file content.
- **Integration role:** Ensures `--squash` semantics produce single-layer images without losing expected filesystem state.
- **Risks/study notes:** Layer-count assumptions tied to internal history handling; cache message matching (`Using cache`) is output-sensitive.

### `sources/virtualization-containers/buildah/tests/ssh.bats`
- **Purpose:** Tests BuildKit-style SSH mount support in `bud`.
- **Important symbols/config:** local `setup/teardown` manage `SSH_AUTH_SOCK`, `--ssh default=...`, fingerprint checks, containerfile SSH mount options.
- **Dependencies:** supported arches (`amd64`, `arm64`), `ssh-keygen`, optional `ssh-agent`, image `quay.io/hummingbird/git`.
- **Integration role:** Confirms ephemeral SSH secret availability during build and non-persistence in final image.
- **Risks/study notes:** Arch gate and agent behavior make this environment-sensitive.

### `sources/virtualization-containers/buildah/tests/subscriptions.bats`
- **Purpose:** Validates default mounts/secrets injection from custom mounts file, including permissions and symlink handling.
- **Important symbols/config:** `--default-mounts-file`, entries with implicit/explicit destination, permission assertions (`604`, `704`, `777`), bud verification.
- **Dependencies:** runtime support, local filesystem setup, `alpine`.
- **Integration role:** Covers subscription/secret mount plumbing for run and build flows.
- **Risks/study notes:** Permission checks may vary with umask/FS quirks if not controlled.

### `sources/virtualization-containers/buildah/tests/tag.bats`
- **Purpose:** Tests image and manifest tagging by name/ID.
- **Important symbols/config:** tag multiple aliases, verify container `.FromImage` and `.FromImageID`, manifest list retagging equivalence.
- **Dependencies:** pull/create images, manifest commands.
- **Integration role:** Ensures reference management correctness without changing underlying content.
- **Risks/study notes:** Depends on default repo prefix formatting (`localhost/...:latest`).

### `sources/virtualization-containers/buildah/tests/test_buildah_authentication.sh`
- **Purpose:** Manual end-to-end script for auth/TLS workflows against private Docker registry and Buildah commands (`push`, `from`, `commit`, `bud`).
- **Important symbols/config:** creates htpasswd and self-signed certs under `/root/auth`, starts docker registry with auth+TLS env vars, tests success/failure credential combinations.
- **Dependencies:** root privileges, `docker`, `systemctl`, `openssl`, network port `5000`.
- **Integration role:** Human-driven scenario script (not BATS) for validating real-world auth flows.
- **Risks/study notes:** Highly destructive/global (starts/stops services, deletes images/containers, interactive pause); not CI-safe as-is.

### `sources/virtualization-containers/buildah/tests/test_buildah_baseline.sh`
- **Purpose:** Manual baseline workflow script exercising many Buildah fundamentals on fresh systems.
- **Important symbols/config:** container creation/mount/copy/config/commit/push/bud/onbuild flows; installs/removes docker; uses ad-hoc Dockerfiles.
- **Dependencies:** root, package manager (`dnf`), network registries, docker service.
- **Integration role:** Tutorial-like smoke/regression script for broad functionality checks.
- **Risks/study notes:** Non-isolated system mutations (package install/remove, docker operations) and external dependency drift.

### `sources/virtualization-containers/buildah/tests/test_buildah_build_rpm.sh`
- **Purpose:** Builds Buildah RPMs inside containers, verifies resulting binary/version metadata, runs baseline tests before/after local RPM install.
- **Important symbols/config:** tarball from `git archive`, spec templating with `REPLACEWITHCOMMITID`, dual-container build/install pipeline.
- **Dependencies:** root, package manager, git, buildah, rpmbuild toolchain, network.
- **Integration role:** Validates packaging pipeline and self-hosted upgrade path.
- **Risks/study notes:** Very heavyweight and host-mutating (`install/remove buildah`), intended for dedicated VM.

### `sources/virtualization-containers/buildah/tests/test_buildah_rpm.sh`
- **Purpose:** BATS-based RPM build tests for CentOS7 and Fedora images plus spec placeholder guard.
- **Important symbols/config:** asserts `%global commit REPLACEWITHCOMMITID` exists, builds SRPM inputs from current git commit, checks built RPM version matches `buildah version`.
- **Dependencies:** runtime availability, yum/dnf in target build containers, network pulls.
- **Integration role:** CI-style packaging correctness regression for distro targets.
- **Risks/study notes:** Long-running and dependency-heavy; distro repos/tooling changes can break reproducibility.

### `sources/virtualization-containers/buildah/tests/test_runner.sh`
- **Purpose:** Wrapper to run BATS suite in parallel with timing.
- **Important symbols/config:** `bats -j $(nproc) --tap`, default `TMPDIR=/tmp`, `execute()` echo wrapper.
- **Dependencies:** `bats`, `nproc`, bash.
- **Integration role:** Standard test entrypoint for local/CI invocation.
- **Risks/study notes:** Parallel execution can expose hidden test interdependence and shared-state races.

### `sources/virtualization-containers/buildah/tests/tutorial.bats`
- **Purpose:** Confidence test for tutorial binary cgroup behavior.
- **Important symbols/config:** runs `${TUTORIAL_BINARY}`, extracts section between `CUT START`/`CUT END`, checks absence of `init.scope`.
- **Dependencies:** runtime, rootful non-chroot environment, `quay.io/libpod/alpine`.
- **Integration role:** Protects tutorial/library consumer behavior around cgroup namespace expectations.
- **Risks/study notes:** Output-format dependent parsing; failures if tutorial output markers change.

### `sources/virtualization-containers/buildah/tests/umount.bats`
- **Purpose:** Tests `buildah umount` argument validation and unmount behavior for single/multiple/all containers.
- **Important symbols/config:** flag-order misuse checks (`-a`, `--all`), success/failure exit code expectations.
- **Dependencies:** mounted containers from `alpine`, helper wrappers.
- **Integration role:** Complements `mount.bats` for mount lifecycle robustness.
- **Risks/study notes:** Relies on deterministic mount state from prior commands in each test case.

