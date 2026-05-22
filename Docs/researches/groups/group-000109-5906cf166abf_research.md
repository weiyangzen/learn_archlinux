# Group Research Trace: group-000109-5906cf166abf

## Scope Summary
This group covers two build-time pacman hook files under ArchISO releng `airootfs`. Together they implement a temporary customization lifecycle:
- A hook that edits mirrorlist content to enable HTTPS mirrors after `pacman-mirrorlist` transactions.
- A cleanup hook that removes all hooks marked with `remove from airootfs` so build-specific hooks do not persist into live/pacstrap usage.

## Cross-File Integration Notes
- Shared sentinel string `remove from airootfs` is the coordination mechanism between producer hooks and cleanup.
- Cleanup hook is broad (`Target = *`, Install/Upgrade/Remove) and post-transaction, implying repeated enforcement.
- Ordering hint via `zzzz99-` name suggests cleanup should run late.
- Main systemic risk is deletion strategy robustness (`rm -- $(grep -Frl ...)`) under shell splitting edge cases.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/pacman.d/hooks/uncomment-mirrors.hook_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/pacman.d/hooks/zzzz99-remove-custom-hooks-from-airootfs.hook_research.md`
