# Research: sources/base-system/systemd/docs/PACKAGE_METADATA_FOR_EXECUTABLE_FILES.md

Source group: `group-008417-4ed872e3f6e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/docs/OPTIMIZATIONS.md`
- Purpose: Historical guidance for minimizing systemd boot time, split into local tuning and upstream optimization ideas.
- Important symbols/config: Kernel cmdline toggles (`selinux=0`, `plymouth.enable=0`, `quiet`), masking units, avoiding `systemd-udev-settle.service`, initrd bypass patterns, suggested service model changes (`Type=notify`, socket activation).
- Dependencies: Assumes systemd tooling (`systemd-analyze`, bootchart), distro service units (many Fedora-specific examples), kernel/cgroup/fs capabilities.
- Integration role: Developer/operator tuning reference plus backlog of potential upstream performance work.
- Risks/study notes: Contains old distro/version assumptions and aggressive tradeoffs (security, maintainability, portability); treat as profiling-driven ideas, not defaults.

## `sources/base-system/systemd/docs/OSC_CONTEXT.md`
- Purpose: Redirect stub.
- Important symbols/config: Points to UAPI spec URL for OSC context.
- Dependencies: External canonical spec hosted at uapi-group.org.
- Integration role: Keeps legacy doc path alive while moving normative content out of tree.
- Risks/study notes: Local repo has no protocol details; research must continue at linked spec.

## `sources/base-system/systemd/docs/PACKAGE_METADATA_FOR_EXECUTABLE_FILES.md`
- Purpose: Redirect stub.
- Important symbols/config: Points to UAPI spec URL for package metadata for executables.
- Dependencies: External UAPI spec.
- Integration role: Migration pointer from old in-tree docs to shared spec location.
- Risks/study notes: No local technical content; treat as pointer only.

## `sources/base-system/systemd/docs/PASSWORD_AGENTS.md`
- Purpose: Defines systemd ask-password agent/querier protocol for system-level and per-user passphrase prompts.
- Important symbols/config: Watch directories `/run/systemd/ask-password/` and `$XDG_RUNTIME_DIR/systemd/ask-password/`; `ask.xxxx` INI keys (`Message=`, `Socket=`, `NotAfter=`, `Echo=`, `AcceptCached=`); AF_UNIX datagram reply format with `+`/`-`.
- Dependencies: `inotify`, UNIX sockets, privilege escalation path (`pkexec` + `systemd-reply-password`), optional `.path` activation units.
- Integration role: Contract between password producers (queriers) and UI frontends (agents) during boot/runtime.
- Risks/study notes: Timeout/cancel handling is mandatory; multiple concurrent prompts are expected; unknown INI keys must be ignored for forward compatibility.

## `sources/base-system/systemd/docs/PAX_CONTROL_GROUPS.md`
- Purpose: Historical cgroup cooperation guidance, now explicitly marked outdated.
- Important symbols/config: Strong update banner redirects to systemd high-level cgroup APIs and `/CONTROL_GROUP_INTERFACE`.
- Dependencies: Legacy cgroupfs model, systemd unit/cgroup behavior, older controller mount conventions.
- Integration role: Context for why direct cgroupfs sharing advice was replaced by manager-mediated control.
- Risks/study notes: Do not implement new code from this doc’s low-level recommendations; use bus APIs instead.

## `sources/base-system/systemd/docs/PORTABILITY_AND_STABILITY.md`
- Purpose: Defines systemd compatibility promise and portability scope.
- Important symbols/config: Stable set includes `libsystemd` API, D-Bus/Varlink, unit format, CLI contracts (not human-readable output); unstable set includes internal sockets and internal state machines.
- Dependencies: Release process (`NEWS` deprecations), man-page-documented behavior, Linux-only core assumptions.
- Integration role: Decision framework for integrators on which interfaces are safe to depend on.
- Risks/study notes: Stability applies after release; behavior fixes can still change semantics while preserving API shape.

## `sources/base-system/systemd/docs/PORTABLE_SERVICES.md`
- Purpose: Concept and operational guide for portable services (`portablectl`, `systemd-portabled`).
- Important symbols/config: `attach`/`detach`/`reattach`; unit name-prefix matching; generated drop-ins with `RootImage=` and `PORTABLE=` metadata; profile model (`trusted`, `default`, `strict`, `nonetwork`); optional `PORTABLE_PREFIXES=` and `PORTABLE_SCOPE=`.
- Dependencies: OS-tree images, unit files inside image, `os-release`, mount points, optional extension images with overlay semantics.
- Integration role: Packaging/deployment model that makes image-contained services appear as native systemd units.
- Risks/study notes: Image path stability matters (move breaks `RootImage=`); profile selection is security-critical; extension compatibility fields must match base image.

