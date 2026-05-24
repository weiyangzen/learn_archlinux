### `sources/base-system/util-linux/Documentation/releases/v2.33-ReleaseNotes`
- **Purpose:** Captures the 2.33 feature jump: new `choom`, namespace-aware `mount/umount`, `fstrim` behavior changes, and broader JSON/output modernization.
- **Important symbols/configuration:** `--namespace <pid|path>`, `fstrim -A|--fstab`, `fstrim --dry-run`, `hwclock --delay`, `setpriv --reset-env/--pdeathsig`, `su --whitelist-environment`, `lsblk --sysroot`, libsmartcols JSON typed fields.
- **Dependencies:** Kernel namespaces, `/proc` + `/sys` for offline `lsblk` testing, systemd `fstrim.service` semantics, libmount/libsmartcols/libblkid evolution.
- **Integration role:** Establishes core patterns used later: typed JSON outputs, stronger path/sysfs abstractions, and namespace-safe mount workflows.
- **Risks:** Backward-compat break for JSON parsers expecting strings; operational change from `fstrim -a` style to `--fstab` semantics in service contexts; environment-handling changes may alter privilege/session behavior.
- **Study notes:** Use as baseline for comparing `lsblk`, `fstrim`, namespace, and privilege-tool behavior in 2.34+.

### `sources/base-system/util-linux/Documentation/releases/v2.34-ReleaseNotes`
- **Purpose:** Focuses on structural rewrites and safety hardening, especially `lsblk` graph processing and FUSE/user unmount improvements.
- **Important symbols/configuration:** `hardlink` (introduced, not default-enabled), `lsblk --dedup/--merge`, `mount --all -o remount`, `unshare -S/-G/-R/-w`, `fstrim --quiet`, build `--enable-asan`.
- **Dependencies:** libsmartcols grouping (N:M tree relations), libblkid without libuuid dependency, systemd unit hardening for `fstrim`/`uuidd`, kernel/userland support for FUSE unmount rules.
- **Integration role:** Bridges 2.33 groundwork into richer tree-model tooling (`lsblk`) and safer service/runtime defaults.
- **Risks:** `lsblk` output/tree behavior changes can break scripts; `fstrim` warning policy changed (quiet now explicit); remount/filter semantics can surprise automation.
- **Study notes:** Track this release when diagnosing multipath/WWN dedup or FUSE unmount regressions.

### `sources/base-system/util-linux/Documentation/releases/v2.35-ReleaseNotes`
- **Purpose:** Major PTY/session logging expansion and process-signal reliability upgrades.
- **Important symbols/configuration:** `kill --timeout` via pidfd, `script --log-* --logging-format --echo`, new `scriptlive`, enhanced `scriptreplay --summary/--stream`, `dmesg --noescape`, `mount --target-prefix`, experimental dm-verity (`--with-cryptsetup`).
- **Dependencies:** Kernel pidfd support, shared PTY session code (`su`/`script`), optional libcryptsetup for verity, `lsblk --sysroot` with `/dev/<devname>` text attributes.
- **Integration role:** Introduces a reusable PTY/logging architecture and safer signal choreography; extends mount workflows for chroot/container-style targets.
- **Risks:** Logging stdin can expose secrets if misconfigured; dm-verity path is experimental; `sfdisk --move-data` defaulting away from fsync trades safety for speed.
- **Study notes:** Key release for terminal-session observability and replay tooling design.

### `sources/base-system/util-linux/Documentation/releases/v2.36-ReleaseNotes`
- **Purpose:** Operational safety and namespace/platform integration release with new lock discipline and IRQ tooling.
- **Important symbols/configuration:** `--lock` + `LOCK_BLOCK_DEVICE`, new `irqtop`/`lsirq`, `unshare/nsenter` time namespace support, `fdisk --list-details --noauto-pt`, `sfdisk --relocate`, `mount ID=`, `fstrim --listed-in`, build `--disable-hwclock-gplv3`, `--with-cryptsetup=dlopen`.
- **Dependencies:** `flock(2)` for block-device coordination, udev for `ID=` mounts, optional libeconf support for `login.defs` readers, optional/dlopen cryptsetup integration.
- **Integration role:** Tightens race avoidance with udev/other disk tools and improves container/image workflows (GPT relocation, namespace options).
- **Risks:** Locking may cause new contention/timeouts in existing scripts; `ID=` mount depends on udev presence/consistency; time-namespace flags can be kernel-version sensitive.
- **Study notes:** Treat as the start of explicit cross-tool disk locking policy in util-linux.

### `sources/base-system/util-linux/Documentation/releases/v2.37-ReleaseNotes`
- **Purpose:** Large ecosystem transition release: AsciiDoc manpage pipeline, `lscpu` reimplementation, new `uclampset`, and expanded filesystem/mount introspection.
- **Important symbols/configuration:** `--disable-asciidoc`, `blkid --hint`, `findmnt --shadowed`, `umount --recursive` over-mount support, `column --table-columns-limit`, `cfdisk --read-only`, `lsblk` `FSROOTS`/`MOUNTPOINTS`, experimental Meson build.
- **Dependencies:** asciidoctor + po4a toolchain, kernel >=5.8 assumption behind dropped mountinfo inconsistency workaround, SMBIOS + `/sys` for new `lscpu`.
- **Integration role:** Reshapes documentation build/translation workflow and modernizes hardware reporting for heterogeneous CPU systems.
- **Risks:** Tooling dependency changes for packagers; `lscpu` and `lsblk` output structure changes can impact parsers; hardlink implementation swap changes CLI/behavior compatibility.
- **Study notes:** Critical milestone for downstream docs packaging and CPU-topology data consumers.

### `sources/base-system/util-linux/Documentation/releases/v2.38-ReleaseNotes`
- **Purpose:** Adds Linux-focused observability (`lsfd`), richer mount semantics, and further hardening/compatibility cleanup.
- **Important symbols/configuration:** `--enable-poman`, `mount --mkdir`, `X-mount.subdir=`, new `lsfd` + `-Q` filter engine, `dmesg --json`, `hardlink --reflinks/--skip-reflinks --method=...`, `lsblk --noempty --zoned`, `nsenter --wdns`, `rename --all/--last`, `unshare --map-users/--map-groups/--map-auto`.
- **Dependencies:** Linux `/proc`-centric design for `lsfd`, libsmartcols filtering/JSON typing, kernel/filesystem reflink capability, crypto API-backed hash comparison path in `hardlink`.
- **Integration role:** Strengthens util-linux as a Linux-native observability and storage-management suite; extends translated manpage pipeline into practical packaging knobs.
- **Risks:** `lsfd` interface maturity risk (new command, fast-evolving columns/options); behavior shifts in `su` RLIMIT reset can affect workloads; new mount and namespace mapping options may expose policy/security edge cases.
- **Study notes:** Use this release as reference for modern fd/process inspection (`lsfd`) and for scripting against new JSON/shell-friendly output modes across tools.
