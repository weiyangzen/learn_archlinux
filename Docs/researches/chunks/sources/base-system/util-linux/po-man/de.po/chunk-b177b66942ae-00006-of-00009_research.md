## `sources/base-system/util-linux/po-man/de.po` (chunk `00006/00009`)

**Purpose**
- German gettext translation catalog for util-linux manpages (`msgid` English source, `msgstr` German output), with source anchors like `../sys-utils/*.adoc`.
- This chunk is doc-heavy and operationally focused on sysadmin tooling behavior and safety guidance.

**What this chunk covers**
- Tail of `hwclock(8)` docs (timezone/env precedence and RTC device paths).
- Full/large sections for `ipcmk(1)`, `ipcrm(1)`, `ipcs(1)`, `irqtop(1)`, `ldattach(8)`, `losetup(8)`, `lscpu(1)`, `lsipc(1)`, `lsirq(1)`, `lsmem(1)`, `lsns(8)`, and major early-to-mid body of `mount(8)`.

**Important symbols/configuration surfaced**
- Env vars and debug knobs: `TZ`, `TZDIR`, `LOOPDEV_DEBUG=all`, `LSCPU_COLUMNS`, `LSCPU_CACHES_COLUMNS`, `LSMEM_COLUMNS`, `LSNS_DEBUG=all`.
- Paths/interfaces: `/etc/localtime`, `/usr/share/zoneinfo`, `/proc/sysvipc`, `/proc/mounts`, `/etc/fstab`, `/etc/mtab`, `/dev/loop*`, `/dev/loop-control`.
- Kernel/userland interfaces repeatedly referenced: `ioctl` families (`LOOP_*`, mount API behavior), `mount(2)`, `mount_setattr(2)`, namespace/proc/sysfs semantics.

**Dependencies and integration role**
- Depends on upstream AsciiDoc manpage sources (`sys-utils/*.adoc`) and gettext tooling.
- Integrates into localized manpage build/install pipeline; accuracy here directly affects German CLI documentation for core base-system utilities.
- Strong coupling to kernel-version-sensitive behavior documented in util-linux (e.g., mount API evolution, loop lifecycle semantics, IPC data sources).

**Risks in this chunk**
- High drift risk: many entries describe evolving kernel/libmount behavior; stale translations can become misleading.
- Scriptability risk if translations obscure warnings about unstable default output formats (`--output` guidance appears across tools).
- Safety/ops risk: mistranslating destructive or subtle semantics (`ipcrm -a`, loop detach/remove lifecycle, remount/bind semantics, propagation flags) can cause real system impact.
- Chunk ends mid-sentence in `mount(8)` (`X-mount.subdir` section), so this is an incomplete view by design.

**Study notes**
- Treat this chunk as a concentrated reference for util-linux “state/query/control” tools plus `mount` semantics.
- Cross-check especially: IPC command distinctions (`ipcmk` create vs `ipcrm` remove vs `ipcs/lsipc` inspect), loop-device lifecycle, and VFS-vs-filesystem mount option behavior.
- For future review passes, prioritize consistency of option names, kernel terms, and warning tone over literal wording.