## `sources/base-system/systemd/docs/PORTING_TO_NEW_ARCHITECTURES.md`
- Purpose: Maintainer checklist for enabling new CPU architectures.
- Important symbols/config: Touch points include `architecture.[ch]`, GPT type tables, Meson EFI arch mapping, syscall tables, seccomp logic, base filesystem dirs, virtualization detection.
- Dependencies: Linux syscall ABI, GPT/UAPI partition specs, EFI naming conventions, architecture-specific boot protocol support.
- Integration role: Ensures consistent behavior across boot, partition discovery, seccomp, and tooling on new arches.
- Risks/study notes: Missing any checklist item causes subtle runtime/boot incompatibilities rather than obvious compile failures.

## `sources/base-system/systemd/docs/PREDICTABLE_INTERFACE_NAMES.md`
- Purpose: Rationale and behavior for predictable NIC names introduced in systemd v197.
- Important symbols/config: Naming policies (`eno*`, `ens*`, `enp*`, `enx*`, fallback `eth*`), opt-out methods (`99-default.link` mask, custom `.link`, `net.ifnames=0`).
- Dependencies: udev naming policy, firmware topology data, optional precedence from biosdevname/custom rules.
- Integration role: Baseline network naming policy to avoid probe-order instability.
- Risks/study notes: Improves determinism but reduces “always eth0” assumptions; scripts must avoid hardcoded legacy names.

## `sources/base-system/systemd/docs/PRESET.md`
- Purpose: Explains package preset policy mechanism separating enablement policy from mechanism.
- Important symbols/config: `.preset` files under `/usr/lib/systemd/system-preset/`; `systemctl preset` in package scripts; distro default policy examples.
- Dependencies: Distribution packaging conventions, post-install scriptlets, optional spin/site override layers.
- Integration role: Central policy control for which units are enabled by default at install time.
- Risks/study notes: Without preset files, implied behavior is “enable everything”; packaging migration is required for consistent outcomes.

## `sources/base-system/systemd/docs/PRESSURE.md`
- Purpose: Defines systemd PSI-based resource pressure handling protocol for memory/CPU/IO.
- Important symbols/config: Env vars `*_PRESSURE_WATCH` and optional `*_PRESSURE_WRITE`; inode-type-specific polling behavior (`POLLPRI` vs `POLLIN`); manager knobs `*PressureWatch=` and `*PressureThresholdSec=`.
- Dependencies: Linux PSI, cgroups, `poll()`, optional `sd-event` helpers (`sd_event_add_*_pressure`).
- Integration role: Standard contract between service manager and service payload for proactive pressure response.
- Risks/study notes: Must implement inode-type handling correctly; `/dev/null` explicitly disables handling; default CPU/IO callbacks are no-op.

## `sources/base-system/systemd/docs/RANDOM_SEEDS.md`
- Purpose: Deep design note on entropy initialization and systemd’s early-boot RNG strategy.
- Important symbols/config: `getrandom()` modes including `GRND_INSECURE`; `systemd-random-seed.service`; `SYSTEMD_RANDOM_SEED_CREDIT`; `systemd.random_seed=`; systemd-boot ESP seed + EFI system token flow.
- Dependencies: Kernel RNG semantics, UEFI interfaces, virtio-rng, TPM/firmware RNG sources, initrd/boot-loader pipeline.
- Integration role: Security/performance guidance for boot-time randomness across physical, VM, and image-clone scenarios.
- Risks/study notes: Kernel-cmdline seed is test-only and insecure; cloned images without proper seed hygiene are a major threat model.

## `sources/base-system/systemd/docs/RELEASE.md`
- Purpose: Procedural release checklist for regular and stable systemd releases.
- Important symbols/config: Ordered tasks around NEWS, versioning (`meson.version` with `~rc`), tags, generated artifacts, milestone/branch/OBS/docs updates.
- Dependencies: Build system (`ninja` targets), Git signing/tags, GitHub/OBS/Salsa workflows.
- Integration role: Institutional release playbook reducing missed steps across RC/final/stable streams.
- Risks/study notes: Several steps are branch- or phase-specific (`[RC1]`, `[FINAL]`); misordering can desync published artifacts and metadata.

