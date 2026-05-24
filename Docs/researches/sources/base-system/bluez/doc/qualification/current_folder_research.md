# Folder Research: sources/base-system/bluez/doc/qualification

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 34
- Recursive files: 34
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/doc/qualification/a2dp-pics.rst`

- Status: `OK`
- This file is the A2DP Profile ICS/PICS declaration used for Bluetooth qualification. It states exactly which Source/Sink roles, versions, codecs, transport features, and signaling behaviors are claimed by the BlueZ te...
- - Core symbol namespace: `TSPC_A2DP_*` (table-indexed capability flags).

### `sources/base-system/bluez/doc/qualification/a2dp-pts.rst`

- Status: `OK`
- This file records A2DP qualification test outcomes (PTS 8.5.2 Build 5), including minimal kernel/BlueZ versions, per-test PASS status, and operational pre/post conditions.
- - Test naming pattern: `A2DP/<ROLE>/<SUITE>/<CASE>` plus interop entries.

### `sources/base-system/bluez/doc/qualification/avctp-pics.rst`

- Status: `OK`
- This file declares AVCTP ICS/PICS support for qualification, covering protocol version, dual roles (Controller/Target), and transport/control capability toggles.
- - Core symbol namespace: `TSPC_AVCTP_*`.

### `sources/base-system/bluez/doc/qualification/avctp-pts.rst`

- Status: `OK`
- This file tracks AVCTP PTS outcomes (PTS 8.5.2 Build 5) and identifies which CT/TG test cases passed versus currently blank/unfilled.
- - Test matrix contains CT and TG suites:

### `sources/base-system/bluez/doc/qualification/avdtp-pics.rst`

- Status: `OK`
- This file is the AVDTP ICS/PICS capability declaration. It defines Source/Sink and Initiator/Acceptor behaviors, supported signaling commands/responses, version coverage, and protocol-level error-handling preferences.
- - Core symbol namespace: `TSPC_AVDTP_*`.

### `sources/base-system/bluez/doc/qualification/avdtp-pts.rst`

- Status: `OK`
- This file captures AVDTP PTS test results and execution recipes (PTS 8.5.2 Build 5), spanning SNK/SRC roles and ACP/INT signaling and transport suites.
- - Test naming pattern: `AVDTP/<ROLE>/<ACP|INT>/<SIG|TRA>/...` plus interop case.

### `sources/base-system/bluez/doc/qualification/avrcp-pics.rst`

- Status: `OK`
- This is the AVRCP ICS/PICS declaration that defines controller/target versions, supported command families, pass-through operation categories, browsing/search/cover-art options, volume control behavior, and external p...
- - Core symbol namespace: `TSPC_AVRCP_*`.

### `sources/base-system/bluez/doc/qualification/avrcp-pts.rst`

- Status: `OK`
- This file is a Bluetooth qualification execution log for AVRCP against PTS (Profile Tuning Suite), documenting test outcomes and operator actions needed to pass specific AVRCP Controller (CT), Target (TG), and interop...
- - Document metadata:

### `sources/base-system/bluez/doc/qualification/gap-pics.rst`

- Status: `OK`
- This file is a GAP PICS/ICS capability declaration for Bluetooth qualification, mapping BlueZ/system capabilities to TCRL 2023-1 GAP parameters (`GAP.ICS.p40`) across BR/EDR, LE, and dual-mode BR/EDR/LE contexts.
- - Core structure:

### `sources/base-system/bluez/doc/qualification/gap-pts.rst`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bluez/doc/qualification/gap-pts.rst`

### `sources/base-system/bluez/doc/qualification/gatt-pics.rst`

- Status: `OK`
- This file declares GATT qualification capabilities (`GATT.ICS.p17`, TCRL 2023-1) for client/server roles, ATT transport variants, and supported procedures/features used to scope GATT/ATT conformance testing.
- - Role and transport baseline:

### `sources/base-system/bluez/doc/qualification/gatt-pts.rst`

- Status: `OK`
- This file is the BlueZ GATT qualification execution ledger for Bluetooth PTS. It records concrete, reproducible manual/interactive procedures and PASS outcomes for client/server GATT test cases.
- - Document metadata: `:PTS version: 8.5.3 Build 4`.

### `sources/base-system/bluez/doc/qualification/gavdp-pics.rst`

- Status: `OK`
- This file declares GAVDP ICS/PICS capability selections for qualification scope, aligned with TCRL 2023-1 (`GAVDP.ICS.1.3.2ed3`).
- - Version selections:

### `sources/base-system/bluez/doc/qualification/gavdp-pts.rst`

- Status: `OK`
- This file records PTS test outcomes for GAVDP, mapping test IDs to PASS status, minimum kernel/BlueZ baselines, and operator hints.
- - Document metadata: `:PTS version: 8.5.2 Build 5`.

### `sources/base-system/bluez/doc/qualification/hid-pics.rst`

- Status: `OK`
- This file is the HID Profile ICS/PICS declaration (TCRL 2023-1, `HID.ICS.p9`) specifying which HID classic profile requirements are claimed.
- - Version/role stance:

### `sources/base-system/bluez/doc/qualification/hid-pts.rst`

- Status: `OK`
- This file captures HID PTS execution outcomes for BlueZ, emphasizing Host-side HID profile behavior and operator preconditions.
- - Metadata: `:PTS version: 8.5.2 Build 5`.

