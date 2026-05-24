## `sources/base-system/systemd/NEWS` (chunk `a33df969c826-00003-of-00005`, bytes 524288–786432)

### Purpose
This chunk is upstream **systemd release notes** (roughly `CHANGES WITH 249` back through `238`, partial). It documents feature additions, behavior changes, deprecations, and compatibility warnings that affect packaging, boot behavior, service policy, networking, storage, and API consumers.

### Important symbols / configuration surfaced in this chunk
- **Unit/service policy**: `OnSuccess=`, `Upholds=`, `PropagatesStopTo=`, `ConditionFirmware=`, `ConditionOSRelease=`, `ConditionCPUFeature=`, `ConditionSecurity=tpm2`, `ProtectProc=`, `ProcSubset=`, `PrivateIPC=`, `ExecPaths=`, `NoExecPaths=`, `SystemCallLog=`, `SystemCallErrorNumber=kill|log`.
- **Credential flow**: `SetCredential=`, `LoadCredential=`, `$CREDENTIALS_DIRECTORY`, plus nspawn credential forwarding.
- **Storage/boot/image stack**: `systemd-sysext`, `ExtensionImages=`, `root=tmpfs`, `/etc/veritytab`, `systemd-repart` growth/encrypt/copy features, discoverable partition flags (including grow-fs behavior), root hash/signature options.
- **Crypto/auth**: `/etc/crypttab` additions (`headless`, `password-echo=`, socket-backed key files, TPM2/FIDO2/PKCS#11 support), `systemd-cryptenroll`.
- **Network stack**: heavy `systemd-networkd` expansion (`ActivationPolicy=`, DHCPv4/v6 options, RA allow/deny lists, B.A.T.M.A.N., queueing disciplines, bridge MDB, route policy controls), `systemd-resolved` knobs (`CacheFromLocalhost=`, `DNSStubListenerExtra=`, DNSSEC/NSID behavior), `resolvectl` feature growth.
- **Tooling/UX/API**: broad `--json=` additions, `Describe()` D-Bus methods, sd-bus/sd-event API extensions, pager/legend/color behavior changes.
- **Build/runtime switches**: weak runtime deps via `dlopen()`, `-Dmode=developer|release`, split-usr deprecation notice, branch rename to `main`.

### Dependencies / version gates called out
- Kernel-sensitive features: uid-mapped mounts (5.12), procfs hidepid per-mount (5.8+), memory_recursiveprot (5.7+), multiple cgroup v2 behaviors.
- Runtime/library coupling: TPM2/FIDO2/PKCS#11 paths, `libfido2` optional loading, seccomp/syscall tables, newer `less` requirement for hyperlink-safe paging.
- Packaging assumptions: distro triggers for udev/sysusers/tmpfiles, PAM path migration (`/usr/lib/pam.d`), NSS module interactions.

### Integration role
In this repo’s source-research context, this file is a **compatibility and migration map**: it explains why Arch/systemd behavior changes across versions (unit semantics, defaults, naming, cgroup/security posture), and which config keys or kernel/library prerequisites must align.

### Risks highlighted in this chunk
- Explicit upstream incompatibility notices:
  - udev `bind/unbind` event model fallout and required rules/app updates.
  - journal format/hardening incompatibility with older readers.
  - net naming scheme shifts (`net.naming_scheme=` migrations).
- Operational breakage vectors:
  - Dynamic users + NSS/network recursion deadlocks (notably resolved/networkd era changes).
  - Deprecated/removed knobs (`ConditionNull=`, `.include`, split-usr path).
  - Security-default tightening can break legacy expectations (seccomp, namespace/proc restrictions, noexec/suid behavior).

### Study notes
- Treat `NEWS` here as a **change index**, not normative spec; follow referenced manpages/spec URLs for final semantics.
- For upgrade analysis, prioritize sections marked incompatibility/deprecation and defaults flips.
- Build a per-version checklist from this chunk for:
  1. unit file directive compatibility,
  2. networkd/resolved config drift,
  3. crypttab/verity workflow changes,
  4. kernel/lib minimums for enabled features.
