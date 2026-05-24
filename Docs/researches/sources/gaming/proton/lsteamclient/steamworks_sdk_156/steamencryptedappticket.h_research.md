# Research: sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamencryptedappticket.h

Source group: `group-018161-e5a82b9dd090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steam_gameserver.h`
- **Purpose:** Thin public entry header for Steam game server bootstrap/shutdown and server-side API context initialization.
- **Important symbols/configuration:**
  - `EServerMode` controls auth/VAC/listing behavior.
  - `STEAMGAMESERVER_QUERY_PORT_SHARED` enables GameSocketShare mode.
  - `SteamGameServer_Init(...)` wraps `SteamInternal_GameServer_Init(...)`.
  - `CSteamGameServerAPIContext::Init()` wires interface pointers (`ISteamGameServer`, stats, HTTP, inventory, UGC, etc.).
- **Dependencies:** `steam_api.h`, `isteamgameserver.h`, `isteamgameserverstats.h`; relies on exported globals/functions from Steam API DLL/so.
- **Integration role:** First touchpoint for dedicated server process startup order: init -> set metadata -> `LogOn`/`LogOnAnonymous` -> callbacks.
- **Risks:**
  - Wrong `usQueryPort` handling with GameSocketShare causes server browser packet loss if app does not pump `HandleIncomingPacket/GetNextOutgoingPacket`.
  - ABI/export assumptions around inline init wrappers can break if mixed SDK versions.
- **Study notes:** Track lifecycle coupling with callback pump and thread-local memory (`SteamGameServer_ReleaseCurrentThreadMemory`).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamclientpublic.h`
- **Purpose:** Core shared Steamworks public type/enums header (results, auth/session status, ID models, packing rules, `CSteamID`, `CGameID`).
- **Important symbols/configuration:**
  - Massive `EResult` canonical error space used across nearly all APIs.
  - Auth/session enums: `EBeginAuthSessionResult`, `EAuthSessionResponse`, deny reasons.
  - Identity/account model: `EAccountType`, `CSteamID` with bitfield layout and validity checks.
  - App identity model: `CGameID` typed 64-bit composition.
  - ABI packing guards (`VALVE_CALLBACK_PACK_SMALL/LARGE`) + compile-time sentinel size asserts.
- **Dependencies:** `steamtypes.h`, `steamuniverse.h`; conditional interop with old Steam2 ID structs.
- **Integration role:** Foundational contract header consumed by most other SDK headers; correctness here determines binary/protocol compatibility.
- **Risks:**
  - Bitfield/endianness sensitive (`VALVE_BIG_ENDIAN` branches).
  - Renumbering enums would break wire/API compatibility (several “DO NOT RENUMBER” warnings).
  - Minor historical inconsistencies (e.g., `K_EResultPhoneNumberIsVOIP` capitalization) can affect codegen/tools.
- **Study notes:** Treat `CSteamID`/`CGameID` as serialization primitives; verify assumptions when porting between compilers/architectures.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamencryptedappticket.h`
- **Purpose:** C-style API for decrypting and validating encrypted app tickets from `ISteamUser`.
- **Important symbols/configuration:**
  - `k_nSteamEncryptedAppTicketSymmetricKeyLen = 32`.
  - `SteamEncryptedAppTicket_BDecryptTicket(...)` is gateway call; other accessors depend on successful decrypt.
  - Validators for app ownership, VAC ban status, ticket signature, borrowed/temporary license.
- **Dependencies:** `steam_api.h` (for `AppId_t`, `CSteamID`, export macros/types).
- **Integration role:** Offline/online trust checks for ownership/session authorization in game/backend logic.
- **Risks:**
  - Key length/key material mistakes invalidate all checks.
  - Passing undecrypted or malformed buffers to accessors yields undefined/false-negative behavior.
  - Signature verification requires correct RSA key material.
- **Study notes:** Follow strict flow: decrypt -> app match -> signature -> entitlement flags.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamhttpenums.h`
- **Purpose:** Shared HTTP method and status-code enums for Steam client/server APIs.
- **Important symbols/configuration:**
  - `EHTTPMethod` includes common verbs up to `PATCH`.
  - `EHTTPStatusCode` maps standard 1xx–5xx plus Steam-specific placeholders (`4xxUnknown=418`, `5xxUnknown=599`, `444`).
- **Dependencies:** None beyond standard preprocessing.
- **Integration role:** Normalized typed values for Steam HTTP interface calls/callbacks.
- **Risks:**
  - Consumers may assume only RFC-standard codes; this enum includes nonstandard/internal sentinel values.
  - Renumbering would break API contracts.
- **Study notes:** Keep mapping tables tolerant to unknown/custom codes.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamnetworkingfakeip.h`
- **Purpose:** Defines FakeIP UDP-port abstraction and result callback payload for SteamNetworkingSockets.
- **Important symbols/configuration:**
  - MTU guidance: `k_cbSteamNetworkingSocketsFakeUDPPortRecommendedMTU=1200`, hard max `4096`.
  - `ISteamNetworkingFakeUDPPort` methods for send/receive/cleanup.
  - `SteamNetworkingFakeIPResult_t` callback with allocation result, identity, assigned fake IP and ports.
  - Interface version string: `SteamNetworkingFakeUDPPort001`.
