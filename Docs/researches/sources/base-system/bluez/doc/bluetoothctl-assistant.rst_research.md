# Research: sources/base-system/bluez/doc/bluetoothctl-assistant.rst

- Purpose: Documents BAP Broadcast Assistant operations in `bluetoothctl`.
- Important symbols/config: `list`, `show`, `push`; `push` collects metadata LTV input and optional broadcast code handling (auto vs explicit value).
- Dependencies: Uses `org.bluez.MediaAssistant(5)` and BASS control-point semantics over GATT.
- Integration role: Bridges discovered broadcast stream metadata into peer Scan Delegator provisioning flows.
- Risks: Incorrect metadata/broadcast code formatting can break delegation; encrypted stream handling depends on correct key representation (4-16 UTF-8 octets mapped to 16-byte array).
- Study notes: This submenu is interactive and stateful; capture prompt/response behavior in test scripts when automating.
