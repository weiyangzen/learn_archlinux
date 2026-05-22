# Research: sources/arch-packaging/aurweb/static/css/archnavbar/archnavbar.css

## Purpose
Defines a self-contained “Arch global navbar” skin with aggressive specificity (`!important`) to resist host stylesheet interference.

## Important Symbols and Config
- Root container: `#archnavbar`
  - Sets min-height, dark background (`#333`), and Arch-blue bottom border (`#08c`).
- Logo region: `#archnavbarlogo`
  - Uses `background: url('archlogo.png') no-repeat`.
  - Off-screen text hiding for `h1`/`p` via `text-indent: -9999px` preserves semantic text while replacing visual content.
- Click target sizing: `#archnavbarlogo a` fixed to `190x40`.
- Menu layout:
  - `#archnavbar ul` reset list styles and zero font-size baseline.
  - `#archnavbar ul li` inline-block items, `14px` sans-serif text.
  - RTL support with `[dir="rtl"]` overrides for list alignment and padding direction.
- Link styling:
  - Base gray links (`#999`) with bold weight.
  - Hover transition to white + underline.

## Dependencies
- Static image dependency: `archlogo.png` in same directory.
- HTML structure dependency: expects IDs/classes from navbar templates (`#archnavbar`, `#archnavbarlogo`, `#archnavbarlist`).
- Coexists with higher-level stylesheets (`archweb.css`, `cgit.css`, `aurweb.css`) that may override or specialize behavior.

## Integration Role
- Acts as reusable standalone navbar stylesheet for contexts where a minimal, predictable Arch navbar is required.
- Bridges semantic navbar markup and final branded rendering across AUR web UI fragments.

## Risks
- Heavy `!important` usage complicates downstream customization and can force escalating specificity wars.
- `text-indent: -9999px` is legacy visually-hidden technique; can have edge behavior in unusual zoom/overflow contexts.
- Fixed spacing/size values can be brittle with localization or menu item growth.

## Study Notes
- This file mirrors patterns seen in `archweb.css` navbar section, suggesting shared lineage.
- Presence of `[dir="rtl"]` indicates deliberate internationalization support at layout layer.
