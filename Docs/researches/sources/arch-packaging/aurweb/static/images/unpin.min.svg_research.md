# Research: sources/arch-packaging/aurweb/static/images/unpin.min.svg

## Purpose
Minified "unpin" icon, combining pin base with diagonal strike overlay.

## Important symbols/config
- 8x8 SVG with two paths.
- First path mirrors pin geometry; second path draws slash (`m6.4 0l1 1-6.4 6.8-1-1z`).
- Both paths use `fill:#3366aa`.

## Dependencies
- UI state toggles using pin/unpin visual pairing.
- Browser support for layered path rendering.

## Integration role
Conveys removal/deactivation of pinned status in compact control surfaces.

## Risks
- Diagonal slash may be visually cramped at 8x8, risking ambiguity.
- Minified formatting hinders manual shape adjustments.

## Study notes
Check legibility at actual rendered scale; counterpart readable file is `unpin.svg`.
