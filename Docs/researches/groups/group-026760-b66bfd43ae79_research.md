### [sources/security/libcap/doc/values/0.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/0.txt) (`CAP_CHOWN`)
- Purpose: Defines privilege to change file UID/GID ownership arbitrarily.
- Important symbols/configuration: Capability value `0`; canonical symbol `CAP_CHOWN`.
- Dependencies: Kernel ownership checks (`chown*` paths), capability sets (effective/permitted).
- Integration role: Baseline ownership-escalation capability documentation for libcap value mapping.
- Risks: Directly weakens file ownership trust boundaries.
- Study notes: Compare with `CAP_FOWNER` and `CAP_FSETID` for file-metadata privilege split.

### [sources/security/libcap/doc/values/1.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/1.txt) (`CAP_DAC_OVERRIDE`)
- Purpose: Bypasses DAC read/write/execute checks (except immutable-related constraints).
- Important symbols/configuration: Value `1`; `CAP_DAC_OVERRIDE`; explicit exclusion of `CAP_LINUX_IMMUTABLE` scope.
- Dependencies: VFS DAC + ACL enforcement points.
- Integration role: Documents full DAC bypass capability semantics.
- Risks: Near-root-level file access expansion across filesystem.
- Study notes: Distinguish from `CAP_DAC_READ_SEARCH` (read/search-only bypass).

### [sources/security/libcap/doc/values/10.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/10.txt) (`CAP_NET_BIND_SERVICE`)
- Purpose: Allows binding privileged ports (<1024; ATM VCIs <32).
- Important symbols/configuration: Value `10`; `CAP_NET_BIND_SERVICE`.
- Dependencies: Socket bind permission checks.
- Integration role: Common least-privilege capability for network daemons.
- Risks: Enables impersonation of privileged network services.
- Study notes: Often preferable to full `CAP_NET_ADMIN` for service binding only.

### [sources/security/libcap/doc/values/11.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/11.txt) (`CAP_NET_BROADCAST`)
- Purpose: Allows broadcast send + multicast listen.
- Important symbols/configuration: Value `11`; `CAP_NET_BROADCAST`.
- Dependencies: Network stack socket option/path checks.
- Integration role: Narrow network capability for broadcast/multicast behavior.
- Risks: Can increase network visibility and traffic influence.
- Study notes: Less commonly granted than `CAP_NET_ADMIN`/`CAP_NET_RAW`.

### [sources/security/libcap/doc/values/12.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/12.txt) (`CAP_NET_ADMIN`)
- Purpose: Grants broad network administration operations.
- Important symbols/configuration: Value `12`; `CAP_NET_ADMIN`; includes routing/firewall/promiscuous/TOS and more.
- Dependencies: Netdevice, routing, socket options, firewall subsystems.
- Integration role: Central capability for host/container network control paths.
- Risks: High-impact; can reroute traffic, sniff data, or alter host networking.
- Study notes: Transparent proxy bind overlaps with `CAP_NET_RAW` per doc.

### [sources/security/libcap/doc/values/13.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/13.txt) (`CAP_NET_RAW`)
- Purpose: Enables raw and packet sockets; transparent proxy bind overlap.
- Important symbols/configuration: Value `13`; `CAP_NET_RAW`.
- Dependencies: Raw socket creation checks, packet socket paths.
- Integration role: Needed for ping-like tools, low-level packet tooling.
- Risks: Packet forgery/sniffing potential.
- Study notes: Least-privilege review needed versus `CAP_NET_ADMIN`.

### [sources/security/libcap/doc/values/14.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/14.txt) (`CAP_IPC_LOCK`)
- Purpose: Allows locking shared memory and using `mlock/mlockall`.
- Important symbols/configuration: Value `14`; `CAP_IPC_LOCK`.
- Dependencies: IPC + memory locking syscall checks.
- Integration role: Supports latency-sensitive or secret-holding workloads.
- Risks: Memory pinning abuse can pressure system memory.
- Study notes: Pair with RLIMIT and cgroup memory controls.

### [sources/security/libcap/doc/values/15.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/15.txt) (`CAP_IPC_OWNER`)
- Purpose: Overrides IPC ownership checks.
- Important symbols/configuration: Value `15`; `CAP_IPC_OWNER`.
- Dependencies: SysV IPC permission enforcement.
- Integration role: Enables administrative access to IPC objects.
- Risks: Cross-process data/control boundary erosion.
- Study notes: Distinct from memory-locking privilege in `CAP_IPC_LOCK`.

