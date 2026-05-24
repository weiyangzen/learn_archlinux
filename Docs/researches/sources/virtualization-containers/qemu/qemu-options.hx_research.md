# Research: sources/virtualization-containers/qemu/qemu-options.hx

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/qemu-options.hx`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/qemu-options.hx/chunk-9e4ad16f32f9-00001-of-00002_research.md` |
| 2 | 262144-286443 | `Docs/researches/chunks/sources/virtualization-containers/qemu/qemu-options.hx/chunk-9e4ad16f32f9-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9e4ad16f32f9-00001-of-00002`

## `sources/virtualization-containers/qemu/qemu-options.hx` (chunk `00001/00002`)

**Purpose**
- Canonical option-definition source for QEMU system emulation CLI help and docs.
- Uses macro-driven dual output: C-side option metadata/help text and rST documentation text.
- This chunk covers most major CLI families: machine/CPU/accel/topology, storage, display, networking, chardev, boot/kernel, debug/expert, and object creation.

**Important symbols/configuration**
- `DEFHEADING(...)`, `DEF(...)`, `ARCHHEADING(...)`: declare option groups and per-option metadata.
- `SRST`/`ERST`: rST-only blocks; `HXCOMM`: comments ignored by generators.
- `QEMU_OPTION_*` enum tags: stable internal identifiers for parser/help wiring.
- `QEMU_ARCH_*` masks: architecture scoping (`QEMU_ARCH_ALL`, `QEMU_ARCH_I386`, etc.).
- Heavy compile-time gating via `#ifdef CONFIG_*` and platform guards (`CONFIG_SPICE`, `CONFIG_SLIRP`, `CONFIG_POSIX`, `__linux__`, `_WIN32`, etc.).

**Dependencies**
- Build/doc tooling that consumes `.hx` format (explicitly referenced via `docs/devel/docs.rst`).
- Runtime option parser and subsystem backends (KVM/TCG/Xen, block layer, net backends, display backends, chardev backends).
- QMP/QAPI concepts are referenced in text (`query-machines`, `hotpluggable-cpus`, `blockdev-add`, migration channel syntax).

**Integration role**
- Acts as a single source of truth linking:
  - user-visible CLI syntax/help,
  - generated manual sections,
  - option IDs used by parser/runtime dispatch.
- Encodes migration and compatibility guidance directly in option docs (e.g., machine types, RAM backend migration notes, deprecated vs modern storage/network forms).

**Risks / sharp edges**
- Doc/runtime drift risk: defaults and constraints are duplicated in prose and can diverge from implementation.
- Conditional availability risk: many options exist only when specific features/platforms are built in.
- Legacy-option ambiguity: old shortcuts (`-hda/-cdrom/-net/-usbdevice`) coexist with modern forms (`-blockdev/-device/-netdev/-nic`) and can confuse automation.
- Security-sensitive switches are easy to misuse (`-sandbox`, semihosting, SPICE/VNC auth knobs, passthrough TPM, host networking/FD passing).
- Known validation gaps are documented (notably `-audiodev`), implying runtime may continue with degraded behavior.

**Study notes**
- For automation/long-term stability, prefer:
  - storage: `-blockdev` + `-device`,
  - networking: `-netdev` + `-device` or `-nic`,
  - memory/NUMA: `-object memory-backend-*` + `-machine/-numa`.
- Track deprecation/compat controls (`-compat`, legacy shorthand notes) when building management tooling.
- This chunk ends mid “Generic object creation” section (truncated at `filter-buffer`), so object-type coverage is partial here.

### Chunk 2: `chunk-9e4ad16f32f9-00002-of-00002`

## `sources/virtualization-containers/qemu/qemu-options.hx` (chunk `00002-of-00002`)

### Purpose
This chunk is CLI reference text for QEMU `-object` options, mainly around network filter chaining, COLO replication, crypto backends, secret handling, guest security features, authorization backends, and IOThread tuning. It appears to be the tail end of `qemu-options.hx` (ends with `HXCOMM` “last statement” marker).

### Important symbols / configuration surfaced
- Netfilter placement controls (generic across filters):
  - `queue=all|rx|tx`
  - `position=head|tail|id=<id>`
  - `insert=behind|before`
- Network filter objects:
  - `filter-mirror` (`netdev`, `outdev`, optional `vnet_hdr_support`)
  - `filter-redirector` (`indev`/`outdev`; at least one required; cannot reuse same id for both ends)
  - `filter-rewriter` (COLO TCP rewrite path)
  - `filter-dump` (`file`, `maxlen`, libpcap output)
  - `colo-compare` (`primary_in`, `secondary_in`, `outdev`, required `iothread`, optional `notify_dev`, queue/time sizing knobs)
- Crypto/secret/security objects:
  - `cryptodev-backend-builtin`, `cryptodev-vhost-user`
  - `secret` (`data` or `file`, `format=raw|base64`, optional AES-256-CBC via `keyid` + `iv`)
  - `sev-guest` (`cbitpos`, `reduced-phys-bits`, policy/session files, `kernel-hashes`)
  - `igvm-cfg` (`file`; mutually exclusive with other firmware paths like `-bios`)
- Authz objects:
  - `authz-simple`, `authz-listfile`, `authz-pam`
- Threading/perf:
  - `iothread` with adaptive polling controls: `poll-max-ns`, `poll-grow`, `poll-shrink`, `poll-weight`, `aio-max-batch`
  - runtime tuning via QMP `qom-set`
- Terminator/macros:
  - `ERST`
  - `HXCOMM This is the last statement. Insert new options before this line!`
  - `#undef DEF/DEFHEADING/ARCHHEADING`

### Dependencies and coupling
- `colo-compare` depends on a composed topology using `filter-mirror`, `filter-redirector`, `filter-rewriter`, `chardev` sockets, and an `iothread`.
- `cryptodev-*` objects are consumed by `virtio-crypto` devices.
- `secret` objects can depend on other `secret` objects (`keyid`) for decryption.
- `sev-guest` and `igvm-cfg` are consumed through `-machine` properties.
- `authz-*` objects are referenced by network services (TLS/SASL/VNC style auth paths).
- `iothread` objects are referenced by devices supporting `...,iothread=<id>`.

### Integration role
This section acts as operational contract/documentation for assembling multi-object QEMU command lines. It captures object graph wiring rules and option semantics that must match QEMU runtime/QOM/QMP behavior.

### Risks / gotchas
- Security exposure if `secret` uses inline plaintext `data`.
- Misconfigured COLO chains can silently break failover/consistency behavior.
- `igvm-cfg` firmware-source exclusivity can conflict with existing `-bios` workflows.
- Incorrect SEV host-dependent values (`cbitpos`, `reduced-phys-bits`) can prevent secure guest bring-up.
- Aggressive IOThread polling values can waste CPU or hurt latency if untuned.
- `authz-listfile` rule ordering matters (“first match wins”), easy to misconfigure access policy.

### Study notes
- This chunk begins mid-sentence, so one preceding netfilter object description is partially missing.
- The included KVM/Xen COLO command examples are important for reconstructing valid end-to-end topologies.
- For deeper research, correlate each object here with:
  - its QAPI/QOM type implementation,
  - accepted runtime property names,
  - and QMP mutability (especially IOThread polling knobs).
