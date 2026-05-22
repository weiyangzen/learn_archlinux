# Research: sources/base-system/bluez/obexd/plugins/opp.c

## Purpose
Implements OBEX Object Push Profile (OPP) server for inbound object transfer and simple outbound vCard retrieval.

## Important symbols/config
- `opp_chkput()`: authorization flow, filename validation, stream start, transfer signaling.
- Authorization path uses `manager_request_authorization()` unless auto-accept is enabled.
- `opp_get()`: supports only `text/x-vcard` and serves `<root>/vcard.vcf` when GET has no name.
- Lifecycle hooks emit transfer progress/completion via manager.

## Dependencies
- Manager API for session/transfer registration and user authorization callbacks.
- Filesystem helper `is_filename` and OBEX stream APIs.

## Integration role
- Registers service `OBEX_OPP`; commonly the simplest OBEX service endpoint.

## Risks
- GET path uses hardcoded `/vcard.vcf` under root; missing file returns `-ENOENT`.
- PUT delete semantics unsupported (`OBJECT_SIZE_DELETE` -> `-ENOSYS`).

## Study notes
- Good reference for authorization-gated receive flow in OBEX services.
