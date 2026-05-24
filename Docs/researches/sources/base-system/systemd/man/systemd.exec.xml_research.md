# Research: sources/base-system/systemd/man/systemd.exec.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/man/systemd.exec.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/man/systemd.exec.xml/chunk-a8313591a044-00001-of-00002_research.md` |
| 2 | 262144-340868 | `Docs/researches/chunks/sources/base-system/systemd/man/systemd.exec.xml/chunk-a8313591a044-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a8313591a044-00001-of-00002`

## Chunk Notes — `sources/base-system/systemd/man/systemd.exec.xml` (bytes 0–262144)

### Purpose
This DocBook manpage source defines `systemd.exec(5)`: execution-environment directives shared by `.service`, `.socket`, `.mount`, and `.swap` units.  
The chunk covers core semantics for process environment, identity, capabilities, sandboxing, syscall filtering, logging/stdin/stdout, and begins credentials.

### Important symbols/configuration
- **Structural symbols**
  - `<refsect1>` sections organize directive families (`Paths`, `User/Group Identity`, `Sandboxing`, `System Call Filtering`, etc.).
  - `<variablelist class='unit-directives'>` contains directive definitions (`<varname>...=`).
  - Frequent `<xi:include ...>` inserts reusable policy/version snippets (`version-info.xml`, namespace applicability, system-only/user-only guards).
- **High-impact directives in this chunk**
  - Filesystem/root context: `RootDirectory=`, `RootImage=`, `RootEphemeral=`, `MountAPIVFS=`, `BindPaths=`, `MountImages=`, `ExtensionImages=`.
  - Identity/lifecycle: `User=`, `Group=`, `DynamicUser=`, `SupplementaryGroups=`, `PAMName=`.
  - Resource/process controls: `Limit*=`, `OOMScoreAdjust=`, `CPUAffinity=`, `NUMAPolicy=`, `IOScheduling*`.
  - Sandboxing: `ProtectSystem=`, `ProtectHome=`, `PrivateTmp=`, `PrivateDevices=`, `PrivateNetwork=`, `PrivateUsers=`, `ProtectKernel*`, `Restrict*`.
  - Syscall sandboxing: `SystemCallFilter=`, `SystemCallArchitectures=`, `SystemCallErrorNumber=`, `SystemCallLog=`.
  - Environment/logging I/O: `Environment=`, `EnvironmentFile=`, `PassEnvironment=`, `UnsetEnvironment=`, `StandardInput/Output/Error=`, `LogNamespace=`, `LogFilterPatterns=`.
- **Behavioral patterns**
  - Many directives are **appendable/resettable** (empty assignment resets prior values).
  - Prefix semantics matter (`-` ignore missing path/errors, `~` invert allow/deny set, `+` path relative to unit root).
  - Numerous directives imply others (e.g., `DynamicUser=` implies hardening; namespacing options imply `MountAPIVFS=` or private mount behavior).

### Dependencies and cross-links
- Strong cross-reference network to other manpages: `systemd.unit(5)`, `systemd.service(5)`, `systemd.resource-control(5)`, `systemd.image-policy(7)`, etc.
- Kernel/user-space dependencies are explicit:
  - Namespaces, seccomp, cgroup namespaces, id-mapped mounts, overlayfs support, LSM/eBPF hooks, ABI-specific syscall filter coverage.
- Implicit unit dependencies are documented:
  - e.g., journald socket ordering, mounts for `PrivateTmp=`, udev dependency for `RootImage=`.

### Integration role
This file is a central contract between systemd implementation and administrators/packagers.  
It standardizes how unit directives compose, what defaults apply, and where kernel/runtime constraints downgrade behavior. It is also a key source for security hardening guidance in service design.

### Risks / gotchas highlighted by the text
- **Security footguns**
  - Deny-lists are weaker than allow-lists (`SystemCallFilter=`, `Restrict*`) due to new kernel interfaces and redundant syscalls.
  - File namespace protections can be bypassed by privileged capabilities unless combined with capability/syscall restrictions.
  - `Environment=` is explicitly unsafe for secrets.
- **Operational regressions**
  - Aggressive sandboxing can break logging, mount propagation, dynamic linker behavior, PAM/session interactions, or app runtime assumptions (JIT vs `MemoryDenyWriteExecute=`).
  - ABI/arch limitations mean some restrictions silently have no effect.
- **State/ownership complexity**
  - `DynamicUser=` + UID/GID recycling + writable host paths can create data exposure if directories are not managed via `Runtime/State/Cache/LogsDirectory=` patterns.

### Study notes
- Treat this manpage as a **directive interaction map**, not isolated options.
- Focus first on implication chains:
  1. `DynamicUser=` bundle
  2. mount namespace family (`Protect*`, `ReadOnlyPaths=`, `PrivateTmp=`, `Bind*`)
  3. seccomp family (`SystemCallFilter=` + `SystemCallArchitectures=`)
- Validate assumptions with runtime tooling:
  - `systemd-analyze syscall-filter`, `systemd-analyze capability`, `systemd-analyze filesystems`.