## `sources/base-system/systemd/docs/RESOLVED-VPNS.md`
- Purpose: Practical DNS routing patterns for integrating VPN clients with `systemd-resolved`.
- Important symbols/config: Search domains, routing domains (`~domain`, `~.`), `default-route` behavior, longest-suffix match rule, D-Bus API (`SetLinkDomains`, `SetLinkDefaultRoute`) and `resolvectl` equivalents.
- Dependencies: Per-link DNS config model in resolved, VPN interface lifecycle, optional reverse zones (`in-addr.arpa`/`ip6.arpa`).
- Integration role: Implementation guide for “corporate” split DNS vs “privacy” full-tunnel DNS.
- Risks/study notes: Ordering matters (set domains/default-route before DNS servers/interface up); search-domain misuse can create name-resolution security surprises.

## `sources/base-system/systemd/docs/ROOTFS_DISCOVERY.md`
- Purpose: Reference architecture for UEFI boot chain: boot loader, UKI, initrd rootfs discovery.
- Important symbols/config: `systemd-boot`, `systemd-stub`, UKI, ESP/XBOOTLDR placement, `LoaderDevicePartUUID`/`LoaderDevicePartURL`, `root=`/`mount.usr=` overrides, image policy and integrity options.
- Dependencies: UEFI, Boot Loader Spec/UAPI docs, GPT discoverable partitions, optional network boot and measured/secure boot tooling.
- Integration role: End-to-end model tying artifact placement, automatic discovery, and trust boundaries.
- Risks/study notes: Distros may deviate; security model depends on correct protection of sidecars and rootfs, not just signed EFI binaries.

## `sources/base-system/systemd/docs/ROOT_STORAGE_DAEMONS.md`
- Purpose: Defines supported model for storage daemons needed by rootfs backing stacks.
- Important symbols/config: Daemons must originate in initrd and survive until exitrd; legacy `argv[0][0]='@'` kill-spree exemption; modern `SurviveFinalKillSignal=yes`; recommended unit flags (`DefaultDependencies=no`, `RefuseManualStop=yes`, etc.).
- Dependencies: initrd/exitrd shutdown flow, PID1 final-kill behavior, cgroup/unit ownership.
- Integration role: Avoids shutdown dependency loops for root-backed storage technologies.
- Risks/study notes: Running such daemons from rootfs is explicitly unsupported/buggy; daemon spawning via udev/user command double-fork is discouraged.

## `sources/base-system/systemd/docs/SECURITY.md`
- Purpose: Security vulnerability reporting policy and intake channels.
- Important symbols/config: Private reporting via GitHub Security Advisory or `systemd-security@redhat.com`; report quality requirements (main reproducibility, real boundary violation, end-to-end reproducer).
- Dependencies: Coordinated disclosure with distros and contributor/security-team subscription model.
- Integration role: Standard process for confidential triage and coordinated fixes.
- Risks/study notes: Public issue tracker is unsuitable for embargoed issues; no guaranteed remediation timeline.

## `sources/base-system/systemd/docs/SEPARATE_USR_IS_BROKEN.md`
- Purpose: Explains why booting with split, not-pre-mounted `/usr` is operationally broken.
- Important symbols/config: Early-boot dependency failures from `/usr` binaries/libs/data; recommendation to pre-mount `/usr` in initramfs or merge `/usr`.
- Dependencies: udev rule execution timing, early boot services, distro filesystem layout policy.
- Integration role: User/admin-facing warning rationale and migration direction.
- Risks/study notes: Failures are often silent/degraded-functionality rather than hard failures, making diagnosis difficult.

## `sources/base-system/systemd/docs/SYSLOG.md`
- Purpose: Requirements for BSD-style syslog daemons to cooperate with journald/systemd.
- Important symbols/config: Must be socket-activated via `syslog.socket`; listen on `/run/systemd/journal/syslog` (not `/dev/log`); unit needs `StandardOutput=null`, `Alias=syslog.service`, `Requires=syslog.socket`.
- Dependencies: journald forwarding behavior, service unit metadata, SCM credentials handling.
- Integration role: Compatibility contract for external syslog implementations in systemd environments.
- Risks/study notes: Direct socket binding or non-socket-activated design breaks early logging and service stdout/stderr capture.

## `sources/base-system/systemd/docs/SYSTEMD_FILE_HIERARCHY_REQUIREMENTS.md`
- Purpose: Minimal filesystem/mount requirements for systemd host boot.
- Important symbols/config: `/`, `/usr`, `/etc` must be mounted before host systemd; `/dev`, `/proc`, `/sys`, `/run` expected as mount points with auto mounts; `/var` writable before `local-fs.target`.
- Dependencies: initrd strategy, mount unit ordering, devtmpfs/procfs/sysfs/tmpfs support.
- Integration role: Baseline contract for distro/system image layout compatibility.
- Risks/study notes: Non-devtmpfs boots unsupported; split `/usr` needs initrd-managed pre-mount.

