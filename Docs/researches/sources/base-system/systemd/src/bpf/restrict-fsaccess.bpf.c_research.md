# Research: sources/base-system/systemd/src/bpf/restrict-fsaccess.bpf.c

Source group: `group-008600-856e312cfacb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/bpf/.clang-tidy`
- **Purpose:** Local clang-tidy override for `src/bpf` sources.
- **Important config:** Inherits parent config; disables `misc-use-internal-linkage`; sets `misc-include-cleaner.IgnoreHeaders: 'errno\.h'`.
- **Dependencies:** Relies on parent `.clang-tidy` plus clang-tidy tooling.
- **Integration role:** Prevents noisy/static-analysis churn in BPF code where header usage and linkage patterns differ from regular C units.
- **Risks / study notes:** Relaxing checks can hide real cleanup opportunities; verify intentionality if rule set changes upstream.

### `sources/base-system/systemd/src/bpf/.clangd`
- **Purpose:** clangd diagnostics tuning for this directory.
- **Important config:** Ignore include diagnostics for `errno.h`.
- **Dependencies:** clangd language server.
- **Integration role:** Keeps editor diagnostics aligned with BPF build quirks and IWYU exceptions.
- **Risks / study notes:** Can mask accidental/unused include drift involving `errno.h`.

### `sources/base-system/systemd/src/bpf/bind-iface.bpf.c`
- **Purpose:** cgroup socket-create hook to bind new sockets to a specific interface (VRF use case).
- **Important symbols/config:** `const volatile __u32 ifindex`; `SEC("cgroup/sock_create") int sd_bind_interface(...)`; writes `ctx->bound_dev_if`.
- **Dependencies:** Kernel BPF cgroup sock_create program type; userspace must set `ifindex` via skeleton/global data.
- **Integration role:** Enforces per-cgroup socket device binding policy.
- **Risks / study notes:** `ifindex=0` behavior must be understood by caller; wrong index can break connectivity.

### `sources/base-system/systemd/src/bpf/bpf-skel-wrapper.h.in`
- **Purpose:** Generated wrapper header around libbpf skeleton header.
- **Important symbols/config:** Macro renames (`bpf_object__*` -> `sym_bpf_object__*`) to support dlopen()-resolved libbpf symbols; includes `@NAME@.bpf.skel.h`.
- **Dependencies:** `bpf-util.h`, generated skeleton headers, Meson `configure_file`.
- **Integration role:** Decouples systemd from direct link-time libbpf symbol binding.
- **Risks / study notes:** Macro namespace collisions are possible; wrapper/skeleton naming must stay consistent with Meson generation.

### `sources/base-system/systemd/src/bpf/merge-bpf-compdb.py`
- **Purpose:** Post-config script to merge BPF compile entries into `compile_commands.json`.
- **Important symbols/config:** Reads `MESON_BUILD_ROOT`; parses `sources -- command`; replaces existing entries for same `file`; substitutes `@INPUT@`.
- **Dependencies:** Meson postconf hook, Python 3, JSON compile DB format.
- **Integration role:** Ensures clang tooling sees correct per-BPF compile arguments.
- **Risks / study notes:** Assumes `--` delimiter exists; rewrites entire DB file (potential races if other generators run concurrently).

### `sources/base-system/systemd/src/bpf/meson.build`
- **Purpose:** Full BPF build orchestration: tool detection, flags, vmlinux.h handling, object/skeleton generation, config toggles.
- **Important symbols/config:** `BPF_FRAMEWORK`, `HAVE_VMLINUX_H`, `HAVE_LSM_INTEGRITY_TYPE`, `ENABLE_SYSCTL_BPF`; compiler paths (`clang`/`bpf-gcc`), strip strategy (`bpftool gen object` or `llvm-strip`), `bpf_programs` table with per-program conditions/dependencies.
- **Dependencies:** libbpf, clang or bpf-gcc, bpftool, optionally llvm-strip, host kernel BTF (`/sys/kernel/btf/vmlinux`), Meson custom targets.
- **Integration role:** Central gate deciding which BPF features/programs are built and exposed to systemd.
- **Risks / study notes:** Complex environment-dependent branching (cross builds, multiarch include discovery, vmlinux provenance) can produce non-obvious feature matrices; test across distro/toolchain variants.

### `sources/base-system/systemd/src/bpf/restrict-fs.bpf.c`
- **Purpose:** LSM `file_open` restriction by filesystem magic per cgroup.
- **Important symbols/config:** `cgroup_hash` (`BPF_MAP_TYPE_HASH_OF_MAPS`); allow/deny mode encoded at inner-map key `0`; `restrict_filesystems` hook returns `-EPERM` on policy violation.
- **Dependencies:** BPF LSM, CO-RE reads (`BPF_CORE_READ_INTO`), userspace-managed outer/inner maps.
- **Integration role:** Per-cgroup filesystem access policy enforcement.
- **Risks / study notes:** Policy correctness depends on userspace map shape and sentinel key semantics; malformed maps default-allow.

