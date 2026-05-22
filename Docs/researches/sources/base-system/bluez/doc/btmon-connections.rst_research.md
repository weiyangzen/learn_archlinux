# Research: sources/base-system/bluez/doc/btmon-connections.rst

- Purpose: Connection-handle and HCI disconnect/error interpretation guide for btmon traces.
- Important symbols/config: Handle type mapping (ACL/LE/CIS/BIS/SCO), buffer tracking indicator `[used/total]`, curated disconnect reason table with diagnostics.
- Dependencies: HCI event semantics and BlueZ monitor decode tables (`error2str_table` referenced).
- Integration role: Foundational troubleshooting reference for mapping link events to root-cause categories.
- Risks: Handle range assumptions are controller-specific; overgeneralization can misclassify connection types.
- Study notes: Combine with transport-specific docs (A2DP/GATT/CS) to bridge generic disconnect codes to scenario-specific failures.
