# Research: sources/virtualization-containers/qemu/tests/vm/conf_example_aarch64.yml

Source group: `group-036998-8a7ea2d654b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/vm/Makefile.include`
- **Purpose:** Top-level VM test/build orchestration for QEMU guest images and in-guest QEMU builds.
- **Important symbols/configuration:** `VM_PYTHON`/`VM_VENV` bootstrap hack, `VM_VENV_TOKEN` dependency markers, host-arch image selection (`X86_IMAGES`, `ARM64_IMAGES`, `USE_TCG`), cache location `~/.cache/qemu-vm/images`, user overrides (`BUILD_TARGET`, `QEMU_CONFIG`, `QEMU_LOCAL`, `TARGET_LIST`, `EXTRA_CONFIGURE_OPTS`, etc.).
- **Dependencies:** GNU Make, Python + `mkvenv.py`, optional `genisoimage`, optional EFI firmware file, per-guest scripts in `tests/vm/*`.
- **Integration role:** Binds per-OS Python VM builders into standard targets (`vm-build-*`, `vm-build-all`, `vm-clean-all`, troubleshooting boot targets).
- **Risks:** `vm-boot-serial-%` hardcodes `qemu-system-x86_64` (not arch-aware), image list depends on host arch + optional tools, `--force` rebuild behavior can hide stale-image issues if not used intentionally.
- **Study notes:** This file is the operator interface; understand target composition and env var matrix first before diving into guest scripts.

## FILE: `sources/virtualization-containers/qemu/tests/vm/README`
- **Purpose:** Minimal pointer to canonical VM testing docs.
- **Important symbols/configuration:** None.
- **Dependencies:** `docs/devel/testing/main.rst`.
- **Integration role:** Redirects maintainers to broader testing documentation.
- **Risks:** No local usage guidance; readers must consult external doc.
- **Study notes:** Treat this directory as code-first; this README is only a signpost.

## FILE: `sources/virtualization-containers/qemu/tests/vm/aarch64vm.py`
- **Purpose:** Shared aarch64 VM helpers (config defaults, version gating, EFI pflash image setup).
- **Important symbols/configuration:** `CURRENT_CONFIG`, `QEMU_AARCH64_MIN_VERSION=3`, backward-compat `DEFAULT_CONFIG` for v3 behavior, `create_flash_images()`, `get_pflash_args()`.
- **Dependencies:** `basevm` helpers, `qemu.utils.kvm_available`, host tools `dd`, valid EFI image path.
- **Integration role:** Used by aarch64 guest scripts (`ubuntu.aarch64`, `centos.aarch64`) to construct bootable firmware-backed VM launches.
- **Risks:** Mutable dict aliasing (`config = CURRENT_CONFIG` and `config = default_config`) can leak updates across calls/classes; hard exit paths (`exit(1/3)`) reduce recoverability; external `dd` assumptions.
- **Study notes:** Check mutation semantics if extending defaults; copying dicts defensively would reduce cross-test contamination.

## FILE: `sources/virtualization-containers/qemu/tests/vm/basevm.py`
- **Purpose:** Core VM lifecycle framework: argument parsing, image download/cache, QEMU launch, console automation, SSH control, build/test execution.
- **Important symbols/configuration:** `DEFAULT_CONFIG`, `BOOT_DEVICE`, `BaseVM` methods (`boot`, `wait_ssh`, `console_*`, `gen_cloud_init_iso`, `parse_config`, `main`), env override `QEMU`, yaml config key `qemu-conf`.
- **Dependencies:** `qemu.machine.QEMUMachine`, `qemu.utils` helpers, host tools (`wget`, `sha256sum/sha512sum`, `ssh`, `chmod`, `genisoimage`, archive script), key files under `tests/keys`.
- **Integration role:** Every guest script subclasses `BaseVM`; Makefile calls those scripts uniformly, so this module defines the behavioral contract.
- **Risks:** heavy reliance on interactive installer prompts (fragile to distro UI changes), brittle QEMU version parsing by token position, frequent direct exits/Exceptions, command execution with minimal retry logic.
- **Study notes:** This is the primary abstraction boundary; understand `main()` flow and `build_image()` override expectations before modifying any guest file.