### [sources/security/libcap/doc/values/16.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/16.txt) (`CAP_SYS_MODULE`)
- Purpose: Permits kernel module load/unload.
- Important symbols/configuration: Value `16`; `CAP_SYS_MODULE`.
- Dependencies: Module loader and kernel module policy.
- Integration role: Kernel extensibility control point.
- Risks: Extremely high; effectively arbitrary kernel modification.
- Study notes: Usually forbidden in containers and hardened hosts.

### [sources/security/libcap/doc/values/17.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/17.txt) (`CAP_SYS_RAWIO`)
- Purpose: Allows raw I/O privileges (`iopl/ioperm`, USB raw messages).
- Important symbols/configuration: Value `17`; `CAP_SYS_RAWIO`.
- Dependencies: Architecture I/O privilege checks, device node access.
- Integration role: Needed for specialized hardware/control utilities.
- Risks: Direct hardware/kernel interaction risk, strong escape potential.
- Study notes: Treat similarly sensitive to module loading in practice.

### [sources/security/libcap/doc/values/18.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/18.txt) (`CAP_SYS_CHROOT`)
- Purpose: Allows `chroot()` root-directory change.
- Important symbols/configuration: Value `18`; `CAP_SYS_CHROOT`.
- Dependencies: Filesystem namespace/chroot syscall checks.
- Integration role: Filesystem isolation setup capability.
- Risks: Misconfigured chroot can create false isolation assumptions.
- Study notes: Stronger isolation generally needs namespaces + mounts, not chroot alone.

### [sources/security/libcap/doc/values/19.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/19.txt) (`CAP_SYS_PTRACE`)
- Purpose: Allows `ptrace()` against arbitrary processes.
- Important symbols/configuration: Value `19`; `CAP_SYS_PTRACE`.
- Dependencies: ptrace attach/read/write permission checks.
- Integration role: Debugging/forensics capability.
- Risks: Full process memory/register inspection and tampering.
- Study notes: Often blocked by default in production/container profiles.

### [sources/security/libcap/doc/values/2.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/2.txt) (`CAP_DAC_READ_SEARCH`)
- Purpose: Bypasses DAC limits for file read and directory search.
- Important symbols/configuration: Value `2`; `CAP_DAC_READ_SEARCH`; immutable-related exclusion noted.
- Dependencies: VFS read/search DAC checks.
- Integration role: Read-only-style privilege escalation doc entry.
- Risks: Sensitive data disclosure without write ability.
- Study notes: Narrower than `CAP_DAC_OVERRIDE`.

### [sources/security/libcap/doc/values/20.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/20.txt) (`CAP_SYS_PACCT`)
- Purpose: Allows configuring process accounting.
- Important symbols/configuration: Value `20`; `CAP_SYS_PACCT`.
- Dependencies: Kernel process accounting subsystem.
- Integration role: Auditing/accounting administration capability.
- Risks: Can alter accounting behavior and observability integrity.
- Study notes: Rarely needed outside host administration tooling.

### [sources/security/libcap/doc/values/21.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/21.txt) (`CAP_SYS_ADMIN`)
- Purpose: Catch-all privileged operations bucket across many subsystems.
- Important symbols/configuration: Value `21`; `CAP_SYS_ADMIN`; very broad and evolving scope.
- Dependencies: Numerous kernel call sites use this as fallback privilege gate.
- Integration role: Historical “super-capability”; often indicates missing fine-grained capability split.
- Risks: One of the highest-risk capabilities; grants wide host control.
- Study notes: Treat as “almost root”; avoid granting unless no narrower capability exists.

### [sources/security/libcap/doc/values/22.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/22.txt) (`CAP_SYS_BOOT`)
- Purpose: Allows initiating system reboot.
- Important symbols/configuration: Value `22`; `CAP_SYS_BOOT`.
- Dependencies: Reboot syscall and kernel power-control checks.
- Integration role: Shutdown/restart control in admin paths.
- Risks: Availability impact (forced reboot).
- Study notes: Operationally sensitive; restrict tightly.

