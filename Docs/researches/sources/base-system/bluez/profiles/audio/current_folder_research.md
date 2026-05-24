# Folder Research: sources/base-system/bluez/profiles/audio

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 37
- Recursive files: 37
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/audio/a2dp-codecs.h`

- Status: `OK`
- Defines A2DP codec constants, bit masks, vendor identifiers, helper macros, and packed codec capability payload structs used by BlueZ audio profile code when parsing/building AVDTP media codec capabilities.
- - Core codec IDs: `A2DP_CODEC_SBC`, `A2DP_CODEC_MPEG12`, `A2DP_CODEC_MPEG24`, `A2DP_CODEC_ATRAC`, `A2DP_CODEC_VENDOR`.

### `sources/base-system/bluez/profiles/audio/a2dp.c`

- Status: `OK`
- Primary BlueZ A2DP profile implementation for BR/EDR audio: manages AVDTP sessions/channels, local/remote SEP registration, endpoint negotiation (discover/select/config/open/reconfigure), stream lifecycle (resume/susp...
- - Global timing/config constants:

### `sources/base-system/bluez/profiles/audio/a2dp.h`

- Status: `OK`
- Public interface for BlueZ A2DP profile coordination: SEP registration, discovery/selection/configuration flow, stream control, and lock/state helpers used by sink/source/media modules.
- - Opaque types: `struct a2dp_sep`, `struct a2dp_setup`.

### `sources/base-system/bluez/profiles/audio/asha.c`

- Status: `OK`
- Implements BlueZ ASHA source plugin: manages per-device ASHA objects, LE L2CAP CoC transport setup, D-Bus MediaEndpoint exposure, media transport object creation, and profile registration lifecycle.
- - Constants:

### `sources/base-system/bluez/profiles/audio/asha.h`

- Status: `OK`
- Declares device-level helper API for ASHA (Audio Streaming for Hearing Aids) integration in BlueZ audio profiles.
- - Opaque handle: `struct bt_asha_device`.

### `sources/base-system/bluez/profiles/audio/avctp.c`

- Status: `OK`
- Implements AVCTP transport and AVRCP command plumbing for BlueZ: server sockets, incoming/outgoing session handling, control+browsing channel management, AV/C command dispatch, passthrough key/uinput integration, requ...
- - Timeouts/queue constants:

### `sources/base-system/bluez/profiles/audio/avctp.h`

- Status: `OK`
- Public AVCTP/AVRCP transport header for BlueZ audio stack: protocol constants, key/opcode definitions, session state model, callback types, and control/browsing request APIs.
- - L2CAP PSMs: `AVCTP_CONTROL_PSM` (23), `AVCTP_BROWSING_PSM` (27).

### `sources/base-system/bluez/profiles/audio/avdtp.c`

- Status: `OK`
- `avdtp.c` is BlueZ's full AVDTP signaling/session engine for A2DP. It owns AVDTP command/response framing, packet fragmentation/reassembly, stream endpoint lifecycle, request queuing/timeouts, and transport-channel op...
- - Protocol constants and framing:

### `sources/base-system/bluez/profiles/audio/avdtp.h`

- Status: `OK`
- `avdtp.h` is the public interface for BlueZ's AVDTP subsystem. It defines protocol constants, stream/session state types, callback contracts, and the exported API used by A2DP sink/source/control code.
- - Error/category constants:

### `sources/base-system/bluez/profiles/audio/avrcp-player.c`

- Status: `OK`
- `avrcp-player.c` is an adapter layer that bridges BlueZ local media player abstraction (`local_player`) to AVRCP target-side player registration/event APIs.
- - Core adapter struct: `struct player_link` tracks (`local_player`, `avrcp_player`, callback id).

### `sources/base-system/bluez/profiles/audio/avrcp.c`

- Status: `OK`
- `avrcp.c` is BlueZ's main AVRCP implementation for both Target (TG) and Controller (CT) roles. It handles AV/C vendor-dependent PDUs, passthrough commands, browsing PDUs, SDP records, session lifecycle, player managem...
- - Protocol constants:

### `sources/base-system/bluez/profiles/audio/avrcp.h`

- Status: `OK`
- `avrcp.h` declares the AVRCP-facing public API and protocol constants used by other BlueZ audio modules to register players, emit AVRCP events, and control volume.
- - Enumerations as macros for:

### `sources/base-system/bluez/profiles/audio/bap.c`

- Status: `OK`
- `bap.c` is the core BlueZ BAP (Basic Audio Profile) implementation for LE Audio stream lifecycle management. It handles endpoint discovery, codec capability/configuration parsing, ASE state transitions, stream setup/t...
- - Core domain objects: local/remote PACs, endpoints, streams, ASE bookkeeping, QoS metadata, and per-device BAP contexts.

### `sources/base-system/bluez/profiles/audio/bass.c`

- Status: `OK`
- `bass.c` implements BASS (Broadcast Audio Scan Service) handling for LE Audio broadcast discovery and reception orchestration. It tracks broadcast sources, scan/delegation state, subgroup selection, and synchronizatio...
- - Core objects model:

### `sources/base-system/bluez/profiles/audio/ccp.c`

- Status: `OK`
- `ccp.c` provides Call Control Profile wiring in BlueZ audio profiles. It is a smaller glue module that registers CCP-related service behavior and bridges call-control signaling into shared media/telephony abstractions.
- - Initialization/teardown entry points for CCP profile registration.

### `sources/base-system/bluez/profiles/audio/control.c`

- Status: `OK`
- `control.c` implements the audio control-plane helpers used by profile modules for connection/session control and state notifications. In classic BlueZ layout this file acts as shared control glue between profile back...
- - Control object/session structures tied to a device and transport context.

### `sources/base-system/bluez/profiles/audio/control.h`

- Status: `OK`
- `control.h` declares the public control-session API consumed by audio profile modules. It defines the interface contract implemented by `control.c`.
- - Forward declarations for control/session opaque types.

### `sources/base-system/bluez/profiles/audio/csip.c`

- Status: `OK`
- `csip.c` implements CSIP (Coordinated Set Identification Profile) support, enabling grouped-device coordination semantics (for example, coordinated earbuds/speakers) in BlueZ audio flows.
- - Set/member context structures storing SIRK-derived identity and rank/order metadata.

### `sources/base-system/bluez/profiles/audio/gmap.c`

- Status: `OK`
- `gmap.c` implements GMAP (Gaming Audio Profile) capability/role integration in BlueZ LE Audio profiles. It exposes and interprets role feature bits relevant for gaming-oriented audio scenarios (low latency, chat/media...
- - Role/feature bit parsing and publication helpers for GMAP service data.

### `sources/base-system/bluez/profiles/audio/hfp-hf.c`

- Status: `OK`
- `hfp-hf.c` implements the HFP Hands-Free (HF) side behavior in BlueZ audio profiles, handling AT command exchanges, indicator/status tracking, call control actions, and SCO audio-session coordination for classic Bluet...
- - HF session structure containing RFCOMM/SCO linkage, AG indicator cache, and call state.

### `sources/base-system/bluez/profiles/audio/mcp.c`

- Status: `OK`
- `mcp.c` implements MCP (Media Control Profile) integration, including media state discovery, control-point command execution, and notification-driven updates for LE Audio media control services.
- - MCP object model:

### `sources/base-system/bluez/profiles/audio/media.c`

- Status: `OK`
- Implements BlueZ `org.bluez.Media1` adapter interface and the core media app plumbing for external media endpoints/players. It bridges D-Bus registered endpoints to both classic A2DP (`a2dp_sep`) and LE Audio BAP PAC...
- - D-Bus interfaces/methods:

### `sources/base-system/bluez/profiles/audio/media.h`

- Status: `OK`
- Public header for the audio media core in `media.c`. Defines adapter registration APIs, endpoint query helpers, and the local-player callback/control API used by other BlueZ audio modules.
- - Adapter lifecycle:

### `sources/base-system/bluez/profiles/audio/micp.c`

- Status: `OK`
- Implements BlueZ plugin/profile support for MICP (Microphone Control Profile, MICS UUID). Manages per-device `bt_micp` objects, attach/detach events, and service-level probe/accept flow.
- - UUID constant: `MICS_UUID_STR` (`0000184D-0000-1000-8000-00805f9b34fb`).

### `sources/base-system/bluez/profiles/audio/player.c`

- Status: `OK`
- Implements `org.bluez.MediaPlayer1`, `org.bluez.MediaFolder1`, and `org.bluez.MediaItem1` objects for controller-side playback, browsing, and item metadata. Also provides completion hooks used by transport/control lay...
- - Main interfaces:

### `sources/base-system/bluez/profiles/audio/player.h`

- Status: `OK`
- Declares the controller/player API and callback contract implemented in `player.c`, including player/item/folder enums, mutation functions, and async completion entry points.
- - Enums:

### `sources/base-system/bluez/profiles/audio/sink.c`

- Status: `OK`
- Implements A2DP sink service state machine: connection/discovery/configuration, stream state transitions, and teardown for sink role.
- - State enum mapping strings: `SINK_STATE_*`.

### `sources/base-system/bluez/profiles/audio/sink.h`

- Status: `OK`
- Header for A2DP sink role control/state APIs.
- - `sink_state_t` enum (`DISCONNECTED`, `CONNECTING`, `CONNECTED`, `PLAYING`).

### `sources/base-system/bluez/profiles/audio/source.c`

- Status: `OK`
- Implements A2DP source service state machine, symmetric to sink side but for source SEP selection/streaming.
- - State enum mapping strings: `SOURCE_STATE_*`.

### `sources/base-system/bluez/profiles/audio/source.h`

- Status: `OK`
- Header for A2DP source role control/state APIs.
- - `source_state_t` enum (`DISCONNECTED`, `CONNECTING`, `CONNECTED`, `PLAYING`).

### `sources/base-system/bluez/profiles/audio/telephony.c`

- Status: `OK`
- Implements D-Bus interfaces for telephony control/state exposure in BlueZ audio (`org.bluez.Telephony1` and per-call `org.bluez.Call1`), delegating call control operations to injected callback handlers.
- - Interfaces:

### `sources/base-system/bluez/profiles/audio/telephony.h`

- Status: `OK`
- Defines telephony/call state enums, callback vtable, object structs, and lifecycle/state APIs used by telephony profile implementations.
- - Enums:

### `sources/base-system/bluez/profiles/audio/tmap.c`

- Status: `OK`
- Implements BlueZ plugin/profile support for TMAP (Telephony and Media Audio Profile), covering both adapter-side server DB setup and per-service client attach/detach.
- - UUID constant: `TMAS_UUID_STR` (`00001855-0000-1000-8000-00805f9b34fb`).

### `sources/base-system/bluez/profiles/audio/transport.c`

- Status: `OK`
- Implements BlueZ `org.bluez.MediaTransport1` objects and lifecycle for multiple audio transport families (A2DP, BAP unicast/broadcast, ASHA). It centralizes D-Bus method handling (`Acquire`, `TryAcquire`, `Release`, `...
- - Core state model:

### `sources/base-system/bluez/profiles/audio/transport.h`

- Status: `OK`
- Public header declaring the media transport API used by other BlueZ audio modules to create/manage transport objects and query/update transport-related state.
- - Opaque type: `struct media_transport`.

### `sources/base-system/bluez/profiles/audio/vcp.c`

- Status: `OK`
- Implements BlueZ Volume Control Profile (VCP) plugin integration for LE Audio, including profile registration, per-device VCP session tracking, attach/detach handling, and volume get/set bridge functions used by trans...
- - Session model:

### `sources/base-system/bluez/profiles/audio/vcp.h`

- Status: `OK`
- Declares the VCP volume bridge functions used by audio transport code, and provides compile-time fallback inline stubs when VCP support is disabled.
- - Under `#ifdef HAVE_VCP`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
