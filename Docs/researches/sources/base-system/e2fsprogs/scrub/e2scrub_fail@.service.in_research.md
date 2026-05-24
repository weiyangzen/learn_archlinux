# Research: sources/base-system/e2fsprogs/scrub/e2scrub_fail@.service.in

Source group: `group-001578-2dc07b81cc47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/scrub/Makefile.in`
- **Purpose:** Build-time template for generating and installing `e2scrub` tooling, docs, config, and integration artifacts (udev, cron, systemd) based on feature flags.
- **Important symbols/config:** `PROGS`, `MANPAGES`, `CONFFILES`; conditional gates `HAVE_UDEV`, `HAVE_CROND`, `HAVE_SYSTEMD`; install target aggregators `INSTALLDIRS_TGT`, `INSTALL_TGT`, `UNINSTALL_TGT`; substitution via `$(SUBSTITUTE_UPTIME)` and `@...@` vars.
- **Dependencies:** Autoconf-substituted paths/macros (`@MCONFIG@`, `@root_sbindir@`, etc.); install helpers from parent build system.
- **Integration role:** Central wiring point deciding which runtime integration path is shipped on a system (timer/service vs cron; helper binaries in `pkglibexecdir`; udev rules prefixes `96-`/`64-`).
- **Risks/study notes:** Behavior differs significantly by configure-time feature detection; duplicate `$(MANPAGES)` in `install:` is harmless but noisy; uninstall logic relies on exact prefixed filenames.

## `sources/base-system/e2fsprogs/scrub/e2scrub.8.in`
- **Purpose:** Manpage for single-target online scrub (`mountpoint` or `device`) of mounted ext2/3/4 on LVM.
- **Important symbols/config:** Options `-n`, `-r`, `-t`, `-V`; explains snapshot naming `lvname.e2scrub`; requires ~256MiB VG free space.
- **Dependencies:** Runtime tools described indirectly: LVM snapshotting, `e2fsck`, optional `fstrim`.
- **Integration role:** Operator-facing contract for semantics and exit-code expectations (inherits `e2fsck` exit code model).
- **Risks/study notes:** Clarifies “check not repair” intent; corruption path requires offline repair, so service consumers must not assume self-healing.

## `sources/base-system/e2fsprogs/scrub/e2scrub.conf.in`
- **Purpose:** Default config template for scrub behavior and notifications.
- **Important symbols/config:** `periodic_e2scrub`, `recipient`, `sender`, `snap_size_mb`, `fstrim`, `e2fsck_opts`, `scrub_all`.
- **Dependencies:** Sourced by shell scripts; key names are shell variable names.
- **Integration role:** Shared policy plane used by `e2scrub`, `e2scrub_all`, and failure mailer.
- **Risks/study notes:** Unsanitized shell sourcing means malformed/untrusted edits can execute code; comments imply defaults but effective defaults live in scripts.

## `sources/base-system/e2fsprogs/scrub/e2scrub.in`
- **Purpose:** Core scrub executor for one filesystem using LVM snapshot + `e2fsck` checks.
- **Important symbols/config:** `snap_size_mb`, `fstrim`, `e2fsck_opts`, `SERVICE_MODE`; functions `setup`, `check`, `teardown`, `mark_clean`, `mark_corrupt`; options `-n/-r/-t/-V`.
- **Dependencies:** `bash`, `lsblk`, `lvs/lvcreate/lvremove`, `dumpe2fs`, `e2fsck`, `tune2fs`, `udevadm`, optional `fstrim`.
- **Integration role:** Operational engine invoked directly, by `e2scrub_all`, or by systemd unit; sets exit behavior for orchestration and failure reporting.
- **Risks/study notes:** Uses `eval` on command output (`lsblk -P`, `lvs --nameprefixes`), so parsing assumptions are security-relevant; snapshot overflow handling can yield ambiguous “invalid snapshot” failures; journald correlation hack (`sleep 2`) indicates tight coupling to systemd log collection.

