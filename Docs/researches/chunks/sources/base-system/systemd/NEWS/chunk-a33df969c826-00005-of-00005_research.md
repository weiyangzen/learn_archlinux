## CHUNK Notes: `sources/base-system/systemd/NEWS` (chunk-a33df969c826-00005-of-00005)

### Purpose
This chunk is a historical changelog segment (roughly systemd v214 back to v38-era entries). It documents feature introductions, defaults, deprecations, removals, packaging requirements, and migration guidance across core systemd components (`PID 1`, `journald`, `logind`, `udev`, `networkd`, `nspawn`, `systemctl`, and `sd-*` APIs).

### Important Symbols / Configuration Surface
- Unit and service hardening/control: `RestrictAddressFamilies=`, `PrivateDevices=`, `RuntimeDirectory=`, `CPUQuota=`, `FailureAction=`, `RebootArgument=`, `SystemCallFilter=`/`SystemCallArchitectures=`, `KillMode=mixed`.
- Timer behavior: `AccuracySec=`, `Persistent=`, `WakeSystem=`, `DefaultTimerAccuracySec=`, `OnCalendar=` updates.
- Network stack evolution: introduction of `systemd-networkd`, `systemd-resolved` (early form), `systemd-networkd-wait-online`, `network-pre.target`.
- Container/machine management: `systemd-machined`, `machinectl` verbs, many `systemd-nspawn` flags (`--image`, `--network-*`, `--register`, `--keep-unit`, `--drop-capability`, `--bind`, etc.).
- Journal/logging: `systemd-journal-remote`, `journalctl --list-boots`, `--cursor`, `--since/--until`, `--disk-usage`, message catalog, FSS verification, gateway daemon.
- Unit composition and overrides: `.d` drop-ins, reset-by-empty assignment semantics, `.include` deprecation/removal guidance.
- Library/API transitions: consolidation into `libsystemd.so`; growth of `sd-bus`, `sd-event`, `sd-rtnl`, `sd-resolve`; compatibility-libs warnings.
- Boot/discovery behavior: Discoverable Partitions support, GPT auto-discovery additions, initrd integration, kernel cmdline knobs (`systemd.setenv=`, `fsck.repair=`, `kdbus`, `net.ifnames=0`, etc.).

### Dependencies and External Interfaces
- Strong kernel feature coupling: cgroups, seccomp, namespaces, watchdogs, EFI vars, `name_to_handle_at()`, virtualization/container primitives.
- Security frameworks: SELinux, AppArmor, SMACK, IMA hooks appear repeatedly.
- Packaging/distribution integration: explicit mentions of RPM macros, required system users/groups (`systemd-timesync`, `systemd-journal*`), path/name migrations, config file renames.
- Legacy interop boundaries: SysV script handling changes, deprecated tcpwrap integration, removed legacy facilities/options.

### Integration Role
For repository-wide source research, this file is the authoritative migration history and semantic change log. It explains why certain unit options, defaults, command behaviors, and filesystem locations differ by release. It is critical for:
- backport/forward-port decisions,
- interpreting old docs/scripts,
- identifying when an option appeared/changed/was removed,
- avoiding assumptions that “current behavior” has always existed.

### Risks
- High risk of applying obsolete guidance directly: many entries explicitly deprecate/remove prior behavior (`.include`, old lib split, legacy SysV facilities, tcpwrap, older paths/config names).
- Kernel-dependent features may silently fail on mismatched environments.
- Packaging assumptions (users/groups/macros/path migrations) can break installs/upgrades if ignored.
- Experimental tracks noted in-file (notably historical `kdbus`) were unstable and unsafe for production per the text itself.

### Study Notes
- Treat this chunk as versioned context, not current-state documentation.
- Cross-check any option/command against the target systemd version before using.
- Build a quick “introduced/changed/removed” matrix for frequently used knobs (`Private*`, timers, networking, journalctl filters, nspawn flags).
- Prioritize man pages/specs for current behavior; use NEWS primarily to explain drift and compatibility issues.
