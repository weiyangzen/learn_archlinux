# Research: livecd-talk.service

## Source
- File: `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/livecd-talk.service`
- Type: systemd unit (`.service`), 449 bytes, text

## Purpose
Boot-time accessibility announcer that switches to VT13, plays speech prompt/audio, returns to VT1, then starts `espeakup.service`.

## Important Symbols / Config
- `ConditionKernelCommandLine=accessibility=on`: accessibility-only activation.
- `After=livecd-alsa-unmuter.service`: requires prior audio unmute stage.
- `Before=getty@tty1.service`: runs before primary console getty.
- `TTYPath=/dev/tty13` with `StandardInput=tty`: binds interaction to dedicated virtual terminal.
- `ExecStartPre=/usr/bin/chvt 13`: switch to VT13.
- `ExecStart=/usr/local/bin/livecd-sound -p`: play speech/prompt payload.
- `ExecStartPost=/usr/bin/chvt 1`: return to default console.
- `ExecStartPost=systemctl start espeakup.service`: launch persistent screen-reader.
- `TTYVHangup=yes`, `TTYVTDisallocate=yes`, `RemainAfterExit=true`
- `WantedBy=multi-user.target`

## Dependencies
- `/usr/local/bin/livecd-sound` helper with `-p` mode.
- `chvt` and VT subsystem support.
- `espeakup.service` unit presence.
- Proper sequencing with audio unmuter service.

## Integration Role
Bridges early boot and steady-state accessibility: provides immediate audible feedback pre-login and transitions into ongoing console screen-reader support.

## Risks
- Hardcoded VTs (`13` then `1`) assume expected console layout; custom boot flows could conflict.
- Failures in `chvt` or missing `espeakup.service` degrade accessibility despite unit activation.
- Multiple `ExecStartPost` directives are order-sensitive and should be preserved.

## Study Notes
This unit contains most accessibility-session orchestration in systemd form. Pair with getty behavior and `espeakup` unit definition for full startup path analysis.
