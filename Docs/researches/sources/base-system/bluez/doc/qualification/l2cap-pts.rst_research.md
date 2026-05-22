# Research: `sources/base-system/bluez/doc/qualification/l2cap-pts.rst`

## Purpose
Captures extensive L2CAP PTS execution evidence, including command-level operator instructions for BR/EDR and LE channel scenarios.

## Important symbols/config
- `:PTS version:` `8.5.3 Build 4`.
- Setup knobs:
  - IXIT `TSPX_psm = 1011`
  - `echo -n 16 > /sys/kernel/debug/bluetooth/hci0/min_encrypt_key_size`
- Predominant baseline: kernel `6.1`, BlueZ `5.69`; selected cases require `6.7`, `6.9`, or marked `future`.
- Massive PASS matrix spanning CED/CFC/CFD/CMC/FOC/OFS/ERM/STM/FIX and LE CFC/CPU/REJ families.
- Repeated tooling commands: `l2test` with many mode flags (`-X ertm`, `-X streaming`, `-V le_public`, credit/window options), plus `btmon`, `l2ping`, `bluetoothctl`/`btmgmt` advertising controls.

## Dependencies
- BlueZ userspace test utility `l2test` and kernel L2CAP behavior.
- Debug/user-space tools (`btmon`, `bluetoothctl`, `btmgmt`, `l2ping`).
- PTS state control and manual confirmations.

## Integration role
Primary verification artifact for L2CAP implementation breadth; links declared ICS features to reproducible test procedures.

## Risks
- Extremely manual and command-heavy; reproducibility depends on exact sequencing.
- Presence of `future` kernel markers suggests some passes rely on not-yet-baselined kernel behavior.
- A few duplicated/misaligned entries (e.g., repeated `IEX/BV-01-C`) indicate possible table hygiene issues.

## Study notes
- File title says `HoGP test results`, but content is L2CAP-specific; treat title as likely copy/paste artifact.
- This is the highest-value troubleshooting reference among the qualification files due to detailed per-test run commands.
