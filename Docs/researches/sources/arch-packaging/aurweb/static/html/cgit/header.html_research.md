# Research: sources/arch-packaging/aurweb/static/html/cgit/header.html

## Purpose
Static cgit header/navigation fragment for aurweb. It builds the Arch-branded top navbar and quick links to core Arch Linux properties.

## Important Symbols / Config
- `div#archnavbar.anb-aur`: root navbar wrapper with AUR context class.
- `div#archnavbarlogo > h1 > a`: brand/title link back to `/` (AUR main page).
- `ul#archnavbarlist`: nav list container.
- Per-item IDs for styling/active states:
  - `#anb-home`, `#anb-packages`, `#anb-forums`, `#anb-wiki`, `#anb-gitlab`, `#anb-security`, `#anb-aur`, `#anb-download`.
- External link targets are absolute `https://...archlinux.org`/`bbs.archlinux.org` URLs; AUR link is local `/`.
- `title` attributes provide descriptive tooltip/accessibility hints.

## Dependencies
- Depends on site CSS/legacy navbar styles keyed by `archnavbar*` IDs and `anb-*` classes.
- Depends on aurweb template include mechanism placing this block near top of cgit pages.
- External dependency on availability of linked Arch web properties.

## Integration Role
- Establishes consistent global navigation context inside cgit pages embedded in aurweb.
- Signals current section (`anb-aur`) while preserving cross-site discoverability.

## Risks
- Hard-coded external URLs can drift if site structure/domains change.
- ID/class naming appears convention-driven; accidental rename would break styling/active state behavior.
- Static markup has no i18n hooks, so localization would require template-level changes.

## Study Notes
- Pure static HTML (1141 bytes), no scripts or templating variables in this fragment.
- Designed as reusable partial with strong coupling to existing Arch navbar CSS conventions.