## `sources/base-system/e2fsprogs/scrub/e2scrub.rules.in`
- **Purpose:** udev rule to suppress user-visible `/dev/disk` links for scrub snapshots.
- **Important symbols/config:** Match `DM_LV_NAME=="*.e2scrub"`, set `UDISKS_IGNORE=1`, low `link_priority`.
- **Dependencies:** udev event properties for device-mapper LVs.
- **Integration role:** Keeps transient scrub snapshots out of normal disk discovery/desktop tooling paths.
- **Risks/study notes:** Pattern specificity is key; naming drift in snapshot suffix would break hiding behavior.

## `sources/base-system/e2fsprogs/scrub/e2scrub@.service.in`
- **Purpose:** Per-target systemd oneshot unit running `e2scrub`.
- **Important symbols/config:** `OnFailure=e2scrub_fail@%i.service`; hardened settings (`PrivateNetwork`, `ProtectSystem`, caps); `Environment=SERVICE_MODE=1`; `ExecStart=@root_sbindir@/e2scrub %f`.
- **Dependencies:** systemd, capability support, installed `e2scrub`.
- **Integration role:** Preferred execution path when systemd is present; failure chain feeds notification service.
- **Risks/study notes:** Needs CAP_SYS_ADMIN/CAP_SYS_RAWIO to function; hardening can break if future script requires extra FS/network access.

## `sources/base-system/e2fsprogs/scrub/e2scrub_all.8.in`
- **Purpose:** Manpage for orchestrating scrubs across all eligible ext* LVM filesystems.
- **Important symbols/config:** Options `-n`, `-r`, `-A`, `-V`; documents delegation to `e2scrub`.
- **Dependencies:** Same runtime stack as `e2scrub` plus discovery tooling.
- **Integration role:** User-facing behavior for fleet/local batch scrub operations.
- **Risks/study notes:** `-A` expands scope to unmounted FS; operators need to understand policy/config interaction with periodic mode.

## `sources/base-system/e2fsprogs/scrub/e2scrub_all.cron.in`
- **Purpose:** Cron schedule entries for non-systemd environments.
- **Important symbols/config:** Weekly scrub runner via `@pkglibexecdir@/e2scrub_all_cron`; daily stale snapshot reap via `e2scrub_all -A -r`; both gated by absence of `/run/systemd/system`.
- **Dependencies:** cron, helper scripts, root context.
- **Integration role:** Legacy scheduling fallback parallel to systemd timer/service model.
- **Risks/study notes:** Dual entries create independent cleanup cadence; timezone/DST behavior follows cron daemon.

## `sources/base-system/e2fsprogs/scrub/e2scrub_all.in`
- **Purpose:** Discovers targets and dispatches per-target scrubs (systemd unit start if available, direct call otherwise).
- **Important symbols/config:** `periodic_e2scrub`, `scrub_all`, `snap_size_mb`, `reap`, `scrub_args`; functions `ls_scan_targets`, `ls_reap_targets`, `escape_path_for_systemd`.
- **Dependencies:** `bash` (incl. `mapfile`), `lvs`, `lsblk`, `dumpe2fs`, `systemctl/systemd-escape`, `e2scrub`.
- **Integration role:** Control-plane orchestrator for timer/cron/service operations and stale snapshot cleanup.
- **Risks/study notes:** Reuses `eval` parsing of `lsblk -P`; exits success in service mode when deps missing (intentional anti-noise behavior, but masks configuration drift); relies on lvm selector semantics (`vg_free>=snap_size_mb`) that may exclude near-full VGs.

## `sources/base-system/e2fsprogs/scrub/e2scrub_all.service.in`
- **Purpose:** Systemd oneshot for periodic global scrub.
- **Important symbols/config:** AC-power/capability conditions; `SERVICE_MODE=1`; `ExecStart=@root_sbindir@/e2scrub_all`.
- **Dependencies:** systemd condition evaluators and installed script.
- **Integration role:** Timer target action for scheduled scrubs under systemd.
- **Risks/study notes:** AC-only condition can silently skip on battery-backed systems; monitoring should account for skipped runs vs failures.

