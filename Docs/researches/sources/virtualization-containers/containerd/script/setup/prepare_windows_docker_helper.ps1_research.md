# Research: sources/virtualization-containers/containerd/script/setup/prepare_windows_docker_helper.ps1

Source group: `group-028626-27a40a0b3331`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/script/setup/config-containerd`
- **Purpose:** Generates `/etc/containerd/config.toml` with runtime settings keyed off host SELinux status.
- **Important symbols/config:** `enable_selinux` auto-detected via `getenforce`; config sets `version = 2`, `overlayfs.slow_chown = true`, and CRI `enable_selinux`.
- **Dependencies:** `bash`, `getenforce` (optional), `sudo`, write access to `/etc/containerd`.
- **Integration role:** Baseline containerd daemon config for test/dev hosts, especially CRI behavior and overlayfs compatibility.
- **Risks:** `mkdir -p /etc/containerd` is not `sudo`-wrapped, so non-root execution can fail before `sudo tee`; `slow_chown=true` trades correctness fallback for performance cost.
- **Study notes:** The inline comment ties `slow_chown` to pre-5.19 kernels and idmap mount behavior; this is a compatibility-first default.

### FILE: `sources/virtualization-containers/containerd/script/setup/config-selinux`
- **Purpose:** Enforces requested SELinux mode from `SELINUX` env (`Disabled|Enforcing|Permissive`).
- **Important symbols/config:** `SELINUX` switch drives `setenforce` and optional selinuxfs mount/unmount.
- **Dependencies:** `getenforce`, `setenforce`, `mountpoint`, `mount`, `umount`; requires elevated privileges.
- **Integration role:** Host preconditioning step so later containerd/CRI tests run under explicit SELinux mode.
- **Risks:** Unmounting `/sys/fs/selinux` in `Disabled` path is invasive and host-global; wrong `SELINUX` value hard-fails.
- **Study notes:** Script exits cleanly when SELinux tooling absent, treating that as disabled environment.

### FILE: `sources/virtualization-containers/containerd/script/setup/critools-version`
- **Purpose:** Pins cri-tools checkout/version (`v1.35.0`) for `install-critools`.
- **Important symbols/config:** Single version token consumed via `cat`.
- **Dependencies:** None at runtime beyond reader scripts.
- **Integration role:** Reproducible test-toolchain pinning.
- **Risks:** Drift vs Kubernetes/containerd compatibility if not updated in lockstep.
- **Study notes:** Centralized pin file simplifies version bump PRs and diff review.

### FILE: `sources/virtualization-containers/containerd/script/setup/crun-version`
- **Purpose:** Pins `crun` release version (`1.27`) for `install-runc` when `RUNC_FLAVOR=crun`.
- **Important symbols/config:** Single version string.
- **Dependencies:** Used by curl download URL assembly.
- **Integration role:** Enables swapping OCI runtime implementation while keeping deterministic version.
- **Risks:** Arch-specific asset naming must continue matching release artifacts.
- **Study notes:** Pin is decoupled from `runc-version`, supporting flavor-based runtime selection.

### FILE: `sources/virtualization-containers/containerd/script/setup/enable_docker_tls_on_windows.ps1`
- **Purpose:** Generates Docker TLS cert material on Windows and restarts Docker service.
- **Important symbols/config:** Mandatory `IPAddresses`; always appends `127.0.0.1`; runs `stefanscherer/dockertls-windows:2.5.5`.
- **Dependencies:** Windows Docker engine, Hyper-V isolation support, Docker service control, filesystem access under `C:\ProgramData\docker` and `%USERPROFILE%\.docker`.
- **Integration role:** Prepares remote-secure Docker daemon access (port 2376 workflows).
- **Risks:** Trusts third-party image for cert generation; service restart disrupts running workloads.
- **Study notes:** Explicit `$LASTEXITCODE` check prevents silent partial setup.

### FILE: `sources/virtualization-containers/containerd/script/setup/enable_ssh_windows.ps1`
- **Purpose:** Installs/enables OpenSSH server, authorizes admin key, and sets default SSH shell.
- **Important symbols/config:** `SSHPublicKey` input; writes `%ProgramData%\ssh\administrators_authorized_keys`; ACL hardened to `Administrators` + `SYSTEM`; registry `HKLM:\SOFTWARE\OpenSSH\DefaultShell`.
- **Dependencies:** Windows capability cmdlets, service manager, ACL cmdlets, registry access.
- **Integration role:** Enables remote automation/control path for Windows test nodes.
- **Risks:** Entire script output redirected to `c:\output.txt`, reducing interactive visibility; replacing authorized_keys content is destructive.
- **Study notes:** ACL protection aligns with OpenSSH on Windows strict permission expectations.

### FILE: `sources/virtualization-containers/containerd/script/setup/imgcrypt-version`
- **Purpose:** Pins imgcrypt build target (`v2.0.0-rc.1`) for `install-imgcrypt`.
- **Important symbols/config:** Single version token.
- **Dependencies:** Consumed by installer script.
- **Integration role:** Deterministic encryption/decryption helper toolchain for container images.
- **Risks:** RC tag may carry pre-release instability.
- **Study notes:** Version is overrideable via `IMGCRYPT_VERSION`, so file is default, not hard lock.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-cni`
- **Purpose:** Builds Linux CNI plugins from source and installs binaries/config.
- **Important symbols/config:** `CNI_COMMIT` defaulted from `go list` module version; install paths `/opt/cni/bin` and `/etc/cni/net.d`; writes `10-containerd-net.conflist`.
- **Dependencies:** `go`, `git`, plugin repo build toolchain, optional `sudo`.
- **Integration role:** Provides pod/container networking primitives for containerd test runtime.
- **Risks:** Cloning and building live repo commit can break if toolchain/repo expectations shift; default IPv6 subnet is opinionated and may clash with environment.
- **Study notes:** Script is designed for both root and non-root contexts; `DESTDIR` support helps packaging/chroot builds.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-cni-windows`
- **Purpose:** Builds Windows CNI executables and writes NAT CNI config.
- **Important symbols/config:** Pins `windows-container-networking` commit; outputs `nat.exe`, `sdnbridge.exe`, `sdnoverlay.exe`; computes subnet from host NAT interface.
- **Dependencies:** `git`, `make`, Windows-compatible bash environment, PowerShell (`Get-NetIPAddress`), install utilities.
- **Integration role:** Networking bootstrap for Windows containerd test environments.
- **Risks:** `calculate_subnet` echoes `/$((32 - prefix_len))`, which appears inconsistent with expected CIDR prefix semantics; strong assumption that interface alias is exactly `vEthernet (nat)`.
- **Study notes:** Comments document why CNI `"name"` must match HCN network type contracts.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-critools`
- **Purpose:** Builds and installs `crictl`/`critest`, plus default `crictl` runtime endpoint config.
- **Important symbols/config:** `CRITEST_COMMIT` from `critools-version`; installs `ginkgo@v2.9.2`; writes `/etc/crictl.yaml` with containerd socket.
- **Dependencies:** `go`, `git`, `make`, optional `sudo`, cri-tools repo.
- **Integration role:** Core CRI conformance/integration test tooling for containerd.
- **Risks:** Mix of pinned and live tool dependencies can cause reproducibility issues; assumes `/run/containerd/containerd.sock`.
- **Study notes:** `sudo -E PATH=$PATH` workaround explicitly targets environments where `go` is not on default root path.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-dev-tools`
- **Purpose:** Installs pinned Go-based developer tooling used for linting, proto/codegen, docs, and API checks.
- **Important symbols/config:** Fixed versions for `go-fix-acronym`, `go-md2man`, `golangci-lint`, `protoc-gen-go-ttrpc`, `buf`.
- **Dependencies:** Working Go toolchain and module download access.
- **Integration role:** Standardizes contributor/dev CI toolchain.
- **Risks:** `golangci-lint v2` pin requires matching config compatibility; tool version drift vs CI can create false local pass/fail mismatch.
- **Study notes:** No `sudo`; installs to user `GOBIN`/`GOPATH/bin` by design.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-failpoint-binaries`
- **Purpose:** Builds and installs failpoint/testing-specific binaries (`cni-bridge-fp`, `containerd-shim-runc-fp-v1`, `runc-fp`, `loopback-v2`).
- **Important symbols/config:** Configurable install dirs via `CNI_BIN_DIR`, `SHIM_BIN_DIR`, `RUNCFP_BIN_DIR`, `LOOPBACKV2_BIN_DIR`.
- **Dependencies:** Containerd source tree `make` targets, `sudo install`.
- **Integration role:** Enables fault-injection and specialized E2E scenarios.
- **Risks:** Requires running from expected repo layout (`../..` resolution); hard `sudo` usage can fail in restricted CI.
- **Study notes:** Broader than header comment: actually installs four binaries, not two.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-gotestsum`
- **Purpose:** Installs `gotestsum` for formatted Go test execution/reporting.
- **Important symbols/config:** `GO111MODULE=on`; pinned `v1.8.2`.
- **Dependencies:** Go toolchain with module download.
- **Integration role:** Improves test output ergonomics in CI/local runs.
- **Risks:** Old pin may miss newer Go/test output compatibility fixes.
- **Study notes:** Minimal one-liner bootstrap script; likely called from larger setup workflows.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-imgcrypt`
- **Purpose:** Builds and installs imgcrypt tooling (`ctd-decoder`, `ctr-enc` via release target).
- **Important symbols/config:** `IMGCRYPT_VERSION` from pin file; `IMGCRYPT_REPO` override; `make containerd-release -e DESTDIR="${DESTDIR}/usr/local"`.
- **Dependencies:** `git`, `make`, Go/build deps required by imgcrypt project.
- **Integration role:** Adds encrypted image workflow support for containerd test/dev scenarios.
- **Risks:** Script assumes `DESTDIR` exists conceptually (empty default still works but path semantics matter for packaging).
- **Study notes:** Uses source build instead of prebuilt binaries, improving architecture flexibility at cost of build time.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-runc`
- **Purpose:** Installs OCI runtime implementation, either `runc` from source or `crun` binary masquerading as `runc`.
- **Important symbols/config:** `RUNC_FLAVOR` switch; pins from `runc-version`/`crun-version`; `install_crun` writes to `/usr/local/sbin/runc`.
- **Dependencies:** `git`, `make`, `go`, `curl`, optional `sudo`.
- **Integration role:** Supplies low-level runtime binary required by containerd.
- **Risks:** Comment says `/usr/local/go/bin` but actual install paths differ; `install_crun` bypasses checksum/signature validation; overwriting `runc` path can surprise existing setups.
- **Study notes:** `env -u VERSION make ...` prevents inherited version env from polluting build metadata.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-runhcs-shim`
- **Purpose:** Builds Windows shim `containerd-shim-runhcs-v1.exe` from hcsshim repo/tag.
- **Important symbols/config:** `RUNHCS_VERSION` pin file, `RUNHCS_REPO`, optional local source `HCSSHIM_SRC`, forced `GOOS=windows`.
- **Dependencies:** `git`, Go toolchain, vendor dependencies in hcsshim source.
- **Integration role:** Required Windows runtime shim for containerd on Windows hosts.
- **Risks:** No explicit checksum/trust verification for fetched source; branch/tag fallback checkout may resolve unexpectedly if names collide.
- **Study notes:** Supports offline/local-source builds via `HCSSHIM_SRC` to speed iterative development.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-seccomp`
- **Purpose:** Builds and installs libseccomp from source tarball.
- **Important symbols/config:** Hardcoded `SECCOMP_VERSION=2.5.5`; installs to `/usr/local`; runs `ldconfig`.
- **Dependencies:** `curl`, `tar`, C build toolchain (`configure`, `make`), `sudo`.
- **Integration role:** Provides seccomp library needed for runtime syscall filtering features/tests.
- **Risks:** Hardcoded version and direct internet fetch can age/security-drift; no signature verification step.
- **Study notes:** Uses temp dir and cleanup, reducing filesystem residue.

### FILE: `sources/virtualization-containers/containerd/script/setup/install-teststat`
- **Purpose:** Installs `teststat` utility for test result statistics.
- **Important symbols/config:** `GO111MODULE=on`; pinned `v0.1.3`.
- **Dependencies:** Go toolchain.
- **Integration role:** Supplemental CI/test analytics tool.
- **Risks:** Older pin may not track current Go ecosystem changes.
- **Study notes:** Kept intentionally minimal like other single-tool installers.

### FILE: `sources/virtualization-containers/containerd/script/setup/prepare_env_windows.ps1`
- **Purpose:** Provisions Windows host for containerd build/test execution.
- **Important symbols/config:** Disables Defender real-time monitoring; installs Chocolatey and packages (`mingw`, `git`, `golang 1.26.3`, `make`, `nssm`); persists PATH; installs `go-junit-report`; downloads `crictl v1.35.0`.
- **Dependencies:** Admin PowerShell, internet access, Chocolatey, package feeds, GitHub release availability.
- **Integration role:** End-to-end bootstrap for CI workers or ephemeral dev VMs.
- **Risks:** Disabling Defender reduces host security posture; uses old Chocolatey bootstrap package URL/version; heavy reliance on external package/network stability.
- **Study notes:** Writes diagnostic artifacts to `C:\Logs\go-env.txt` for reproducibility debugging.

### FILE: `sources/virtualization-containers/containerd/script/setup/prepare_windows_docker_helper.ps1`
- **Purpose:** Enables Hyper-V/SSH, installs Docker, opens firewall ports, and reboots.
- **Important symbols/config:** Adds inbound rules for `22` and `2376`; installs Docker via `DockerMsftProvider`.
- **Dependencies:** Windows optional features/capabilities, PowerShell package providers, PSGallery/NuGet access, reboot permission.
- **Integration role:** Prepares a Windows Docker-capable helper machine for container-related workflows.
- **Risks:** Forced reboot is disruptive; provider/module availability can vary across Windows versions; opening `2376` requires proper TLS hardening elsewhere.
- **Study notes:** Works as coarse-grained machine bootstrap, not idempotent fine-grained config management.

### FILE: `sources/virtualization-containers/containerd/script/setup/runc-version`
- **Purpose:** Pins `runc` source tag (`v1.4.2`) for installer.
- **Important symbols/config:** Single tag token.
- **Dependencies:** Consumed by `install-runc`.
- **Integration role:** Runtime reproducibility across CI/dev.
- **Risks:** Must stay compatible with containerd expectations and kernel/userland features.
- **Study notes:** Comment in installer advises coordinating updates with `go.mod` module references.

### FILE: `sources/virtualization-containers/containerd/script/setup/runhcs-version`
- **Purpose:** Pins Windows shim source tag (`v0.15.0-rc.1`) for `install-runhcs-shim`.
- **Important symbols/config:** Single version token (release candidate).
- **Dependencies:** Used in git fetch/checkout workflow.
- **Integration role:** Deterministic Windows shim build target.
- **Risks:** RC versions may introduce instability compared to stable releases.
- **Study notes:** Pairing with `GOOS=windows` build indicates explicit Windows runtime lane support.

