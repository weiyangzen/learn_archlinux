# Group Research Trace: `group-000812-108957a67d2a`

## Scope Summary
Worker slot `19` processed two BlueZ RAP ranging sources under `sources/base-system/bluez/profiles/ranging/`.

- `rap.c` is the profile/plugin orchestration layer, handling BlueZ service lifecycle and shared adapter HCI ownership.
- `rap_hci.c` is the LE CS HCI state-machine and event parsing layer, converting HCI subevents into RAP callbacks.

Together they implement a split architecture: adapter-shared raw HCI transport + per-device RAP state machine and event decoding.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/profiles/ranging/rap.c_research.md`
- `Docs/researches/sources/base-system/bluez/profiles/ranging/rap_hci.c_research.md`

## Notes
- All manifest files were readable text sources; no binary/unreadable metadata fallback reports were needed.
- Outputs were limited to `Docs/researches` paths for this group.
