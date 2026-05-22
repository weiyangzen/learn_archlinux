# Group Research Trace: group-000517-3f9d4484a6b9

## Scope Summary
This group covers libalpm transaction core for remove/sync execution plus security and utility foundations:
- Remove pipeline (`remove.*`)
- Sync/upgrade pipeline (`sync.*`)
- Transaction state orchestration (`trans.*`)
- Signature/key verification (`signing.*`)
- Sandboxing primitives (`sandbox*`)
- Shared utility and version comparison infrastructure (`util.*`, `version.c`)

## Cross-File Integration Notes
- `trans.c` is the orchestrator that dispatches to remove or sync stages.
- `sync.c` and `remove.c` are complementary commit engines; sync may invoke removal first for replacements/conflicts.
- `signing.c` is a trust gate consumed during sync load/validation.
- `sandbox.c` + `sandbox_fs.c` + `sandbox_syscalls.c` constrain download/runtime behavior used by utility/download paths.
- `util.c` underpins filesystem, archive, chroot, cache, checksum, and parsing behaviors across all modules.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/remove.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/remove.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/sandbox.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/sandbox.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/sandbox_fs.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/sandbox_fs.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/sandbox_syscalls.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/sandbox_syscalls.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/signing.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/signing.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/sync.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/sync.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/trans.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/trans.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/util.c_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/util.h_research.md`
- `Docs/researches/sources/arch-packaging/pacman/lib/libalpm/version.c_research.md`
