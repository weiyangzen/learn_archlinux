# Group Research: group-000808-af65707dfb51

## Scope
Manifest contains 1 source file, fully reviewed from local workspace.

## Source Files Reviewed
1. `sources/base-system/bluez/profiles/iap/main.c` (text, 10781 bytes)

## Per-File Research Docs Written
1. `Docs/researches/sources/base-system/bluez/profiles/iap/main.c_research.md`

## Group Summary
This group covers a BlueZ iAP profile helper program that:
- exports `org.bluez.Profile1` at `/org/bluez/iap`,
- registers a custom UUID profile with `Role=server`, `Channel=23`, and embedded SDP XML,
- accepts at most one active incoming connection FD,
- runs under GLib main loop with `signalfd`-driven SIGINT/SIGTERM shutdown.

Primary technical risks identified are limited D-Bus argument validation, hard-coded channel/record configuration, and stubbed data handling that reads incoming bytes without protocol processing.