## FILE: `sources/virtualization-containers/qemu/tests/vm/centos-8-aarch64.ks`
- **Purpose:** Kickstart automation for CentOS aarch64 install media.
- **Important symbols/configuration:** disk layout/autopart, text mode install, repo source, network setup, timezone, package group `@^server-product-environment`, shutdown at completion.
- **Dependencies:** Anaconda/kickstart environment and expected device naming (`vda`, `enp0s1`).
- **Integration role:** Installer recipe asset for CentOS-based image creation workflows.
- **Risks:** File naming suggests CentOS 8 while VM script targets CentOS Stream 9 cloud image; possible drift/staleness.
- **Study notes:** Verify whether still consumed by current centos workflow or retained for legacy path.

## FILE: `sources/virtualization-containers/qemu/tests/vm/centos.aarch64`
- **Purpose:** Builds CentOS Stream 9 aarch64 VM image and runs in-guest QEMU builds.
- **Important symbols/configuration:** `DEFAULT_CONFIG.install_cmds` (dnf + docker repo/package), long `ssh_timeout`, class `CentosAarch64VM` (`name="centos9.aarch64"`), cloud image URL pinned by filename date.
- **Dependencies:** `basevm`, `aarch64vm`, `qemu-img`, root SSH provisioning, cloud-init behavior.
- **Integration role:** Implements Makefile target `vm-build-centos.aarch64`; uses shared aarch64 EFI/pflash boot customization.
- **Risks:** Script filename vs class `name` mismatch can confuse generated artifacts/config lookup; `subprocess.run(['cp',...])` unchecked return; install command list split by commas is sensitive to commas in command text.
- **Study notes:** Boot override mirrors Ubuntu aarch64 path; review both together when changing aarch64 boot mechanics.

## FILE: `sources/virtualization-containers/qemu/tests/vm/conf_example_aarch64.yml`
- **Purpose:** Example YAML overrides for VM runtime/build parameters on aarch64.
- **Important symbols/configuration:** top-level `qemu-conf`, auth fields, `cpu/machine/memory`, complex `qemu_args` NUMA sample, DNS/boot device/SSH port/install command overrides.
- **Dependencies:** `python3-yaml` and `basevm.parse_config`.
- **Integration role:** Demonstrates supported override surface for all VM scripts, especially aarch64 tuning.
- **Risks:** Comments mention `ssh_key`/`ssh_pub_key`, but code expects `ssh_key_file`/`ssh_pub_key_file`; user confusion likely.
- **Study notes:** Treat as illustrative, not schema-validated; config mistakes fail at runtime.

## FILE: `sources/virtualization-containers/qemu/tests/vm/conf_example_x86.yml`
- **Purpose:** Example YAML overrides for x86 VM scripts.
- **Important symbols/configuration:** `qemu-conf` with user creds, key file paths, machine/memory, NUMA `qemu_args`, fixed `ssh_port: 5555`.
- **Dependencies:** Same YAML path as basevm.
- **Integration role:** Operational template for deterministic x86 test environments.
- **Risks:** Fixed SSH port can conflict on shared CI hosts; example may be copied blindly.
- **Study notes:** Good reference for how multiline `qemu_args` are consumed by `shlex.split()` in `BaseVM`.

## FILE: `sources/virtualization-containers/qemu/tests/vm/freebsd`
- **Purpose:** FreeBSD VM image provisioning and package setup for QEMU build/test execution.
- **Important symbols/configuration:** pinned FreeBSD CI image URL+SHA256, `FREEBSD_CONFIG` CPU tweak, interactive installer/account setup via console automation, package install via lcitool JSON.
- **Dependencies:** `xz`, `qemu-img`, FreeBSD boot/login prompt stability, `generated/<name>.json` package list.
- **Integration role:** One concrete `BaseVM` subclass for BSD coverage in VM test matrix.
- **Risks:** Long prompt-driven flow is fragile to upstream image prompt changes; modifies `/etc/rc.local` for device permissions (security/maintainability tradeoff).
- **Study notes:** Useful reference for complex non-cloud-init provisioning pattern.

