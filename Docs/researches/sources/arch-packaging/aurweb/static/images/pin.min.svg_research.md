# Research: sources/arch-packaging/aurweb/static/images/pin.min.svg

## Purpose
Minified pin icon signaling a pin/favorite/sticky state control.

## Important symbols/config
- 8x8 SVG with single path and `fill:#3366aa`.
- Root attributes: `width="8"`, `height="8"`, `viewBox="0 0 8 8"`.
- Geometry includes vertical stem and top cap consistent with map-pin metaphor.

## Dependencies
- Browser SVG support.
- UI state logic that chooses pin/unpin icon variants.

## Integration role
Low-overhead icon for interactive state toggles in `aurweb` views.

## Risks
- Minified one-line structure is less maintainable by humans.
- Color hardcoding can limit accessibility/theme contrast adjustments.

## Study notes
Path content matches non-minified `pin.svg`; maintain both in sync when modifying icon semantics.
