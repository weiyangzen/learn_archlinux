## `sources/virtualization-containers/libvirt/src/remote/remote_driver.c` (chunk `60db179cb2ed-00002-of-00002`)

**Purpose**
- This chunk is the tail of libvirt’s remote client driver: it implements a few newer domain RPC wrappers, object marshal/unmarshal helpers, and the final driver vtable registration wiring.
- It bridges public libvirt driver callbacks to RPC procedures (`REMOTE_PROC_*`) and then registers those callback tables into libvirt core (`remoteRegister`).

**Important symbols and configuration**
- RPC wrapper functions:
  - `remoteDomainGetGuestInfo`
  - `remoteDomainAuthorizedSSHKeysGet` / `remoteDomainAuthorizedSSHKeysSet`
  - `remoteDomainGetMessages`
  - `remoteDomainFDAssociate` (uses `callFull` for FD passing)
- Bound checks and protocol limits:
  - `REMOTE_DOMAIN_GUEST_INFO_PARAMS_MAX`
  - `REMOTE_DOMAIN_AUTHORIZED_SSH_KEYS_MAX`
  - `REMOTE_DOMAIN_MESSAGES_MAX`
- Serialization/deserialization path:
  - `virTypedParamsDeserialize(...)`
  - `xdr_remote_*` encoders/decoders
- Object conversion helpers:
  - `get_nonnull_*` converts on-wire structs to `vir*Ptr` objects (`virGetDomain`, `virGetNetwork`, etc.)
  - `make_nonnull_*` converts local objects to on-wire non-null structs (copying names/UUIDs, IDs)
- Driver tables:
  - `virHypervisorDriver hypervisor_driver` (large callback map with version comments)
  - `virNetworkDriver`, `virInterfaceDriver`, `virStorageDriver`, `virSecretDriver`, `virNodeDeviceDriver`, `virNWFilterDriver`
  - `virConnectDriver connect_driver` aggregates subsystem drivers
  - `virStateDriver state_driver`
- Registration entrypoint:
  - `int remoteRegister(void)` calls `virRegisterConnectDriver` and `virRegisterStateDriver`

**Dependencies**
- Internal RPC transport helpers: `call`, `callFull`, `remoteDriverLock`.
- libvirt object APIs: `virGetDomain`, `virGetNetworkPort`, `virObjectUnref`, etc.
- GLib utilities/macros: `g_auto`, `g_new0`, `g_steal_pointer`.
- XDR-generated protocol structs and proc IDs (`remote_*_args/ret`, `xdr_remote_*`).

**Integration role**
- This code is the binding layer that makes the remote transport appear as a full-featured libvirt driver.
- The large callback tables are effectively the feature surface contract: if a callback is present here, remote clients can route that API over RPC (subject to server support/version compatibility).

**Risks and edge cases**
- Limit enforcement mismatch risk if client/server constants diverge (`*_MAX` checks may reject or truncate unexpected data).
- Ownership correctness is critical in `g_steal_pointer` loops; mistakes could leak or double-free returned arrays.
- `make_nonnull_*` mostly passes pointer fields through; safe only if call path serializes immediately and doesn’t outlive source objects.
- Lock scope (`remoteDriverLock`) must remain consistent around RPC calls to avoid races in shared connection-private state.
- Version-commented callback table is maintenance-sensitive; missing/incorrect mapping can silently break API availability.

**Study notes**
- Read this chunk together with earlier `remote_driver.c` portions defining `call/callFull`, error policy, and event handling to understand full control flow.
- Cross-check corresponding protocol definitions (`remote_protocol.x` / generated headers) for each `REMOTE_PROC_*` used here.
- For compatibility analysis, treat version comments in driver tables as a timeline of remote API exposure.
