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
