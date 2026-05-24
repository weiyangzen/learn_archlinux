# Research: sources/multimedia/gstreamer/subprojects/gst-docs/scripts/assets/css/rustdoc-in-hotdoc.css

Source group: `group-023956-c1356a5df3ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/scripts/assets/css/rustdoc-in-hotdoc.css`

### Purpose
Overrides/adjusts page layout when embedding Rustdoc output inside Hotdoc docs, mainly to align with a fixed top navbar and keep sidebar behavior usable across screen sizes.

### Important Symbols / Configuration
- `body.rustdoc { padding-top: 50px; }`
  - Offsets Rustdoc body content so it doesn’t sit under a 50px top bar.
- `:root { font-size: 16px; }`
  - Explicitly resets root font size, undoing Hotdoc global font-size changes.
- `@media (max-width: 767px) { .gst-navbar-toggle { display: block; } }`
  - Ensures navbar toggle is visible on smaller screens.
- `@media (max-width: 701px) { .sidebar { padding-top: 50px; } }`
  - Adds top offset for sidebar in small/mobile layout.
- `@media (min-width: 700px) { .sidebar { position: sticky; top: 50px; height: calc(100vh - 50px); overflow-y: auto; } }`
  - Desktop-ish layout: sticky sidebar below navbar with viewport-bounded scroll region.

### Dependencies
- Assumes specific DOM/classes exist:
  - `body.rustdoc`
  - `.gst-navbar-toggle`
  - `.sidebar`
- Coupled to a fixed navbar height of `50px` used repeatedly.
- Relies on browser support for `position: sticky` and `calc()`.

### Integration Role
Acts as a compatibility bridge stylesheet between two systems:
- Rustdoc’s generated structure/styling expectations.
- Hotdoc’s site-wide layout and typography defaults.

It is likely loaded after base styles so these overrides win in cascade order.

### Risks
- Breakpoint overlap/edge case:
  - `max-width: 701px` and `min-width: 700px` overlap at 700–701px, potentially producing mixed sidebar rules.
- Hardcoded `50px` may drift if navbar height changes elsewhere.
- Global `:root` font-size reset can affect unrelated embedded content if stylesheet scope is broad.

### Study Notes
- Candidate cleanup: centralize navbar height as a CSS custom property (e.g., `--navbar-height`).
- Revisit breakpoints for a non-overlapping boundary (e.g., `max-width: 699px` / `min-width: 700px`).
- Verify load order and selector specificity against Hotdoc defaults to ensure predictable overrides.

