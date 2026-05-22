# Research: livecd-alsa-unmuter.service

## Source
- File: `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/livecd-alsa-unmuter.service`
- Type: systemd unit (`.service`), 374 bytes, text

## Purpose
Unmutes sound card controls in the live Arch environment when accessibility mode is requested.

## Important Symbols / Config
- `ConditionKernelCommandLine=accessibility=on`: only runs in accessibility boot mode.
- `Wants=systemd-udev-settle.service`
- `After=systemd-udev-settle.service sound.target`: delays execution until udev settle and sound target timing point.
- `Type=oneshot`
- `ExecStart=/usr/local/bin/livecd-sound -u`: performs unmute action.
- `WantedBy=sound.target`: ties activation to audio readiness stage.

## Dependencies
- `/usr/local/bin/livecd-sound` helper with `-u` behavior.
- `systemd-udev-settle.service` availability for stable device enumeration.
- Audio stack and ALSA device presence in live boot.

## Integration Role
Prepares audible output for accessibility workflows, and is explicitly ordered before the screen-reader startup chain (`livecd-talk.service` declares `After=` this unit).

## Risks
- `systemd-udev-settle` can add boot latency on some hardware.
- Missing or unsupported mixer controls can leave output muted despite successful service completion.

## Study Notes
This unit is one part of a broader accessibility boot pipeline. Follow into `livecd-talk.service` and `livecd-sound` script logic to verify end-to-end speech output behavior.