- **Dependencies:** `steamnetworkingtypes.h`, `steam_api_common.h`; packing macros.
- **Integration role:** Migration layer for legacy UDP-style game code onto Steam relay/identity model.
- **Risks:**
  - Using reliable send flags on fake UDP path is unsupported.
  - Startup race: `k_EResultBusy` before allocation completion.
  - Fake IP/port reuse semantics can break naïve peer-cache assumptions.
- **Study notes:** Pair with global callback config (`k_ESteamNetworkingConfig_Callback_FakeIPResult`) and identity resolution APIs.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamnetworkingtypes.h`
- **Purpose:** Primary type/configuration surface for SteamNetworkingSockets/Messages (identities, addresses, message structs, connection states, config values).
- **Important symbols/configuration:**
  - Handles: `HSteamNetConnection`, `HSteamListenSocket`, `HSteamNetPollGroup`.
  - Address/identity primitives: `SteamNetworkingIPAddr`, `SteamNetworkingIdentity`.
  - Connection lifecycle: `ESteamNetworkingConnectionState`, `ESteamNetConnectionEnd`.
  - Send flags (`k_nSteamNetworkingSend_*`) and message object `SteamNetworkingMessage_t`.
  - Extensive tuning via `ESteamNetworkingConfigValue` and `SteamNetworkingConfigValue_t`.
- **Dependencies:** `steamtypes.h`, `steamclientpublic.h`, standard C headers; packing macros from Valve ABI model.
- **Integration role:** Central contract for networking behavior, diagnostics, callbacks, and runtime tuning.
- **Risks:**
  - ABI fragility from packing/bitness mismatch.
  - Misconfigured config-scope/type causes silent behavior drift.
  - Callback timing is explicitly race-prone if handlers are installed too late.
  - `SetString` helper sets `m_eDataType` to pointer type; callers must follow API expectations carefully.
- **Study notes:** Read alongside interface headers (`isteamnetworkingsockets*`) to map these types to actual call patterns.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamps3params.h`
- **Purpose:** PS3-specific initialization/memory parameter structs for loading `steam_api_ps3.prx`.
- **Important symbols/configuration:**
  - `SteamPS3Params_t` with paths, NP service IDs, language/region, optional subsystem init flags.
  - `STEAM_PS3_CURRENT_PARAMS_VER` versioning gate.
  - `SteamPS3Memory_t` allocator hooks and single-allocation mode.
- **Dependencies:** Uses Steam integer typedefs (`uint32`) and C runtime types (`size_t`).
- **Integration role:** Platform bootstrap contract for legacy PS3 Steam runtime embedding.
- **Risks:**
  - Fixed-size char buffers require careful null-termination/bounds handling.
  - Incorrect version (`m_unVersion`) or allocator callbacks can hard-fail initialization.
- **Study notes:** Legacy/platform-specific; mostly relevant for historical compatibility, not modern PC path.

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamtypes.h`
- **Purpose:** Cross-platform foundational scalar typedefs and basic Steam-wide primitives.
- **Important symbols/configuration:**
  - Integer aliases (`uint32`, `uint64`, etc.), pointer-sized ints (`intp`, `uintp`).
  - Core IDs: `AppId_t`, `DepotId_t`, `SteamAPICall_t`, `AccountID_t`, `RTime32`.
  - Endianness/arch detection macros (`X64BITS`, `VALVE_BIG_ENDIAN`).
  - `SteamIPAddress_t` union wrapper and `ESteamIPType`.
- **Dependencies:** Compiler/platform macros; no heavy external includes.
- **Integration role:** Base ABI layer all other SDK headers assume.
- **Risks:**
  - Any divergence in typedef assumptions across compilation units breaks ABI.
  - `SteamIPAddress_t` helper methods here are placeholders returning defaults; not full utility behavior.
- **Study notes:** Validate compile environment macros early when porting (especially big-endian/console paths).

## `sources/gaming/proton/lsteamclient/steamworks_sdk_156/steamuniverse.h`
- **Purpose:** Defines Steam environment namespace enum (`EUniverse`).
- **Important symbols/configuration:** `k_EUniversePublic`, `Beta`, `Internal`, `Dev`, plus `Invalid`/`Max`.
- **Dependencies:** None.
- **Integration role:** Used in `CSteamID` and authentication/environment routing logic.
- **Risks:** Treat as stable enum space; wrong universe assignment can invalidate IDs or route to wrong backend environment.
- **Study notes:** Small but foundational; appears throughout identity/account constructors and validity checks.

