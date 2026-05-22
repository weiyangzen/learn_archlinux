# Group Research Trace: group-000271-7aa231a076ee

## Scope Summary
This group covers two mkinitcpio libalpm hook definitions used by Arch packaging to manage initramfs lifecycle during package transactions.

- `60-mkinitcpio-remove.hook`: pre-transaction removal workflow trigger.
- `90-mkinitcpio-install.hook`: post-transaction rebuild/update workflow trigger.

Together they provide lifecycle coverage for kernel/image removal, mkinitcpio package changes, and boot-critical dependency changes.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/libalpm/hooks/60-mkinitcpio-remove.hook_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/libalpm/hooks/90-mkinitcpio-install.hook_research.md`

## Notes
- All files in manifest order were read from local workspace.
- Outputs were restricted to `Docs/researches/` paths for this group.
