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