## FILE: `sources/virtualization-containers/qemu/tests/vm/haiku.x86_64`
- **Purpose:** Haiku VM image provisioning from Vagrant libvirt box, then dependency bootstrap.
- **Important symbols/configuration:** custom `HAIKU_CONFIG` with vagrant SSH keys and `qemu_args: -device VGA`, requirements package list, Haiku-specific source archive device path.
- **Dependencies:** Vagrant box URL+SHA256, Haiku `pkgman`, bundled vagrant keypair.
- **Integration role:** Extends matrix beyond Linux/BSD; validates QEMU buildability on Haiku userspace.
- **Risks:** Repo URLs and package names pinned to `r1beta5` may age quickly; root and guest users both `vagrant` with empty passwords rely entirely on key auth.
- **Study notes:** Compare with BSD scripts for differences in disk/device naming and package manager flows.

## FILE: `sources/virtualization-containers/qemu/tests/vm/netbsd`
- **Purpose:** Fully automated NetBSD install + post-install configuration + package bootstrap.
- **Important symbols/configuration:** ISO URL+SHA512, `pkgs` list, `ipv6=False` workaround, many `console_wait_send` installer interactions, post-install security/perf tweaks.
- **Dependencies:** NetBSD installer text UI stability, `pkgin`, host proxy env support.
- **Integration role:** NetBSD lane in VM matrix; demonstrates handling slow installer steps with extended console timeout.
- **Risks:** Extremely prompt-sensitive automation; network/proxy behavior can cause flaky installs; writes permissive device access and disables PaX mprotect.
- **Study notes:** Key example of why `BaseVM.console_*` APIs exist; useful for diagnosing timeout and prompt mismatch failures.

## FILE: `sources/virtualization-containers/qemu/tests/vm/openbsd`
- **Purpose:** Automated OpenBSD installation and environment prep for QEMU builds.
- **Important symbols/configuration:** pinned OpenBSD 7.8 ISO+SHA256, manual partitioning sequence, SSH/user setup, post-install system tweaks (`fstab`, `login.conf`, `installurl`).
- **Dependencies:** OpenBSD installer interaction flow, `pkg_add`, lcitool-generated package JSON.
- **Integration role:** OpenBSD matrix lane with stricter manual install scripting than cloud images.
- **Risks:** Prompt-sequence fragility; security-sensitive changes (root SSH enabled, datasize infinity, wxallowed on `/home`) increase test convenience but reduce hardening.
- **Study notes:** Partitioning script is a high-maintenance area when installer wording changes.

## FILE: `sources/virtualization-containers/qemu/tests/vm/ubuntu.aarch64`
- **Purpose:** Ubuntu aarch64 VM definition layered on `UbuntuVM` with aarch64 boot/firmware behavior.
- **Important symbols/configuration:** `DEFAULT_CONFIG` (older CPU/machine defaults, apt deps, `ssh_timeout=60`), pinned focal cloud image URL+SHA256, boot override adds pflash args and `-smp 8`.
- **Dependencies:** `aarch64vm`, `ubuntuvm`, cloud image availability, EFI file path.
- **Integration role:** Standard Linux aarch64 lane; shares most lifecycle with generic Ubuntu helper.
- **Risks:** Pinned Ubuntu 20.04-era image may become stale for modern toolchains; same mutable-config concerns inherited from aarch64 helper path.
- **Study notes:** Minimal class by design; behavior mostly inherited, so changes usually belong in `ubuntuvm.py` or `aarch64vm.py`.

## FILE: `sources/virtualization-containers/qemu/tests/vm/ubuntuvm.py`
- **Purpose:** Shared Ubuntu cloud-image provisioning logic for Ubuntu-derived VM scripts.
- **Important symbols/configuration:** `UbuntuVM.build_image()` pipeline: download, resize, cloud-init ISO, boot, wait for cloud-init completion, disable auto-upgrades, optional install commands, shutdown/rename.
- **Dependencies:** `basevm`, cloud-init conventions (`/var/lib/cloud/instance/boot-finished`), apt config file paths.
- **Integration role:** Reusable base for Ubuntu variants, reducing distro-specific duplication.
- **Risks:** `install_cmds` executed via `ssh_root` (non-checking) instead of strict check path can mask package-install failures; assumes legacy `/etc/apt/sources.list` format for `deb-src` enablement.
- **Study notes:** If reliability is a priority, tighten command checking and add explicit failure handling around install phase.

