# File Research: sources/base-system/bluez/doc/org.bluez.obex.Image.rst

## Purpose
Experimental `org.bluez.obex.Image1` API for BIP-like image retrieval, variants, and thumbnails.

## Important Symbols / Config
- Methods: `Get(targetfile, handle, description)`, `Properties(handle)`, `GetThumbnail(targetfile, handle)`.
- Description model includes type (`native`/`variant`), encoding, pixel geometry, size, transform options.
- `Get` can request native image by passing empty description dict.

## Dependencies
- Requires OBEX image-capable session.
- Transfer completion tracked via OBEX transfer interface.

## Integration Role
Provides negotiated image rendition retrieval rather than raw file-only transfer.

## Risks
- Experimental marker indicates evolving API surface.
- Transformation values must match per-image advertised capabilities.

## Study Notes
- Parse `Properties` first; use returned descriptor entries to construct valid `Get` requests.