## `sources/base-system/systemd/docs/TEMPORARY_DIRECTORIES.md`
- Purpose: Secure usage guidance for `/tmp` and `/var/tmp` plus cleanup/aging semantics.
- Important symbols/config: Prefer `mkstemp`/`mkdtemp`/`O_TMPFILE`/`memfd_create`; `PrivateTmp=`; tmpfiles aging defaults (10d `/tmp`, 30d `/var/tmp`); lock-based aging exclusion via `flock`.
- Dependencies: tmpfs behavior, `systemd-tmpfiles`, file-lock semantics, early-boot target ordering.
- Integration role: Hardening and reliability guidance for service/application temporary storage.
- Risks/study notes: Guessable names are local DoS/security risk; long-lived temp data must account for automated cleanup.

## `sources/base-system/systemd/docs/TESTING_WITH_SANITIZERS.md`
- Purpose: Practical instructions for running systemd with ASan/UBSan locally and in mkosi.
- Important symbols/config: `SANITIZERS=address,undefined`, Meson `-Db_sanitize=...`, runtime env (`ASAN_OPTIONS`, `UBSAN_OPTIONS`), clang dynamic sanitizer linking (`-shared-libasan`, `LD_LIBRARY_PATH`, `compiler-rt`).
- Dependencies: Compiler toolchain differences (gcc vs clang), mkosi version, runtime symbolizer libraries.
- Integration role: Contributor testing playbook to catch memory/UB issues before merge.
- Risks/study notes: Clang static-vs-dynamic sanitizer mismatch can break instrumented library loading in integration scenarios.

## `sources/base-system/systemd/docs/THE_CASE_FOR_THE_USR_MERGE.md`
- Purpose: Advocacy and technical rationale for `/usr` merge with myth/fact clarifications.
- Important symbols/config: Symlink model (`/bin -> /usr/bin`, etc.), compatibility/portability arguments, operational benefits (read-only vendor OS, sharing/snapshots).
- Dependencies: Initramfs-based boot, distro packaging layout, upstream build tooling expectations.
- Integration role: Policy/architecture justification document for distro maintainers.
- Risks/study notes: Strongly opinionated historical context; practical migration implications depend on distro legacy constraints.

## `sources/base-system/systemd/docs/TIPS_AND_TRICKS.md`
- Purpose: Operator-focused command cookbook for common systemd inspection/boot tasks.
- Important symbols/config: `systemctl`, `systemctl status`, `systemd-cgls`, cgroup-aware `ps`, default target symlinking, dependency introspection (`systemctl show -p`), `systemd --test`.
- Dependencies: Runtime systemd tooling availability and unit graph semantics.
- Integration role: Quick-reference examples for manual debugging and administration.
- Risks/study notes: Example outputs are historical; commands are illustrative and may differ on modern systems.

## `sources/base-system/systemd/docs/TPM2_PCR_MEASUREMENTS.md`
- Purpose: Canonical map of TPM PCR/NvPCR measurements performed by systemd components.
- Important symbols/config: PCRs 5/11/12/13/15 focus; components (`systemd-boot`, `systemd-stub`, `systemd-pcrextend`, `systemd-cryptsetup`, `systemd-tpm2-setup`); event types (`EV_IPL`, `EV_EVENT_TAG`); NvPCR metadata schema and base index defaults.
- Dependencies: UEFI event log, TPM2 NV index capabilities, boot pipeline, credential/key management, related UAPI registry.
- Integration role: Enables reproducible measured-boot policy design and PCR binding expectations.
- Risks/study notes: Measurements may expand over time; NvPCR reset/replay considerations make anchor-secret handling part of TCB.

## `sources/base-system/systemd/docs/TRANSIENT-SETTINGS.md`
- Purpose: Capability matrix of which unit properties are accepted for transient units over D-Bus.
- Important symbols/config: Extensive per-unit-type property lists; marks availability with `✓`; notes unsupported transient types (device/swap/target) and absent `[Install]` semantics.
- Dependencies: systemd manager D-Bus API and unit-type-specific property plumbing.
- Integration role: Authoritative integration checklist for tools creating transient units programmatically.
- Risks/study notes: Large matrix can drift with versions; callers should still handle property rejection gracefully.

## `sources/base-system/systemd/docs/TRANSLATORS.md`
- Purpose: Translator workflow for creating/updating/building `po` localization files.
- Important symbols/config: `ninja` targets `systemd-pot`, `systemd-update-po`, `systemd-gmo`; language code naming; commit hygiene around touched `.po` files.
- Dependencies: `gettext`, meson/ninja build setup, optional PO editor tooling.
- Integration role: Standard contribution process for i18n maintenance.
- Risks/study notes: `systemd-update-po` touches many files; contributors must isolate intended language changes.