### [sources/security/libcap/doc/values/23.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/23.txt) (`CAP_SYS_NICE`)
- Purpose: Allows manipulating priorities/affinity/scheduler class across processes.
- Important symbols/configuration: Value `23`; `CAP_SYS_NICE`.
- Dependencies: Scheduler policy, priority, and affinity checks.
- Integration role: Performance tuning and realtime control capability.
- Risks: Starvation/DoS potential via scheduling abuse.
- Study notes: Needed by some low-latency apps; isolate carefully.

### [sources/security/libcap/doc/values/24.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/24.txt) (`CAP_SYS_RESOURCE`)
- Purpose: Allows overriding resource limits and related system quotas/limits.
- Important symbols/configuration: Value `24`; `CAP_SYS_RESOURCE`.
- Dependencies: RLIMIT, quota, IPC queue sizing, filesystem-reserve checks.
- Integration role: Resource-governance override capability.
- Risks: Can bypass safeguards and destabilize host resources.
- Study notes: Review with cgroup and quota strategy.

### [sources/security/libcap/doc/values/25.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/25.txt) (`CAP_SYS_TIME`)
- Purpose: Allows system and RTC clock manipulation.
- Important symbols/configuration: Value `25`; `CAP_SYS_TIME`.
- Dependencies: Timekeeping and RTC subsystems.
- Integration role: Time synchronization/admin privilege.
- Risks: Breaks auditing, TLS validity windows, distributed coordination.
- Study notes: Prefer dedicated time-sync daemons with tightly scoped privilege.

### [sources/security/libcap/doc/values/26.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/26.txt) (`CAP_SYS_TTY_CONFIG`)
- Purpose: Allows privileged TTY configuration and `vhangup()`.
- Important symbols/configuration: Value `26`; `CAP_SYS_TTY_CONFIG`.
- Dependencies: TTY driver ioctl/vhangup checks.
- Integration role: Console/session management administration.
- Risks: User session disruption/interception avenues.
- Study notes: Mostly host-level admin tooling use.

### [sources/security/libcap/doc/values/27.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/27.txt) (`CAP_MKNOD`)
- Purpose: Allows privileged `mknod()` operations.
- Important symbols/configuration: Value `27`; `CAP_MKNOD`.
- Dependencies: VFS node-creation and device-node policy checks.
- Integration role: Device node provisioning capability.
- Risks: Creation of sensitive device nodes can bypass isolation.
- Study notes: Frequently removed in container defaults.

### [sources/security/libcap/doc/values/28.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/28.txt) (`CAP_LEASE`)
- Purpose: Allows taking file leases.
- Important symbols/configuration: Value `28`; `CAP_LEASE`.
- Dependencies: File lease (`fcntl`) enforcement.
- Integration role: Advanced file-coordination semantics.
- Risks: Can interfere with file access patterns/availability.
- Study notes: Niche capability, usually unnecessary for general apps.

### [sources/security/libcap/doc/values/29.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/29.txt) (`CAP_AUDIT_WRITE`)
- Purpose: Allows writing to audit log via unicast netlink.
- Important symbols/configuration: Value `29`; `CAP_AUDIT_WRITE`.
- Dependencies: Linux audit netlink interface.
- Integration role: Audit event emission path.
- Risks: Potential audit stream noise/spoof-like signal injection.
- Study notes: Keep separate from audit configuration capability.

### [sources/security/libcap/doc/values/3.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/3.txt) (`CAP_FOWNER`)
- Purpose: Allows owner-like file operations without matching UID, plus sticky-dir delete bypass.
- Important symbols/configuration: Value `3`; `CAP_FOWNER`; does not override MAC/DAC broadly.
- Dependencies: File owner checks, sticky-bit directory semantics.
- Integration role: Fine-grained file metadata/operation privilege.
- Risks: Cross-user file manipulation in shared directories.
- Study notes: Complementary to, not replacement for, DAC override capabilities.

### [sources/security/libcap/doc/values/30.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/30.txt) (`CAP_AUDIT_CONTROL`)
- Purpose: Allows configuring audit logging via unicast netlink.
- Important symbols/configuration: Value `30`; `CAP_AUDIT_CONTROL`.
- Dependencies: Audit subsystem control interface.
- Integration role: Audit policy/rule management.
- Risks: Can disable or weaken audit coverage.
- Study notes: High-integrity admin capability; tightly gate.

