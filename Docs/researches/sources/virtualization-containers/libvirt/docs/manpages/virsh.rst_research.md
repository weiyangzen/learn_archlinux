# Research: sources/virtualization-containers/libvirt/docs/manpages/virsh.rst

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/docs/manpages/virsh.rst`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/docs/manpages/virsh.rst/chunk-f33ca8f18c0b-00001-of-00002_research.md` |
| 2 | 262144-313408 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/docs/manpages/virsh.rst/chunk-f33ca8f18c0b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f33ca8f18c0b-00001-of-00002`

### `sources/virtualization-containers/libvirt/docs/manpages/virsh.rst` (chunk `f33ca8f18c0b-00001-of-00002`)

- **Purpose:** Primary manpage for `virsh`, the CLI front-end to libvirt for managing domains/hosts/networks/storage/devices across hypervisors (QEMU/KVM, Xen, LXC, etc.). Defines CLI grammar, command semantics, and operational caveats.
- **Scope in this chunk:** Global CLI behavior and options, then large command catalog sections: generic commands, domain commands, device commands, node device commands, virtual network commands, network port commands, interface commands, storage pool commands, and start of volume commands (chunk ends during `vol-wipe`).

- **Important symbols/configuration patterns:**
- `virsh [OPTION]... COMMAND [ARG]...` and `COMMAND_STRING` mode with shell-like quoting/comments.
- Connection/auth controls: `--connect URI`, `--readonly`, keepalive (`--keepalive-interval`, `--keepalive-count`), polkit behavior (`--no-pkttyagent`).
- Recurrent state-targeting flags across commands: `--live`, `--config`, `--current` (and compatibility alias `--persistent` on some commands).
- Recurrent XML/query tooling: `--xpath`, `--wrap`, `--validate`, `--print-xml`.
- Unit handling: scaled integers with explicit SI/IEC suffix table; defaults vary by command (bytes vs KiB), a frequent footgun.
- Async job control pattern: background jobs + monitoring via `blockjob`/`domjobinfo`, cancellation via `domjobabort` or SIGINT.
- Cross-command lifecycle controls: `start/shutdown/destroy/reboot/reset/suspend/resume`, migration, save/restore/managedsave.
- Event-driven operations: `event`, `await`, and similar `*-event` commands for domain/network/pool/nodedev.

- **Dependencies and external coupling:**
- Requires active libvirt daemon (`libvirtd`) and suitable privileges (often root).
- Heavy dependence on hypervisor capability differences; behavior varies by QEMU/Xen/LXC/ESX.
- Guest-agent-dependent commands (`guestinfo`, `domifaddr --source agent`, `domfsinfo`, `dompmsuspend`, password/SSH key operations, etc.).
- Relies on libvirt XML schemas/docs (`formatdomain`, `formatnetwork`, `formatstorage`, `formatcaps`, URI docs), and host facilities (KSM, polkit, storage/network stacks).

- **Integration role in repo/system:**
- Acts as canonical operator/API-surface reference for libvirt CLI usage.
- Encodes compatibility expectations (legacy spellings/aliases retained) that scripts and automation may rely on.
- Bridges user workflows to libvirt object models (domain/network/pool/volume/nodedev) and XML definitions.

- **Risks and sharp edges:**
- **Destructive operations:** `destroy`, `undefine` with storage deletion, pool/volume deletion/wipe, migration flags that can risk corruption if misused.
- **State ambiguity:** default behavior without `--live/--config/--current` differs by hypervisor; easy to change wrong config plane.
- **Async semantics:** command return does not always mean completion (`shutdown`, block jobs, setmem/setvcpus in some contexts).
- **Race/older-daemon caveats:** list commands can race on old servers; unstable visibility.
- **Migration complexity:** many interdependent flags (`--postcopy`, storage copy modes, compression, TLS, URIs) with failure modes and recovery constraints.
- **Guest agent assumptions:** many “works if agent exists/runs” paths can silently reduce functionality.
- **Partial XML matching risk:** attach/detach/update with incomplete device XML can target unintended devices.

- **Study notes (for efficient mastery):**
- Learn recurring flag triads first: `--live/--config/--current`, `--wait/--async/--verbose`, `--xpath/--wrap`.
- Treat command families as object APIs: domain/device/network/pool/volume each has consistent CRUD + dumpxml/edit/event patterns.
- For automation, always force explicit units and explicit config plane to avoid default-dependent behavior.
- Prefer event/job polling flows over synchronous assumptions.
- This chunk is incomplete (ends in volume section); expect remaining volume/snapshot/secret/etc. material in chunk 2.

### Chunk 2: `chunk-f33ca8f18c0b-00002-of-00002`

## `sources/virtualization-containers/libvirt/docs/manpages/virsh.rst` (chunk `00002/00002`)

### Purpose
This chunk documents advanced `virsh` command families and operational constraints:
- Storage volume actions (`vol-*`, including wipe algorithms and resize behavior)
- Secret lifecycle (`secret-*`)
- Snapshot lifecycle (`snapshot-*`)
- Checkpoint lifecycle (`checkpoint-*`)
- Network filter and binding management (`nwfilter-*`, `nwfilter-binding-*`)
- Hypervisor-specific escape hatches (`qemu-*`, `lxc-enter-namespace`)
- Runtime environment variables and project metadata (bugs/authors/license)

### Important symbols / configuration
- Wipe algorithms: `zero`, `nnsa`, `dod`, `bsi`, `gutmann`, `schneier`, `pfitzner7`, `pfitzner33`, `random`, `trim`
- Common XML tooling flags across commands: `--validate`, `--xpath`, `--wrap`, `--security-info`
- Safety/behavior flags with high impact:
  - Snapshots: `--disk-only`, `--quiesce`, `--atomic`, `--live`, `--no-metadata`, `--reuse-external`, `--force`, `--reset-nvram`
  - Checkpoints: `--quiesce`, `--redefine`, `--redefine-validate`
- Environment controls:
  - Logging/debug: `VIRSH_DEBUG`, `VIRSH_LOG_FILE`, `LIBVIRT_DEBUG`
  - Connection selection: `LIBVIRT_DEFAULT_URI` (preferred), `VIRSH_DEFAULT_CONNECT_URI` (deprecated)
  - Editors/history: `VISUAL`, `EDITOR`, `VIRSH_HISTSIZE`

### Dependencies
- External binaries/features:
  - `scrub` required for several secure wipe algorithms
  - `virt-xml-validate(1)` equivalent RNG schema validation path
  - Guest agent required for `--quiesce`
- Hypervisor/driver-specific capabilities:
  - QEMU monitor/QMP semantics for `qemu-monitor-command`
  - LXC driver requirement for `lxc-enter-namespace`
  - Some features depend on running domain state or hypervisor support (`--atomic`, checkpoint `--size`, snapshot live/full behavior)

### Integration role
This section is the “operational edge” of the manpage:
- Connects declarative XML object models (secret/snapshot/checkpoint/filter XML) with `virsh` CRUD/event commands
- Defines interoperability boundaries between libvirt-managed metadata and external artifacts (external snapshots, metadata-only deletion, redefine workflows)
- Encodes lifecycle coupling rules (notably snapshot vs checkpoint mutual restriction in this version)

### Risks / gotchas
- Data-destruction risk:
  - `vol-wipe`, `snapshot-revert`, `snapshot-delete`, `checkpoint-delete`
- Ambiguous object resolution:
  - Many `vol-*` commands may pick the first match unless `--pool` is supplied
- Security exposure:
  - Passing secret values via CLI `base64` is explicitly insecure/deprecated
  - `--security-info` may expose sensitive XML fields
- Consistency hazards:
  - `--no-metadata` creates artifacts libvirt cannot later manage without redefine
  - External snapshot reuse requires pre-created files with correct metadata
- Unsupported/fragile paths:
  - Hypervisor-specific commands are strongly discouraged and may leave libvirt in confused state
  - Snapshot/checkpoint coexistence limitation called out as current restriction

### Study notes
- Learn by lifecycle groups: create/define → dump/list/info → edit/redefine → delete/revert.
- Track mutual exclusivity and preconditions (`--disk-only` with `--quiesce`, `--memspec` incompatibilities, `--timeout|--async|--block` exclusivity).
- Distinguish:
  - Snapshot = recoverable VM/disk state
  - Checkpoint = changed-block reference points for incremental backup
- For automation, prefer XML + `--validate` and explicit identifiers (UUID/name + pool) to reduce ambiguity.
