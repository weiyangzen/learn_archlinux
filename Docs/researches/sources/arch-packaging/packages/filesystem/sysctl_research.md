# Research: sources/arch-packaging/packages/filesystem/sysctl

## Purpose
Arch default kernel tunables installed as `/usr/lib/sysctl.d/10-arch.conf`.

## Important symbols/config
- `fs.inotify.max_user_instances = 1024`
- `fs.inotify.max_user_watches = 524288`
- `vm.max_map_count = 1048576`
- `net.ipv4.tcp_keepalive_time = 120`
- Comments reference Arch bug/news/RFC rationale sources.

## Dependencies
- Applied by `systemd-sysctl` at boot.

## Integration role
Provides distro baseline tuning for developer workloads and modern app expectations.

## Risks
- Kernel-default divergence can affect memory/network behavior; upstream changes may require reevaluation.

## Study notes
- File intentionally narrow and rationale-documented rather than broad tuning dump.
