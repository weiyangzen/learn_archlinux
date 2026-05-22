# Research: sources/base-system/btrfs-progs/Documentation/trouble-index.rst

## Purpose
This file is a troubleshooting index page for Btrfs users and operators. It explains common runtime/system-log error messages, their likely causes, and practical recovery or mitigation actions. It bridges terse kernel/progs error text to actionable operational guidance.

## Important Symbols / Config / Commands
- Log signature example: `parent transid verify failed on <bytenr> wanted <gen> found <gen>`.
- Recovery/mount tooling and options:
- `btrfs scrub` (read-write) for repairing bad metadata replicas when a good copy exists.
- Mount rescue mode: `-o rescue=all,ro` for salvage-oriented read-only access.
- `btrfs-restore` for extracting data despite some metadata mismatches.
- Space diagnostics and behavior notes:
- `ENOSPC` discussion differentiates data-chunk exhaustion vs metadata/chunk-workspace constraints.
- `btrfs fi df` shown to inspect profile-specific usage.
- Balance/profile conversion caveats:
- Historical progs limitation: RAID1 -> DUP conversion required `btrfs-progs >= 4.7`.
- Integrity downgrade guardrail: `btrfs balance start -f` required when reducing metadata redundancy.
- Superblock/signature operations:
- Preferred: `wipefs` (`-o <offset>` or `-a`) for signature cleanup.
- Manual low-level writes via `dd` to remove/restore `_BHRfS_M` at known superblock offsets.
- Generic errno taxonomy contextualized for filesystem internals: `ENOENT`, `ENOMEM`, `EINVAL`, `EUCLEAN`, `EIO`, `EEXIST`, `ENOSPC`, `EOPNOTSUPP`.

## Dependencies
- Runtime ecosystem assumptions:
- Linux kernel Btrfs driver logging (`dmesg`/syslog/journal output semantics).
- `btrfs-progs` userspace commands (`btrfs`, `btrfs-restore`, balance/scrub workflows).
- `util-linux` (`wipefs`) and standard block tools (`dd`).
- Documentation linkage dependency:
- References other docs via ReST links (`:doc:`), e.g. scrub and restore pages.

## Integration Role
- Lives under `Documentation/` in `btrfs-progs` sources as operator-facing guidance.
- Serves as an index/knowledge base for support triage and incident response.
- Encodes project policy and expected behavior around safety boundaries (e.g., when redundancy reduction requires explicit force).

## Risks / Gaps
- Potentially destructive examples (`dd`, `wipefs -a`) can erase signatures; misuse risk is high if device path is wrong.
- Some statements are version-scoped (e.g., conversion limitation before 4.7) and may age if not maintained.
- The `TODO` section is incomplete, signaling known coverage gaps in transient-vs-persistent error categorization.
- Error mappings are intentionally broader than strict errno text; readers may misinterpret without context.

## Study Notes
- Core conceptual model emphasized: Btrfs metadata integrity relies on generation-linked b-tree parent/child verification and checksums/replication.
- Practical triage sequence implied:
- Classify error as transient vs persistent corruption.
- Check availability of healthy replicas before attempting repair.
- Prefer high-level supported tools (`scrub`, `balance`, `wipefs`) before raw block writes.
- For forensic/recovery workflows, validate salvaged data manually when integrity guarantees are weakened.