### [sources/security/libcap/doc/values/31.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/31.txt) (`CAP_SETFCAP`)
- Purpose: Allows setting file capabilities; also privileged `uid_map`/securebits behavior in user-ns creation.
- Important symbols/configuration: Value `31`; `CAP_SETFCAP`; file capability xattr context.
- Dependencies: Extended attributes, user namespace mapping, securebits logic.
- Integration role: Central for capability-based privilege delegation on executables.
- Risks: Mis-set file caps can create stealth privilege escalation paths.
- Study notes: Review with namespace boundaries and executable trust chain.

### [sources/security/libcap/doc/values/32.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/32.txt) (`CAP_MAC_OVERRIDE`)
- Purpose: Overrides mandatory access control decisions.
- Important symbols/configuration: Value `32`; `CAP_MAC_OVERRIDE`; kernel may not have MAC enabled.
- Dependencies: Active LSM/MAC framework.
- Integration role: Emergency/administrative MAC bypass.
- Risks: Defeats policy isolation guarantees.
- Study notes: Semantics are MAC-stack dependent.

### [sources/security/libcap/doc/values/33.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/33.txt) (`CAP_MAC_ADMIN`)
- Purpose: Allows MAC policy administration.
- Important symbols/configuration: Value `33`; `CAP_MAC_ADMIN`; contingent on MAC-enabled kernel.
- Dependencies: LSM policy management interfaces.
- Integration role: Policy authoring/loading/admin capability.
- Risks: Incorrect policy changes can lock out services or weaken security.
- Study notes: Operationally critical in SELinux/Smack-like deployments.

### [sources/security/libcap/doc/values/34.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/34.txt) (`CAP_SYSLOG`)
- Purpose: Allows configuring kernel `syslog`/`printk` behavior.
- Important symbols/configuration: Value `34`; `CAP_SYSLOG`.
- Dependencies: Kernel logging control interfaces.
- Integration role: Controls low-level kernel log pipeline behavior.
- Risks: Can suppress or distort diagnostic/audit visibility.
- Study notes: Separate from userspace logger permissions.

### [sources/security/libcap/doc/values/35.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/35.txt) (`CAP_WAKE_ALARM`)
- Purpose: Allows triggering wakeup-capable events.
- Important symbols/configuration: Value `35`; `CAP_WAKE_ALARM`.
- Dependencies: Power management alarm/timer paths.
- Integration role: Scheduled wake operations.
- Risks: Power-policy bypass and unexpected wakeups.
- Study notes: Relevant for RTC/timer-based schedulers.

### [sources/security/libcap/doc/values/36.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/36.txt) (`CAP_BLOCK_SUSPEND`)
- Purpose: Allows blocking system suspend.
- Important symbols/configuration: Value `36`; `CAP_BLOCK_SUSPEND`.
- Dependencies: Power-management suspend blockers/wakelocks.
- Integration role: Keep-awake control for critical workloads.
- Risks: Battery drain / power-governance disruption.
- Study notes: Constrain to services with explicit uptime needs.

### [sources/security/libcap/doc/values/37.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/37.txt) (`CAP_AUDIT_READ`)
- Purpose: Allows reading audit log via multicast netlink.
- Important symbols/configuration: Value `37`; `CAP_AUDIT_READ`.
- Dependencies: Audit subsystem multicast log channel.
- Integration role: Non-root audit consumers/collectors.
- Risks: Sensitive security telemetry exposure.
- Study notes: Pair with strict log transport/storage controls.

### [sources/security/libcap/doc/values/38.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/38.txt) (`CAP_PERFMON`)
- Purpose: Enables privileged performance observability operations.
- Important symbols/configuration: Value `38`; `CAP_PERFMON`; references `perf_events`, `i915_perf`.
- Dependencies: Kernel perf and hardware-observability subsystems.
- Integration role: Fine-grained replacement for some historical `CAP_SYS_ADMIN` perf use.
- Risks: Side-channel/telemetry exposure and kernel data leakage risk.
- Study notes: Cross-check with `CAP_BPF` interactions for tracing programs.

