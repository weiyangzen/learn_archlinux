# dload.h Research

## Purpose
Declares download payload structure and download executor APIs.

## Important Symbols And Config
- `struct dload_payload`: URL/source fields, destination/temp paths, resume flags, signature flags, server iterators, status fields, curl handles, local file handle.
- APIs: `_alpm_dload_payload_reset`, `_alpm_download`.
- Include guard: `ALPM_DLOAD_H`.

## Dependencies
- Includes `alpm_list.h`, `alpm.h` and optional curl fields under `HAVE_LIBCURL`.

## Integration Role
- Shared transfer state contract between URL planning and download execution.

## Risks
- Mixed ownership of many pointers and handles requires strict cleanup order.

## Study Notes
- Header documents both source modes: explicit `fileurl` or composed `server + filepath`.
