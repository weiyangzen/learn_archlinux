# Research: sources/virtualization-containers/moby/daemon/libnetwork/discoverapi/discoverapi.go

Source group: `group-032519-55b38fd5d086`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/discoverapi/discoverapi.go`

**Purpose**
- Defines the small shared API contract for libnetwork discovery events.
- Standardizes how components receive cluster membership and datapath-encryption key lifecycle notifications.

**Important symbols / configuration**
- `type Discover interface`
  - `DiscoverNew(dType DiscoveryType, data any) error`
  - `DiscoverDelete(dType DiscoveryType, data any) error`
  - Core callback surface for add/remove-style discovery events.
- `type DiscoveryType int` + constants:
  - `NodeDiscovery` (`1`): node join/leave.
  - `EncryptionKeysConfig` (`2`): initial encryption keys.
  - `EncryptionKeysUpdate` (`3`): incremental key changes.
- Payload structs:
  - `NodeDiscoveryData` (`Address`, `BindAddress`, `Self`)
  - `DriverEncryptionConfig` (`Keys [][]byte`, `Tags []uint64`)  
    - Comment notes first key is primary TX key.
  - `DriverEncryptionUpdate` (`Key/Tag`, `Primary/PrimaryTag`, `Prune/PruneTag`) for add/promote/remove key operations.

**Dependencies**
- No external imports; pure type/interface declarations.
- Uses `any` payloads, so concrete payload typing is enforced by callers/implementers rather than compiler signatures.

**Integration role**
- Acts as a boundary package between discovery/event producers and libnetwork consumers.
- Encodes expected event classes and canonical payload shapes used by higher-level networking/encryption flows.

**Risks / caveats**
- `data any` weakens compile-time safety; runtime type assertions and mismatches are a likely failure point.
- `DiscoveryType` is integer-based; unknown values are possible unless validated by handlers.
- Encryption keys/tags are raw in-memory byte slices; mishandling could increase secret exposure risk (copying/logging/lifetime).
- No schema/version marker in payload structs, so compatibility relies on synchronized producer/consumer updates.

**Study notes**
- Verify where `Discover` is implemented and how each `DiscoveryType` is type-switched.
- Check validation/error paths for malformed `data` and unknown `DiscoveryType`.
- Trace encryption key update flow to confirm key rotation semantics (primary switch + prune ordering) and secure handling.