### [sources/security/libcap/doc/values/39.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/39.txt) (`CAP_BPF`)
- Purpose: Grants advanced BPF system manipulation and verifier-feature access.
- Important symbols/configuration: Value `39`; `CAP_BPF`; doc also describes required companion caps (`CAP_PERFMON`, `CAP_NET_ADMIN`, `CAP_SYS_ADMIN`) for specific actions.
- Dependencies: eBPF verifier, map/program loader, tracing/networking hooks.
- Integration role: Core capability for modern observability/network policy runtimes.
- Risks: Kernel attack surface expansion; verifier relaxations can be dangerous.
- Study notes: Document contains typo `CAP_BFP`; treat as `CAP_BPF`.

### [sources/security/libcap/doc/values/4.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/4.txt) (`CAP_FSETID`)
- Purpose: Allows setting `setuid/setgid` mode bits despite UID/GID mismatch.
- Important symbols/configuration: Value `4`; `CAP_FSETID`.
- Dependencies: File mode-change permission checks.
- Integration role: Privileged file mode management capability.
- Risks: Can create privileged executables if mishandled.
- Study notes: File text likely has `S_ISUID` typo repeated where `S_ISGID` is expected.

### [sources/security/libcap/doc/values/40.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/40.txt) (`CAP_CHECKPOINT_RESTORE`)
- Purpose: Allows checkpoint/restore-related privileged operations, explicit PID control via `clone3`, and `ns_last_pid` writes.
- Important symbols/configuration: Value `40`; `CAP_CHECKPOINT_RESTORE`.
- Dependencies: PID namespace/process creation controls, CRIU-style kernel hooks.
- Integration role: Enables modern container migration/restore workflows with reduced `CAP_SYS_ADMIN` reliance.
- Risks: PID manipulation can impact process-isolation assumptions.
- Study notes: Important for least-privilege container orchestration.

### [sources/security/libcap/doc/values/5.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/5.txt) (`CAP_KILL`)
- Purpose: Allows signaling arbitrary processes regardless of UID match.
- Important symbols/configuration: Value `5`; `CAP_KILL`.
- Dependencies: Signal permission checks in kernel.
- Integration role: Process-control admin capability.
- Risks: Easy denial-of-service or process tampering.
- Study notes: Distinct from ptrace-level introspection privileges.

### [sources/security/libcap/doc/values/6.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/6.txt) (`CAP_SETGID`)
- Purpose: Allows arbitrary GID/supplementary GID manipulation and GID credential forging over sockets.
- Important symbols/configuration: Value `6`; `CAP_SETGID`.
- Dependencies: Credential-change syscalls and socket credential passing.
- Integration role: Identity transition capability for daemons/login stacks.
- Risks: Group-based authorization bypass.
- Study notes: Audit together with `CAP_SETUID`.

### [sources/security/libcap/doc/values/7.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/7.txt) (`CAP_SETUID`)
- Purpose: Allows arbitrary UID family changes and socket UID credential forging.
- Important symbols/configuration: Value `7`; `CAP_SETUID`.
- Dependencies: UID transition syscalls and credential passing.
- Integration role: Principal identity-switch capability.
- Risks: Direct impersonation and privilege-crossing risk.
- Study notes: Critical in setuid-like service architecture reviews.

### [sources/security/libcap/doc/values/8.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/8.txt) (`CAP_SETPCAP`)
- Purpose: Allows controlled capability-set manipulation, especially bounding/ambient behavior.
- Important symbols/configuration: Value `8`; `CAP_SETPCAP`; references permitted/effective/inheritable/bounding/ambient and libcap IAB model.
- Dependencies: Execve capability transition logic and per-process cap vectors.
- Integration role: Capability delegation/governance primitive.
- Risks: Complex semantics; misconfiguration leads to unexpected privilege retention.
- Study notes: Text includes historical behavior notes pre-file-capability era.

### [sources/security/libcap/doc/values/9.txt](/home/sansha/Github/learn_archlinux/sources/security/libcap/doc/values/9.txt) (`CAP_LINUX_IMMUTABLE`)
- Purpose: Allows changing immutable/append-only inode attributes.
- Important symbols/configuration: Value `9`; `CAP_LINUX_IMMUTABLE`; attributes `S_IMMUTABLE`, `S_APPEND`.
- Dependencies: Filesystem attribute-change checks.
- Integration role: Controls high-integrity file mutability flags.
- Risks: Can defeat immutability protections or lock files maliciously.
- Study notes: Explicitly referenced as exclusion in DAC override/read-search docs.
