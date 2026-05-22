# Research: sources/base-system/bluez/src/sdpd-service.c

## Purpose
Implements SDP server service-record lifecycle utilities, built-in record registration (server/public browse/device ID/MPS), database timestamp updates, and local register/update/remove request handlers.

## Important symbols/config
- DB timestamp support: `sdp_get_time`, `set_fixed_db_timestamp`, `update_db_timestamp`.
- Built-in record setup: `register_public_browse_group`, `register_server_service`, `register_device_id`, `register_mps`.
- MPS feature masks: extensive `MPSD_*`, `MPMD_*`, dependency bitsets and `mps_*_features()` calculators.
- Server APIs: `add_record_to_server`, `remove_record_from_server`.
- Request handlers: `service_register_req`, `service_update_req`, `service_remove_req`.
- Parser helper for service PDUs: `extract_pdu_server`.

## Dependencies
- Service DB functions from `sdpd-database.c`.
- SDP record APIs and helpers.

## Integration role
Provides policy-heavy record management above raw DB layer, including feature derivation from currently registered classes.

## Risks
- `extract_pdu_server` mutates/creates records from raw client payloads; malformed data paths are sensitive.
- MPS scenario masks are specification-dense; changes require careful profile-role mapping verification.

## Study notes
- Timestamp attr (`SDP_ATTR_SVCDB_STATE`) is central for client cache invalidation behavior.
- `add_record_to_server` ensures root browse group fallback when missing.
