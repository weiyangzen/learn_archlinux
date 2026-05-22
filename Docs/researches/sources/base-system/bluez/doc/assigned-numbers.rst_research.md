# Research: sources/base-system/bluez/doc/assigned-numbers.rst

- Purpose: Defines the pre-allocated RFCOMM channel map (1-31) for common classic Bluetooth profiles to avoid channel conflicts.
- Important symbols/config: Single `csv-table` mapping profile names (e.g., DUN, SPP, HFP HF/AG, PBAP, MAP) to numeric channel IDs.
- Dependencies: Relies on RFCOMM profile conventions from BlueZ/classic Bluetooth stack behavior; no runtime API in this file.
- Integration role: Acts as reference data for documentation, troubleshooting, and interoperability checks when selecting RFCOMM ports.
- Risks: Table can become stale if profile assignments evolve; users may incorrectly hardcode channels without SDP validation.
- Study notes: Keep this as a quick lookup, but treat SDP/service discovery as authoritative in dynamic environments.