- Chunk ends mid-`Credentials` section (`LoadCredential=*`), so credential semantics are incomplete in this partial view.

### Chunk 2: `chunk-a8313591a044-00002-of-00002`

## `sources/base-system/systemd/man/systemd.exec.xml` (chunk `a8313591a044-00002-of-00002`)

### Purpose (from this chunk)
This chunk documents late sections of `systemd.exec(5)` focused on:
- Unit credential injection and credential search/decryption behavior.
- SysV compatibility knobs (`UtmpIdentifier=`, `UtmpMode=`).
- How systemd composes environment variables for spawned processes.
- Service result/exit-status environment contract for lifecycle hooks and handlers.
- Standardized process exit code taxonomy (C/LSB/systemd/BSD), especially systemd-specific `200+` invocation failures.
- Practical examples (`$MONITOR_*`) and cross-references.

### Important symbols/configuration
- Credential directives:
- `LoadCredential=ID[:PATH]`
- `LoadCredentialEncrypted=ID[:PATH]`
- `ImportCredential=GLOB[:RENAME]`
- `SetCredential=ID:VALUE`
- `SetCredentialEncrypted=ID:VALUE`
- Key credential behavior:
- Non-absolute `PATH` can mean “import by credential name” from manager/credstore.
- Missing credential is non-fatal in some inherit/default cases.
- Directory path loads recursively as multiple credentials (`ID_$FILENAME`).
- Encrypted credentials are decrypted/authenticated at activation time; user/system targeting must match encryption mode.
- Credential precedence:
- `LoadCredential*` overrides `ImportCredential=`.
- `LoadCredential*` and `ImportCredential=` override `SetCredential=`.
- For duplicate names in `ImportCredential=`, first match wins.
- Environment assembly precedence (later wins):
- `DefaultEnvironment=`/kernel/systemctl manager env
- Manager-defined vars
- Passed manager env (`PassEnvironment=` rules)
- Unit `Environment=`
- `EnvironmentFile=`
- PAM-provided vars
- Final `UnsetEnvironment=` removes keys.
- Notable exported vars:
- Runtime/service identity: `$INVOCATION_ID`, `$SYSTEMD_EXEC_PID`, `$MAINPID`
- Credential/file-path integration: `$CREDENTIALS_DIRECTORY`, `%d`
- Activation/logging/watchdog/socket vars: `$LISTEN_*`, `$NOTIFY_SOCKET`, `$WATCHDOG_*`, `$JOURNAL_STREAM`
- Stop/handler telemetry: `$SERVICE_RESULT`, `$EXIT_CODE`, `$EXIT_STATUS`, `$MONITOR_*`
- Trigger metadata: `$TRIGGER_*`
- Pressure protocol vars: `$MEMORY_PRESSURE_*`, `$CPU_PRESSURE_*`, `$IO_PRESSURE_*`
- SysV compatibility:
- `UtmpIdentifier=` (4-char effective ID, `%` specifier expansion)
- `UtmpMode=` (`init|login|user`)

### Dependencies and referenced interfaces
- Strong ties to other manpages/APIs:
- `systemd.service(5)`, `systemd.unit(5)`, `systemd.resource-control(5)`, `systemd-system.conf(5)`
- `systemd-creds(1)`, `systemd-path(1)`, `systemctl(1)`, `pam_systemd(8)`
- libsystemd/service protocols: `sd_notify(3)`, `sd_listen_fds(3)`, watchdog APIs
- Kernel/userspace primitives: `execve(2)`, `fork(2)`, `pidfd_open(3)`, `glob(7)`, sockets
- External credential ingress paths: container interface, SMBIOS/fw_cfg, kernel cmdline.

### Integration role
This section defines the operational contract between unit configuration and runtime behavior:
- How secrets/config are injected safely into processes.
- What environment/state metadata unit commands and handlers can rely on.
- How failures surface (both high-level `SERVICE_RESULT` and low-level numeric exit codes).
- How activation and monitoring units exchange context (`OnFailure=`/`OnSuccess=` via `$MONITOR_*`).

### Risks and gotchas
- `SetCredential=` is unsafe for secrets (IPC visibility); use encrypted/load paths instead.
- Credential lookup order and non-fatal missing cases can mask misconfiguration.
- `ImportCredential=` decryption failures are skipped with warning (not hard-fail), unlike explicit encrypted settings.
- `$MONITOR_*` is suppressed when many units share one non-templated handler unit.
- Trigger vars are best-effort and lossy; unsuitable as authoritative causality.
- `$JOURNAL_STREAM` presence alone is insufficient; inode/device comparison is required.
- Kernel command-line credential passing is explicitly discouraged for secrecy.

### Study notes
- Memorize precedence chains (credentials and environment) since behavior depends on order.
- Treat `EXIT_*` 200+ as “pre-exec setup failures” mapped directly to specific unit options.
- For robust handlers, prefer `ExecStopPost=` and templated `OnFailure=` targets.
- Use `%d`/`$CREDENTIALS_DIRECTORY` as primary credential path abstraction, especially for user services.