## `sources/base-system/e2fsprogs/scrub/e2scrub_all.timer.in`
- **Purpose:** Systemd timer schedule for weekly scrub trigger.
- **Important symbols/config:** `OnCalendar=Sun ... 03:10:00`, `RandomizedDelaySec=60`, `Persistent=true`.
- **Dependencies:** systemd timer infrastructure.
- **Integration role:** Scheduling layer paired with `e2scrub_all.service`.
- **Risks/study notes:** Randomized delay slightly de-synchronizes starts; `Persistent=true` catches missed runs after downtime.

## `sources/base-system/e2fsprogs/scrub/e2scrub_all_cron.in`
- **Purpose:** Cron wrapper that only runs `e2scrub_all` when not on systemd and likely on AC power.
- **Important symbols/config:** `on_ac_power()` probes `/sys/class/power_supply` then `/proc/acpi/ac_adapter`; conservative exit behavior.
- **Dependencies:** bash, power-supply sysfs/proc interfaces, `e2scrub_all`.
- **Integration role:** Operational guard reducing battery impact in cron-based deployments.
- **Risks/study notes:** Power detection is heuristic and platform-dependent; “unknown power state => assume AC” may trigger scrubs on unsupported laptops.

## `sources/base-system/e2fsprogs/scrub/e2scrub_fail.in`
- **Purpose:** Sendmail-based notification script for failed per-target scrub services, including full unit status log.
- **Important symbols/config:** Inputs `mntpoint`; config overrides `recipient`/`sender` from `/etc/e2scrub.conf`; derives `service_name` via `systemd-escape`.
- **Dependencies:** `sendmail`, `systemctl`, systemd unit naming, hostname resolution.
- **Integration role:** Failure-reporting backend invoked by `e2scrub_fail@.service`.
- **Risks/study notes:** Depends on local MTA presence; sends very large status output (`--lines 4294967295`), which can bloat emails/log pipelines.

## `sources/base-system/e2fsprogs/scrub/e2scrub_fail@.service.in`
- **Purpose:** Systemd unit wrapper to execute failure email script per failed scrub target.
- **Important symbols/config:** `ExecStart=@pkglibexecdir@/e2scrub_fail "%f"`; runs as `User=mail`, `Group=mail`, with `SupplementaryGroups=systemd-journal`.
- **Dependencies:** systemd, journal group access, installed mailer script.
- **Integration role:** Attached via `OnFailure` from `e2scrub@.service`.
- **Risks/study notes:** Journal access permission is critical; missing group membership or hardened journal ACLs will break reports.

## `sources/base-system/e2fsprogs/scrub/e2scrub_reap.service.in`
- **Purpose:** Manual/boot-time capable systemd service to remove stale scrub snapshots (`e2scrub_all -A -r`).
- **Important symbols/config:** Security hardening mirrors scrub unit; `RemainAfterExit=no`; install target `multi-user.target`.
- **Dependencies:** systemd + core scrub scripts + LVM capabilities.
- **Integration role:** Recovery/maintenance path to clean abandoned `.e2scrub` snapshots.
- **Risks/study notes:** Could remove snapshots broadly when invoked; operational docs should clarify intended use vs normal scheduled cleanup.

## `sources/base-system/e2fsprogs/scrub/ext4.rules.in`
- **Purpose:** udisks policy rule to disable automount hints for ext-family filesystems.
- **Important symbols/config:** Match `ID_FS_TYPE` in `ext2|ext3|ext4|ext4dev|jbd`; set `UDISKS_AUTO=0`.
- **Dependencies:** udev/udisks property pipeline.
- **Integration role:** Hardening measure against unattended automount behavior (“evil maid” mitigation intent in comments).
- **Risks/study notes:** Impacts UX by suppressing automount defaults; applies broadly beyond scrub snapshots, so distro policy alignment matters.

