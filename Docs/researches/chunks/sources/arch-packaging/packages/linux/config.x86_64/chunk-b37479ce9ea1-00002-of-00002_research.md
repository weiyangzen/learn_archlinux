# Chunk Research Report

- Worker slot: `20`
- Chunk id: `chunk-b37479ce9ea1-00002-of-00002`
- Source: `sources/arch-packaging/packages/linux/config.x86_64`
- Byte range: `262144-292411`
- Scope note: analysis is limited strictly to this byte slice.

## 1) What this chunk contains

This chunk is the tail portion of an x86_64 Linux kernel `.config`-style file. It starts mid-line (`G_SUNRPC_BACKCHANNEL=y`), then covers:

- End of network/distributed filesystems options.
- NLS/unicode settings.
- Security stack and Linux Security Module (LSM) selections.
- Kernel hardening defaults.
- Large crypto subsystem matrix (core, algorithms, hardware offload, key/cert trust chain).
- Library/compression/checksum/runtime utility configs.
- Kernel hacking/debug/tracing/testing options.
- Final trailing toggles for `io_uring` features.

The chunk appears to include the end of the file.

## 2) Visible APIs/config/data contracts

These are configuration contracts exposed by this slice, grouped by subsystem.

### 2.1 Filesystem and network filesystem surface

- Remote/distributed FS enabled mostly as modules:
- `CONFIG_CEPH_FS=m`, `CONFIG_CIFS=m`, `CONFIG_SMB_SERVER=m`, `CONFIG_AFS_FS=m`, `CONFIG_9P_FS=m`, `CONFIG_DLM=m`.
- Feature flags around those modules:
- `CONFIG_CIFS_ALLOW_INSECURE_LEGACY=y`
- `CONFIG_CIFS_SMB_DIRECT=y`, `CONFIG_SMB_SERVER_SMBDIRECT=y`
- `CONFIG_CIFS_COMPRESSION=y`, `CONFIG_CIFS_FSCACHE=y`, `CONFIG_CEPH_FSCACHE=y`, `CONFIG_AFS_FSCACHE=y`, `CONFIG_9P_FSCACHE=y`
- RPC/GSS linkage for network filesystems and security contexts:
- `CONFIG_RPCSEC_GSS_KRB5=m` and multiple enctype families enabled.

### 2.2 Locale/text data interfaces

- Core NLS enabled (`CONFIG_NLS=y`) with default `utf8` (`CONFIG_NLS_DEFAULT="utf8"`).
- Very broad codepage module set (`cp437` built-in, many others as `m`).
- `CONFIG_UNICODE=y` plus `CONFIG_NLS_UTF8=m` and `CONFIG_NLS_UCS2_UTILS=m`.

### 2.3 Security/LSM policy composition

- Base security framework is on (`CONFIG_SECURITY=y`, `CONFIG_SECURITYFS=y`, path/network hooks enabled).
- Multiple major LSMs built in:
- SELinux (`CONFIG_SECURITY_SELINUX=y`)
- Smack (`CONFIG_SECURITY_SMACK=y`)
- TOMOYO (`CONFIG_SECURITY_TOMOYO=y`)
- AppArmor (`CONFIG_SECURITY_APPARMOR=y`)
- Landlock (`CONFIG_SECURITY_LANDLOCK=y`)
- Lockdown/Yama/SafeSetID/LoadPin/IPE also enabled.
- Runtime LSM order string is explicitly set to:
- `CONFIG_LSM="landlock,lockdown,yama,integrity,bpf"`
- Default security policy remains DAC (`CONFIG_DEFAULT_SECURITY_DAC=y`), not SELinux/Smack/TOMOYO/AppArmor.

### 2.4 Integrity/trust/signature contracts

- Integrity core enabled (`CONFIG_INTEGRITY=y`, keyring integration enabled).
- IMA/EVM explicitly disabled in this chunk (`# CONFIG_IMA is not set`, `# CONFIG_EVM is not set`).
- Module/signature trust pipeline:
- `CONFIG_MODULE_SIG_KEY="certs/signing_key.pem"`
- `CONFIG_MODULE_SIG_KEY_TYPE_ECDSA=y`
- System trusted/revocation keyring support enabled, but key lists are empty strings:
- `CONFIG_SYSTEM_TRUSTED_KEYS=""`
- `CONFIG_SYSTEM_REVOCATION_KEYS=""`

### 2.5 Hardening defaults

- Stack and allocation hardening:
- `CONFIG_INIT_STACK_ALL_ZERO=y`
- `CONFIG_INIT_ON_ALLOC_DEFAULT_ON=y`
- FORTIFY/usercopy/list hardening enabled.
- Lockdown LSM is enabled but force mode is none:
- `CONFIG_LOCK_DOWN_KERNEL_FORCE_NONE=y`.

### 2.6 Crypto API and algorithm surface

- Crypto framework broadly enabled (core, AEAD/hash/RNG interfaces).
- Mix of built-in (`y`) and modular (`m`) primitives; AES/SHA family available built-in, many others modular.
- DRBG and jitterentropy enabled (`CONFIG_CRYPTO_DRBG=y`, `CONFIG_CRYPTO_JITTERENTROPY=y`).
- x86 accelerated algos mostly modular (`CONFIG_CRYPTO_AES_NI_INTEL=m`, etc.).
- Hardware crypto offload includes multiple vendor stacks as modules (`QAT`, `CCP`, `NITROX`, `VIRTIO`, etc.).

### 2.7 Debug/tracing/runtime observability interfaces

