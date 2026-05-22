# Group Research Trace: group-000112-693098cd775b

## Scope Summary
Group `group-000112-693098cd775b` contains one manifest file focused on live-image power-management policy for ArchISO `releng`.

## Findings
- The source config disables suspend/hibernate/lid-triggered sleep via systemd-logind in the live environment.
- Operational intent is reliability for installer/live sessions over power-saving defaults.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/logind.conf.d/do-not-suspend.conf_research.md`
