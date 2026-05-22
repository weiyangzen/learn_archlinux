# Research: sources/arch-packaging/aurweb/static/images/ajax-loader.gif

## Purpose
Binary loading-spinner image used to indicate asynchronous activity in the web UI.

## Important symbols/config
- File size: 723 bytes.
- Type: `GIF image data, version 89a, 16 x 11`.
- Header/provenance: starts with `GIF89a`; includes `NETSCAPE2.0` animation extension marker.

## Dependencies
- Browser GIF animation support.
- UI code/CSS that references this asset during in-flight AJAX actions.

## Integration role
Provides legacy-compatible animated busy indicator in `aurweb` static assets.

## Risks
- Binary asset is not easily diff-reviewable; unintended replacement can be hard to detect.
- GIF may look dated or visually inconsistent with modern UI indicators.

## Study notes
Unreadable as source vector; provenance confirmed by file signature and dimensions. Keep checksum tracking in release workflows if asset integrity matters.
