# Research: sources/base-system/systemd/sysctl.d/50-coredump.conf.in

Source group: `group-008896-91593112da3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/sysctl.d/50-coredump.conf.in`

- **Purpose**: Defines kernel sysctl defaults for core-dump handling via `systemd-coredump`, including routing, concurrency, and SUID dump policy.
- **Important symbols/config**:
  - `kernel.core_pattern=|{{LIBEXECDIR}}/systemd-coredump ...`: pipes crashes to userspace handler instead of writing plain core files directly.
  - `kernel.core_pipe_limit=16`: allows up to 16 concurrent piped coredumps before kernel reaping behavior blocks/limits collection.
  - `fs.suid_dumpable=2`: enables “suidsafe” dumping for privileged/capability-bearing binaries.
  - `{{LIBEXECDIR}}` is a template variable resolved at build time.
- **Dependencies**:
  - Linux sysctl keys and core-dump semantics (`core(5)`, `proc(5)` behavior implied by comments).
  - `systemd-coredump` binary and `systemd-coredump@.service`.
  - Build templating pipeline (generated from `.in` file).
- **Integration role**: Installed as part of `sysctl.d` defaults when coredump support is enabled; aligns `core_pipe_limit` with `systemd-coredump.socket` connection capacity.
- **Risks**:
  - Misconfigured `core_pattern` path breaks crash capture entirely.
  - Raising dumpability (`fs.suid_dumpable=2`) increases sensitive-data exposure risk if storage/access controls are weak.
  - Concurrency mismatch with socket/service limits can cause dropped or delayed processing.
- **Study notes**: Compare with `systemd-coredump` unit/socket config and distro overrides in `/etc/sysctl.d` to understand effective crash pipeline.

## `sources/base-system/systemd/sysctl.d/50-default.conf`

- **Purpose**: Baseline kernel/network/filesystem hardening and behavior defaults for systemd-managed hosts.
- **Important symbols/config**:
  - `kernel.sysrq = 16`: restricts SysRq to sync-only behavior.
  - `kernel.core_uses_pid = 1`: appends PID to core filenames.
  - IPv4 source validation/routing hardening: `rp_filter`, `accept_source_route`, `promote_secondaries`.
  - `-net.ipv4.ping_group_range = 0 2147483647`: optional/non-fatal assignment for unprivileged ping groups.
  - `-net.core.default_qdisc = fq_codel`: optional default queuing discipline for bufferbloat mitigation.
  - `fs.protected_* = 1`: hardlink/symlink/regular/FIFO link protections.
  - Leading `-` entries indicate “ignore failure if key not present/unsupported”.
- **Dependencies**:
  - Kernel support for each sysctl key and feature.
  - `systemd-sysctl.service` parser behavior for wildcard keys and failure-tolerant `-` prefix.
- **Integration role**: Core shipped defaults in `sysctl.d`; intended to be overridden by higher-priority files under `/etc/sysctl.d`.
- **Risks**:
  - Network defaults may conflict with specialized routing/tunnel/container setups.
  - Optional keys silently failing can hide expected hardening/perf behavior on older kernels.
  - SysRq restriction may surprise operators expecting full emergency key set.
- **Study notes**: Validate actual runtime values with `systemd-analyze cat-config sysctl.d` and `/proc/sys/*`; check environment-specific need to override `rp_filter`/qdisc/ping range.

## `sources/base-system/systemd/sysctl.d/50-pid-max.conf`

- **Purpose**: Raises `kernel.pid_max` to reduce PID reuse/collision probability on large/long-lived systems.
- **Important symbols/config**:
  - `kernel.pid_max = 4194304` (`2^22`), matching 64-bit kernel upper practical limit noted in comments.
- **Dependencies**:
  - Kernel architecture/limit behavior; only meaningful where large PID space is supported.
- **Integration role**: Separate default fragment installed conditionally (see `meson.build`) so 64-bit systems get larger PID range automatically.
- **Risks**:
  - Very high PID range can affect assumptions in legacy tooling/scripts expecting smaller PID values.
- **Study notes**: Confirm effective value on target kernel; inspect process-management tooling compatibility when porting older environments.

## `sources/base-system/systemd/sysctl.d/README`

- **Purpose**: Directory-level usage note for sysctl configuration managed by `systemd-sysctl.service`.
- **Important symbols/config**:
  - References `sysctl.d(5)`, `sysctl(8)`, and `systemd-sysctl.service(8)`.
  - Recommends `systemd-analyze cat-config sysctl.d` to inspect merged effective config.
- **Dependencies**:
  - systemd tooling availability (`systemd-analyze`, `systemd-sysctl`).
- **Integration role**: Developer/operator orientation file; explains format authority and inspection workflow.
- **Risks**:
  - Minimal; primary risk is operators skipping effective-config inspection and misreading precedence.
- **Study notes**: Use this as entry point before tracing specific key origins across `/usr/lib/sysctl.d`, `/etc/sysctl.d`, and runtime state.

## `sources/base-system/systemd/sysctl.d/meson.build`

- **Purpose**: Build/install logic for sysctl default fragments.
- **Important symbols/config**:
  - `install_data('README', '50-default.conf', install_dir : sysctldir)`.
  - Conditional install of `50-pid-max.conf` when `cc.sizeof('long') > 4` (64-bit).
  - `custom_target(...)` renders `50-coredump.conf.in` to `50-coredump.conf` via `jinja2_cmdline`.
  - Coredump config install gated by `conf.get('ENABLE_COREDUMP') == 1`.
  - Optional creation of empty `/etc/sysctl.d` via `install_emptydir` when `install_sysconfdir`.
- **Dependencies**:
  - Meson build system, compiler introspection (`cc.sizeof`), Jinja2 command-line templater.
  - Build-time config variables: `sysctldir`, `sysconfdir`, `ENABLE_COREDUMP`, `install_sysconfdir`.
- **Integration role**: Central dispatcher deciding which sysctl fragments ship on a given build/architecture/feature set.
- **Risks**:
  - Wrong build flags can omit coredump or pid-max defaults unexpectedly.
  - Template rendering dependency (`jinja2_cmdline`) is a build-time failure point.
- **Study notes**: For packaging/debugging, verify generated artifact presence and install paths in build logs; correlate with runtime `cat-config` output.

