# Group Research: group-000181-2bdb739a717f

## Group Scope
This group covers the Arch/AUR navbar presentation unit under `sources/arch-packaging/aurweb/static/css/archnavbar`: one CSS stylesheet and two PNG logo binaries.

## Summary
- `archnavbar.css` defines a robust, standalone navbar style contract with strict overrides, fixed logo/menu geometry, hover styling, and RTL adjustments.
- `archlogo.png` is the default Arch navbar logo raster (`190x40`).
- `aurlogo.png` is the AUR variant logo raster (`190x44`) used by AUR-specific stylesheet/route contexts.
- Together, these files provide static branding and navigation consistency across templated navbar fragments and theme variants.

## Integration Highlights
- Markup dependencies: navbar templates rely on IDs like `#archnavbar`, `#archnavbarlogo`, and `#archnavbarlist`.
- Styling dependencies: broader CSS files (`archweb.css`, `cgit.css`, `aurweb.css`) share and override related navbar rules.
- Static asset routing dependency: AUR logo path is also surfaced by router code for feed branding.

## Key Risks Across Group
- High specificity (`!important`) makes future customization harder.
- Fixed dimensions/padding can be brittle with localization and responsive behavior.
- Cross-file duplication of navbar rules can drift over time.
- Raster assets introduce scaling constraints and require path stability.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/static/css/archnavbar/archlogo.png_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/static/css/archnavbar/archnavbar.css_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/static/css/archnavbar/aurlogo.png_research.md`
