# Research: sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser006.cpp

Source group: `group-017970-15bd2a3c4de3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser005.cpp`
- **Purpose:** Auto-generated thunk layer from Proton/Wine call boundary into `u_ISteamUser_SteamUser005` methods.
- **Important symbols/config:** `NTSTATUS ISteamUser_SteamUser005_*`, paired `wow64_*` wrappers under `__x86_64__ || __aarch64__`, `params` structs, `params->u_iface` cast to interface pointer.
- **Dependencies:** `unix_private.h` (param/iface type defs + helper declarations); underlying Steam user v005 implementation.
- **Integration role:** Very broad legacy surface (logon state, VAC, registry, guest pass flows, Steam2 ticket/network info, account/language/usage). Acts as ABI bridge, not business logic.
- **Risks:** No defensive checks for null/invalid pointers; wrappers always return `0` NTSTATUS, so transport-level success is decoupled from API-level failures; many string/buffer pointers forwarded directly.
- **Study notes:** This version is a superset baseline for older SteamUser behavior and useful for tracking removed APIs in later versions.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser006.cpp`
- **Purpose:** Same thunk pattern for SteamUser006 with a reduced API set.
- **Important symbols/config:** Logon/logoff present; registry read/write APIs retained; `InitiateGameConnection` includes `gameID`.
- **Dependencies:** Same generated param structs + `u_ISteamUser_SteamUser006`.
- **Integration role:** Transitional interface: core identity/session + registry + game connection + usage tracking.
- **Risks:** Same marshalling fragility and no pointer validation; API contraction can break assumptions if caller expects v005-era methods.
- **Study notes:** Compare against v005 to see first major pruning of legacy/community/account-management calls.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser007.cpp`
- **Purpose:** v007 thunk set with further API evolution.
- **Important symbols/config:** `InitiateGameConnection` gains Steam2 encryption key buffer args; adds `RefreshSteam2Login`.
- **Dependencies:** `u_ISteamUser_SteamUser007` signature-specific params.
- **Integration role:** Maintains core auth/connection + registry + usage with updated game-connection handshake shape.
- **Risks:** Signature drift across versions increases ABI mismatch risk if wrong interface version is bound.
- **Study notes:** Key inflection point where connection setup explicitly carries Steam2 key material.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser008.cpp`
- **Purpose:** v008 wrappers with a smaller surface.
- **Important symbols/config:** LogOn/LogOff and registry APIs removed; keeps `RefreshSteam2Login`; retains extended `InitiateGameConnection` signature with key buffer.
- **Dependencies:** Standard generated wrapper types for v008.
- **Integration role:** Slimmed user interface focused on identity, connection, usage, Steam2 refresh.
- **Risks:** Feature removal means older clients relying on registry/logon calls must stay on earlier interface bindings.
- **Study notes:** Good checkpoint for identifying what became core vs legacy.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser009.cpp`
- **Purpose:** v009 thunk layer.
- **Important symbols/config:** `InitiateGameConnection` renamed-style params (`pAuthBlob`, `steamIDGameServer`) and includes `gameID`; no Steam2 key buffer here.
- **Dependencies:** v009 param schema and iface type.
- **Integration role:** Continues streamlined auth/connection path with revised naming/shape.
- **Risks:** Subtle semantic changes hidden behind same thunk style; easy to mis-map buffers/IDs in cross-version glue.
- **Study notes:** Start of “auth blob” naming that continues in later versions.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser010.cpp`
- **Purpose:** v010 wrappers.
- **Important symbols/config:** `InitiateGameConnection` drops `gameID` argument compared with v009.
- **Dependencies:** v010-specific param structs.
- **Integration role:** Core user/session + connection + usage only.
- **Risks:** Callers reusing v009 argument layout would mis-marshal and corrupt call ABI.
- **Study notes:** Small but high-impact signature change; worth validating dispatch tables/version negotiation.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser011.cpp`
- **Purpose:** v011 wrappers re-expanding functionality.
- **Important symbols/config:** Adds `GetUserDataFolder` plus `steamclient_unix_path_to_dos_path` conversion; voice capture (`Start/StopVoiceRecording`, `GetCompressedVoice`, `DecompressVoice`).
- **Dependencies:** Path-conversion helper from `unix_private.h`; voice/auth structs in generated headers.
- **Integration role:** Bridges filesystem-path normalization and early voice APIs from Unix host semantics to Windows-style expectations.
- **Risks:** In-place path conversion and caller-provided buffer sizing are sensitive; voice buffers are raw pointer passthrough.
- **Study notes:** First version in this set with explicit Unix->DOS path adaptation.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser012.cpp`
- **Purpose:** v012 thunk layer extending v011.
- **Important symbols/config:** Adds auth ticket/session APIs (`GetAuthSessionTicket`, `Begin/EndAuthSession`, `CancelAuthTicket`) and `UserHasLicenseForApp`.
- **Dependencies:** Underlying auth/session implementation in `u_ISteamUser_SteamUser012`.
- **Integration role:** Central bridge for multiplayer auth/session lifecycle and license checks.
- **Risks:** Incorrect ticket buffer handling or session lifecycle ordering will fail at higher layers with little wrapper-level diagnostics.
- **Study notes:** Marks transition to modern Steam auth primitives while keeping older voice model.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser013.cpp`
- **Purpose:** v013 wrappers.
- **Important symbols/config:** Voice API shifts to `GetAvailableVoice` + `GetVoice` (compressed/uncompressed toggles) replacing `GetCompressedVoice`.
- **Dependencies:** Same auth/license/path features as v012 plus updated voice signatures.
- **Integration role:** Adapts revised voice API contract while preserving auth/license bridging.
- **Risks:** More complex voice parameter matrix (dual buffers/modes) increases caller misuse risk.
- **Study notes:** Important compatibility point for voice pipeline refactors.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser014.cpp`
- **Purpose:** v014 wrappers adding network/account security features.
- **Important symbols/config:** Adds `BIsBehindNAT`, `AdvertiseGame`, encrypted ticket flow (`RequestEncryptedAppTicket`, `GetEncryptedAppTicket`).
- **Dependencies:** NAT/advertising/ticket functionality in underlying SteamUser014 iface.
- **Integration role:** Extends bridge to server discoverability and encrypted app auth material.
- **Risks:** Network identity fields (IP/port/server ID) are passed through blindly; encrypted ticket buffer limits are caller-critical.
- **Study notes:** First version here with NAT/advertise and encrypted app ticket endpoints.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser015.cpp`
- **Purpose:** v015 wrappers with voice refinements.
- **Important symbols/config:** `DecompressVoice` gains `nDesiredSampleRate`; adds `GetVoiceOptimalSampleRate`.
- **Dependencies:** Same core/auth/NAT/encrypted-ticket set as v014.
- **Integration role:** Better voice output control for downstream audio pipeline compatibility.
- **Risks:** Sample-rate mismatch or buffer-size miscalculation can cause degraded audio or truncation.
- **Study notes:** Voice API becoming more explicit about output-rate negotiation.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser016.cpp`
- **Purpose:** v016 wrappers with further voice signature evolution.
- **Important symbols/config:** `GetAvailableVoice` and `GetVoice` now include desired uncompressed sample-rate params directly.
- **Dependencies:** v016 interface/param schema.
- **Integration role:** Consolidates voice capability query + retrieval around caller-selected sample rate.
- **Risks:** Cross-version confusion with v015/v019 signatures is likely if dispatch/version binding is wrong.
- **Study notes:** Good candidate for careful ABI diffing in generated param structs.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser017.cpp`
- **Purpose:** v017 wrappers.
- **Important symbols/config:** Adds progression APIs `GetGameBadgeLevel` and `GetPlayerSteamLevel` on top of v016 set.
- **Dependencies:** Underlying community/profile-level APIs in SteamUser017 implementation.
- **Integration role:** Extends bridge from auth/voice/network into player progression metadata.
- **Risks:** Mostly ABI/versioning risk; wrappers still no validation/error mapping beyond direct return propagation.
- **Study notes:** First appearance of badge/level queries in this sequence.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser018.cpp`
- **Purpose:** v018 wrappers.
- **Important symbols/config:** Adds `RequestStoreAuthURL(pchRedirectURL)` to v017 feature set.
- **Dependencies:** Store auth URL generation in underlying Steam API.
- **Integration role:** Enables web/store auth handoff through same thunk transport.
- **Risks:** Redirect URL pointer/string handling is unchecked in wrapper; misuse can surface as downstream API failure.
- **Study notes:** Bridges in-browser/store auth workflows into client runtime.

## `sources/gaming/proton/lsteamclient/cppISteamUser_SteamUser019.cpp`
- **Purpose:** v019 wrappers with security/account-state additions.
- **Important symbols/config:** Adds phone/2FA status calls (`BIsPhoneVerified`, `BIsTwoFactorEnabled`, `BIsPhoneIdentifying`, `BIsPhoneRequiringVerification`); marks some voice args as `_Deprecated`.
- **Dependencies:** Latest iface type in this batch (`u_ISteamUser_SteamUser019`) and expanded param structs.
- **Integration role:** Continues full modern bridge: auth, voice, NAT, encrypted ticket, store auth URL, profile level, and account security state.
- **Risks:** Deprecated voice parameters indicate transitional ABI; callers may assume obsolete uncompressed-path behavior.
- **Study notes:** End of this manifest’s evolution arc; useful anchor for current-compatible behavior and deprecation mapping.

