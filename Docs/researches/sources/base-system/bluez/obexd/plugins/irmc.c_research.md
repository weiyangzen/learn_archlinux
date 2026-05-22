# Research: sources/base-system/bluez/obexd/plugins/irmc.c

## Purpose
Implements IrMC Sync server behavior on top of phonebook backend and synthetic resources (`devinfo`, logs, and vCard aggregates).

## Important symbols/config
- `struct irmc_session`: keeps app params, cached strings, backend request, and generated response buffer.
- `owner_vcard`: prepended synthetic owner card for IrMC compatibility.
- `irmc_open_*()` helpers map requested virtual files (`pb.vcf`, `devinfo.txt`, `info.log`, etc.) to generated content.
- `query_result()` injects `X-IRMC-LUID` derived from `UID` lines.
- Registers both service driver (`OBEX_IRMC`) and MIME driver on `IRMC_TARGET`.

## Dependencies
- `phonebook.h` backend interface for pull/get operations.
- Shared `string_read` helper.
- OBEX manager for session registration.

## Integration role
- Bridges IrMC file namespace into PBAP-like backend calls.
- Rejects all PUT requests (`irmc_chkput`), read-only profile behavior.

## Risks
- Hardcoded device identity fields (`SN`, `MANU`, `MODEL`) are placeholders.
- String-based UID rewriting assumes expected vCard formatting (`UID:` and CRLF).
- Uses asynchronous callbacks; buffer/request lifecycle must remain synchronized.

## Study notes
- Good example of protocol adaptation layer: virtual-file protocol mapped to backend contacts API.