### `sources/base-system/bluez/doc/qualification/hogp-pics.rst`

- Status: `OK`
- This file defines HOGP ICS/PICS selections (TCRL 2023-1, `HOGP.ICS.p7`) for HID over GATT qualification scope.
- - Top-level profile stance:

### `sources/base-system/bluez/doc/qualification/hogp-pts.rst`

- Status: `OK`
- This file records HoGP (HID over GATT Profile) PTS test outcomes for the Report Host perspective.
- - Metadata: `:PTS version: 8.5.3 Build 4`.

### `sources/base-system/bluez/doc/qualification/hsp-pics.rst`

- Status: `OK`
- This file provides HSP (Headset Profile) ICS/PICS selections (TCRL 2023-1, `HSP.ICS.p6`) defining supported roles/features and conditional requirements.
- - Version and role choices:

### `sources/base-system/bluez/doc/qualification/hsp-pts.rst`

- Status: `OK`
- Records BlueZ Headset Profile (HSP, Audio Gateway role) PTS qualification outcomes and exact operator steps needed to reproduce passing runs.
- - `:PTS version:` `8.5.3 Build 4`.

### `sources/base-system/bluez/doc/qualification/iopt-pics.rst`

- Status: `OK`
- Defines the Interoperability Test Suite (IOPT) capability declaration used for qualification selection.
- - Declared profile: `TCRL 2023-1`.

### `sources/base-system/bluez/doc/qualification/iopt-pts.rst`

- Status: `OK`
- Documents executed IOPT PTS test outcomes and required setup for profile-level interoperability checks.
- - `:PTS version:` `8.5.3 Build 4`.

### `sources/base-system/bluez/doc/qualification/l2cap-pics.rst`

- Status: `OK`
- Provides the formal L2CAP ICS/PICS capability matrix (TCRL 2023-1) used to scope qualification for BR/EDR and LE data-channel behavior.
- - Transport mode selected: `TSPC_L2CAP_0_3` (`BR/EDR/LE`), while pure `0_1` and `0_2` are not individually selected.

### `sources/base-system/bluez/doc/qualification/l2cap-pts.rst`

- Status: `OK`
- Captures extensive L2CAP PTS execution evidence, including command-level operator instructions for BR/EDR and LE channel scenarios.
- - `:PTS version:` `8.5.3 Build 4`.

### `sources/base-system/bluez/doc/qualification/rfcomm-pics.rst`

- Status: `OK`
- Declares RFCOMM protocol capabilities and supported procedures for qualification scoping.
- - Version selection: `TSPC_RFCOMM_0_2` (RFCOMM v1.2) selected; v1.1 not selected.

### `sources/base-system/bluez/doc/qualification/rfcomm-pts.rst`

- Status: `OK`
- Provides RFCOMM PTS execution results with runbook-like command prompts.
- - `:PTS version:` `8.5.2 Build 5`.

### `sources/base-system/bluez/doc/qualification/scpp-pics.rst`

- Status: `OK`
- Defines Scan Parameters Profile (ScPP/SCPP) ICS selections for qualification.
- - Version: `SCPP v1.0` selected.

### `sources/base-system/bluez/doc/qualification/scpp-pts.rst`

- Status: `OK`
- Documents PTS execution outcomes for Scan Parameters Profile client behavior.
- - `:PTS version:` `8.5.2 Build 5`.

### `sources/base-system/bluez/doc/qualification/sdp-pics.rst`

- Status: `OK`
- Declares Service Discovery Protocol (SDP) ICS capabilities for both server and client roles.
- - Roles selected: both server (`TSPC_SDP_1b_1`) and client (`TSPC_SDP_1b_2`).

### `sources/base-system/bluez/doc/qualification/sdp-pts.rst`

- Status: `OK`
- Lists SDP PTS conformance results across service attribute/search/search-attribute categories.
- - `:PTS version:` `8.5.2 Build 5`.

### `sources/base-system/bluez/doc/qualification/sm-pics.rst`

- Status: `OK`
- Defines Security Manager (LE SM) ICS capability declarations for roles, pairing, key distribution, and security features.
- - Roles selected: Central (`1_1`) and Peripheral (`1_2`).

### `sources/base-system/bluez/doc/qualification/sm-pts.rst`

- Status: `OK`
- Contains the largest qualification runbook/results set in this manifest: LE Security Manager PTS outcomes for both central and peripheral roles.
- - `:PTS version:` `8.5.4`.

### `sources/base-system/bluez/doc/qualification/spp-pics.rst`

- Status: `OK`
- This file is a Bluetooth SIG qualification checklist mapping for the Serial Port Profile (SPP), aligned to TCRL 2023-1 and ICS set `SPP.ICS.p9`. It records which SPP capability flags are declared as supported for Blue...
- - Declared profile version: `TSPC_SPP_0_2 = x` (SPP v1.2 mandatory).

### `sources/base-system/bluez/doc/qualification/spp-pts.rst`

- Status: `OK`
- This file records SPP qualification test outcomes run with Bluetooth PTS, including setup prerequisites, pass status, and minimal known-good kernel/BlueZ versions without backports.
- - PTS tool version: `8.5.2 Build 5`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