### `sources/base-system/systemd/src/bpf/restrict-fsaccess.bpf.c`
- **Purpose:** Trusted-exec enforcement BPF LSM (dm-verity + initramfs trust window) plus hardening guards.
- **Important symbols/config:** `verity_devices` map; `initramfs_s_dev`; protected IDs (`protected_map_id_*`, `protected_prog_ids`, `protected_link_ids`); hooks for `bdev_setintegrity` (normal + compat), `bprm_check_security`, `mmap_file`, `file_mprotect`, `ptrace_access_check`, and BPF object access guards.
- **Dependencies:** `vmlinux.h`, LSM BPF hooks, kernel support for integrity hook/type, userspace PID1 setup of globals/IDs.
- **Integration role:** Enforces executable provenance and protects enforcement objects from tampering by non-PID1 processes.
- **Risks / study notes:** Security depends on correct PID1 initialization timing; compat path behavior differs across kernels; object-ID guard lists must stay synchronized with linked program count.

### `sources/base-system/systemd/src/bpf/restrict-ifaces.bpf.c`
- **Purpose:** cgroup ingress/egress packet filtering by interface index with allow/deny mode.
- **Important symbols/config:** `is_allow_list` global; `sd_restrictif` hash map of ifindex entries; hooks `sd_restrictif_e` and `sd_restrictif_i`.
- **Dependencies:** cgroup_skb program type; userspace map population.
- **Integration role:** Network egress/ingress confinement per cgroup.
- **Risks / study notes:** Default mode is deny-list (`is_allow_list=0`); empty map semantics differ by mode (effectively allow-all in deny-list mode).

### `sources/base-system/systemd/src/bpf/socket-bind-api.bpf.h`
- **Purpose:** Shared ABI definition for socket bind rules used by BPF program and userspace.
- **Important symbols/config:** `struct socket_bind_rule`; `SOCKET_BIND_MAX_RULES=128`; `SOCKET_BIND_RULE_AF_MATCH_NOTHING=UINT32_MAX`; semantics for AF/protocol/port-range matching.
- **Dependencies:** Linux integer types, AF/IPPROTO constants from consumer side.
- **Integration role:** Contract boundary for policy serialization into BPF maps.
- **Risks / study notes:** ABI changes require coordinated userspace+BPF updates; port range is half-open (`[port_min, port_min+nr_ports)`).

### `sources/base-system/systemd/src/bpf/socket-bind.bpf.c`
- **Purpose:** cgroup bind4/bind6 policy engine using ordered allow/deny rule arrays.
- **Important symbols/config:** Maps `sd_bind_allow` and `sd_bind_deny` (`BPF_MAP_TYPE_ARRAY`); match helpers (`match_af`, `match_protocol`, `match_user_port`); first-match scan up to `SOCKET_BIND_MAX_RULES`.
- **Dependencies:** `socket-bind-api.bpf.h`, cgroup `bind4`/`bind6` hooks, bpf endian helpers.
- **Integration role:** Enforces fine-grained local bind permissions by family/protocol/port.
- **Risks / study notes:** Rule ordering and map truncation semantics matter; allow rules take precedence over deny rules in current flow.

### `sources/base-system/systemd/src/bpf/sysctl-monitor.bpf.c`
- **Purpose:** Observe writes to `/proc/sys/net/*` and emit change/error events via ring buffer.
- **Important symbols/config:** `cgroup_map` (self-event suppression), `written_sysctls` ringbuf, `sysctl_monitor` hook, trimming helpers (`chop`, `cut_last`), event emission only on changed value or error.
- **Dependencies:** `vmlinux.h`, `sysctl-write-event.h`, cgroup/sysctl BPF program type, ringbuf consumer in userspace.
- **Integration role:** Runtime auditing/telemetry for network sysctl writes.
- **Risks / study notes:** Fixed-size buffers may truncate long values; failure paths still emit events, so consumers must interpret `errorcode`.

### `sources/base-system/systemd/src/bpf/sysctl-write-event.h`
- **Purpose:** Shared event struct ABI for sysctl write monitoring.
- **Important symbols/config:** `struct sysctl_write_event` with `version`, `errorcode`, `pid`, `cgroup_id`, `comm`, `path`, `current`, `newvalue`; dual include path for BPF vs userspace.
- **Dependencies:** `vmlinux.h` under `__bpf__`, otherwise libc types.
- **Integration role:** Stable schema between kernel-side producer and userspace reader.
- **Risks / study notes:** BPF stack-size constraint drives field sizing; schema changes require `version` handling in consumers.

### `sources/base-system/systemd/src/bpf/userns-restrict.bpf.c`
- **Purpose:** Restrict inode creation/chown/setgroups behavior for user namespaces, with mount allowlists and lifecycle notifications.
- **Important symbols/config:** Maps `userns_mnt_id_hash` (hash-of-maps), `userns_setgroups_deny`, `userns_ringbuf`; hooks for path operations, `task_fix_setgroups`, and `kprobe/retire_userns_sysctls`; namespace ancestry walk bounded by `USER_NAMESPACE_DEPTH_MAX`.
- **Dependencies:** `vmlinux.h`, BPF LSM hooks, CO-RE, `bpf_rdonly_cast` availability, userspace `nsresourced` map management.
- **Integration role:** Enforces transient UID/GID safety across foreign mounts and prevents setgroups bypass through nested user namespaces.
- **Risks / study notes:** Security model relies on accurate userspace provisioning of maps; some ACL/xattr paths are intentionally uncovered due to hook gaps; kprobe hook choice is brittle versus dedicated tracepoints/hooks.