- Debug kernel and rich tracing stack enabled:
- `CONFIG_DEBUG_KERNEL=y`, `CONFIG_DYNAMIC_DEBUG=y`
- `CONFIG_TRACING=y`, `CONFIG_FTRACE=y`
- kprobe/uprobe/eprobe/bpf events enabled.
- Memory debugging mix:
- `CONFIG_SLUB_DEBUG=y`, `CONFIG_PAGE_POISONING=y`, `CONFIG_DEBUG_WX=y`, `CONFIG_PTDUMP=y`
- `CONFIG_KFENCE=y` with explicit sample interval/object pool settings.
- Devmem restrictions are on:
- `CONFIG_STRICT_DEVMEM=y`, `CONFIG_IO_STRICT_DEVMEM=y`.

### 2.8 Data values worth preserving

Notable fixed values in this chunk include:

- `CONFIG_LSM_MMAP_MIN_ADDR=65536`
- `CONFIG_SECURITY_TOMOYO_POLICY_LOADER="/usr/bin/tomoyo-init"`
- `CONFIG_SECURITY_TOMOYO_ACTIVATION_TRIGGER="/usr/lib/systemd/systemd"`
- `CONFIG_CONSOLE_LOGLEVEL_DEFAULT=4`, `CONFIG_MESSAGE_LOGLEVEL_DEFAULT=4`
- `CONFIG_FRAME_WARN=2048`
- `CONFIG_RCU_CPU_STALL_TIMEOUT=60`
- `CONFIG_TRACE_SYSCALL_BUF_SIZE_DEFAULT=63`
- `CONFIG_KFENCE_SAMPLE_INTERVAL=100`, `CONFIG_KFENCE_NUM_OBJECTS=255`
- `CONFIG_CMA_SIZE_MBYTES=0`

## 3) Control flow and behavioral implications

Although this is declarative config, it drives concrete runtime/build-time control paths:

- LSM initialization and hook ordering follows `CONFIG_LSM` string. Even with SELinux/AppArmor/Smack/TOMOYO built, active ordering/default behavior is controlled by this line and boot/runtime policy loading.
- Security model defaults to DAC (`CONFIG_DEFAULT_SECURITY_DAC=y`), so mandatory controls require explicit activation/policy setup.
- Trust/signing flow supports keyring-based verification and revocation, but blank trusted/revocation key lists imply dependence on built-in defaults/UEFI-loaded keys and downstream packaging key provisioning.
- Enabling many tracing/debug options increases observability paths (ftrace, probes, hist triggers, mmiotrace) and can change overhead/attack surface expectations versus a minimal production profile.
- Remote FS/SMB/NFS-adjacent features are largely modular; behavior depends on module load order and userspace components (e.g., keyutils, kerberos, cachefiles where applicable).
- Hardening defaults (zero-init stack/on-alloc, FORTIFY, hardened usercopy) alter memory initialization and checking behavior globally.

## 4) Dependencies and coupling visible in this chunk

- Strong userspace coupling is implied for security modules and policy loaders:
- TOMOYO paths point to systemd startup and `/usr/bin/tomoyo-init`.
- SELinux/AppArmor/Smack enablement needs matching userspace policy/tooling.
- Crypto and signature stack depends on certificate/key material generated/provided by kernel packaging/build pipeline (`certs/signing_key.pem`, keyrings).
- Filesystem feature usability depends on external services/protocols:
- Kerberos for RPCSEC GSS paths, SMB server/client userspace tooling, and optional FS cache infra.
- Hardware crypto modules depend on specific hardware/drivers being present at runtime.

## 5) Risks and notable tradeoffs in this chunk

- `CONFIG_CIFS_ALLOW_INSECURE_LEGACY=y` permits legacy insecure CIFS behavior; this is a compatibility-vs-security tradeoff.
- Broadly enabled debug/tracing (`DEBUG_KERNEL`, `DYNAMIC_DEBUG`, ftrace/probe events, debugfs allow-all) can expose additional introspection surface and performance cost.
- Multiple LSMs are compiled in, but runtime LSM list excludes some major ones from default ordering; policy expectations may diverge from operator assumptions.
- IMA/EVM disabled while integrity core is on: measured/appraisal guarantees are not active by default despite integrity infrastructure presence.
- Lockdown compiled but forced mode is none, so lockdown protections are not mandatorily enforced unless activated by other mechanisms.
- Extensive module footprint (network FS + crypto accelerators + testing hooks) increases complexity and potential module-level vulnerability surface.

## 6) Unresolved cross-chunk references

Because this is chunk `00002-of-00002`, several references depend on prior bytes:

- The first visible token is truncated (`G_SUNRPC_BACKCHANNEL=y`), indicating its full key name starts in chunk `00001`.
- Any earlier section choices that gate/justify these tail options (architecture baseline, preemption, BPF core choices, MM/IO prerequisites, module signature enforcement mode) are outside this chunk.
- Whether this file includes additional metadata/header comments before this slice must be confirmed from chunk `00001`.

## 7) Practical summary for repository research

This tail chunk defines a kernel profile with:

- broad filesystem/network protocol support via modules,
- a security-capable but policy-dependent LSM/integrity setup,
- strong hardening defaults in memory handling,
- extensive crypto and certificate infrastructure,
- and unusually rich debugging/tracing instrumentation for a distro kernel config.

Interpretation of default enforcement/security posture requires combining with chunk `00001` for complete context (especially around any earlier security/signing and core subsystem toggles).
