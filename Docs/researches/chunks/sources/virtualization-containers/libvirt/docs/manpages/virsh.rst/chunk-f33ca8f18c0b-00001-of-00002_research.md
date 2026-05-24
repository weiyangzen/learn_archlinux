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
