# Research: sources/input/libinput/doc/api/style/libinputdoxygen.css

Source group: `group-022654-66cb3e7b1d44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libinput/doc/api/style/LICENSE`

- **Purpose**: Declares third-party license terms for the Doxygen HTML styling assets only; explicitly excludes `libinput` core code from these terms.
- **Important symbols/config**:
  - Points to upstream sources:
    - Apache-licensed `doxygen-bootstrapped`
    - MIT-licensed Bootswatch Paper `bootstrap.css`
  - Includes full Apache 2.0 text and MIT text.
- **Dependencies**: Legal dependency on bundled/reused style assets from upstream projects.
- **Integration role**: Compliance artifact for doc theme distribution; should travel with generated/bundled style files.
- **Risks**:
  - If style assets are modified or replaced, attribution and notice obligations may change.
  - Missing this file in redistributed docs could create license non-compliance.
- **Study notes**: Treat as documentation-theme licensing boundary file, not project-wide licensing.

## FILE: `sources/input/libinput/doc/api/style/bootstrap.css`

- **Purpose**: Main CSS foundation for generated API docs UI; Bootstrap 3.3.5 + Bootswatch theme styling.
- **Important symbols/config**:
  - `@import` Google Roboto font.
  - Full Bootstrap component classes (`.container`, grid `.col-*`, `.navbar`, `.btn`, `.form-control`, `.panel`, `.table`, etc.).
  - `@font-face` for Glyphicons (`../fonts/glyphicons-halflings-*`).
  - Media queries for responsive behavior (`xs/sm/md/lg`) and print rules.
  - Theme overrides near end (material-like form controls, button ripple-ish gradients, flatter nav/tab styling).
- **Dependencies**:
  - External font CDN (`fonts.googleapis.com`).
  - Local glyphicons font files in `../fonts/`.
  - Paired with Bootstrap JS behavior in header template.
- **Integration role**: Baseline visual/layout system consumed by Doxygen HTML plus local custom CSS overrides.
- **Risks**:
  - Legacy Bootstrap 3 stack (older semantics/accessibility patterns).
  - External font import can fail offline or under strict CSP.
  - Large global stylesheet can conflict with Doxygen-native classes and future custom overrides.
- **Study notes**: Read as “vendor base theme”; local files (`customdoxygen.css`, `libinputdoxygen.css`) are where project-specific intent appears.

## FILE: `sources/input/libinput/doc/api/style/customdoxygen.css`

- **Purpose**: Project-specific visual fixes on top of Bootstrap/Doxygen, including sticky footer and code-rendering tweaks.
- **Important symbols/config**:
  - Header/nav tweaks: lighter heading weight, nav row borders, `.adjust-right`, `.navbar` border reset.
  - Sticky footer structure: `#wrap`, `#footer`, `.footer-row`, responsive footer alignment.
  - Doxygen code styles:
    - Link classes (`a.code`, `a.line`, `a.codeRef`)
    - Code blocks (`pre.fragment`, `div.fragment`, `div.line`, `.glow`)
    - Line numbers (`span.lineno`)
    - Syntax token colors (`.keyword`, `.comment`, `.stringliteral`, etc.).
- **Dependencies**:
  - Requires matching HTML IDs/classes emitted by Doxygen templates.
  - Assumes Bootstrap container/grid classes for footer layout.
- **Integration role**: Fine-grained doxygen-centric customization layer for readability and branded doc presentation.
- **Risks**:
  - Uses older/nonstandard wrapping hints (`text-wrap: unrestricted`, legacy `white-space` variants).
  - Hardcoded dimensions/offsets (e.g., line-number indent) can break with different fonts/layout.
- **Study notes**: This file is the clearest source for code listing UX behavior in generated docs.

## FILE: `sources/input/libinput/doc/api/style/footer.html`

- **Purpose**: Doxygen footer template fragment for generated pages.
- **Important symbols/config**:
  - Doxygen template tokens: `$navpath`, `$generatedby`, `$doxygenversion`, `$relpath`.
  - Conditional template blocks:
    - `<!--BEGIN GENERATE_TREEVIEW--> ... <!--END GENERATE_TREEVIEW-->`
    - `<!--BEGIN !GENERATE_TREEVIEW--> ... <!--END !GENERATE_TREEVIEW-->`
- **Dependencies**:
  - Doxygen template engine substitution.
  - `doxygen.png` asset via `$relpath`.
- **Integration role**: Closes wrapper markup opened in header and emits nav-path/footer metadata depending on treeview mode.
- **Risks**:
  - Tag-balance is tightly coupled with `header.html`; mismatches cause broken page structure.
- **Study notes**: Treat together with `header.html` as one structural pair.

## FILE: `sources/input/libinput/doc/api/style/header.html`

- **Purpose**: Doxygen header template setting page skeleton, scripts/styles, and top navigation wrapper.
- **Important symbols/config**:
  - XHTML doctype + viewport/meta tags.
  - Doxygen placeholders: `$doxygenversion`, `$projectname`, `$title`, `$treeview`, `$search`, `$mathjax`, `$stylesheet`, `$extrastylesheet`.
  - External JS:
    - jQuery 2.1.1 CDN
    - Bootstrap 3.3.1 JS CDN
    - local `doxy-boot.js`
  - Bootstrap navbar with project name/number.
  - Opens multiple nested wrapper `<div>` elements expected to close in footer.
- **Dependencies**:
  - Remote CDNs for jQuery/Bootstrap JS.
  - Local generated Doxygen scripts (`dynsections.js`) and optional tree/search/math assets.
- **Integration role**: Entry template controlling global doc page framing and runtime behavior.
- **Risks**:
  - External CDN reliance (offline/CSP breakage).
  - Very old jQuery/Bootstrap versions.
  - Structural fragility due to split open/close tags across header/footer templates.
- **Study notes**: Key place to modernize if moving docs to self-hosted assets or newer frontend stack.

## FILE: `sources/input/libinput/doc/api/style/libinputdoxygen.css`

- **Purpose**: Additional libinput-specific Doxygen styling overrides (beyond generic custom theme).
- **Important symbols/config**:
  - Imports `Roboto Mono` for specific table fields.
  - Tweaks Doxygen semantic blocks: `.memtitle`, `.memproto`, `.headertitle`, `.fieldtable th`, `.mdesc*`, `.memItem*`, `.navpath ul`.
  - Heading and title presentation (`h1`, `h2`, `.title`, `.title .ingroups`).
  - Menu behavior/customization (`.sm-dox`, `#main-nav`, hide submenu `#main-menu li ul`).
  - Link color and parameter spacing (`a`, `.paramname`, `dd`).
- **Dependencies**:
  - Doxygen-generated class names/structure.
  - External Google font import.
- **Integration role**: Final project branding/readability pass for API reference internals (member tables, nav path, headings).
- **Risks**:
  - Some duplicate declarations (e.g., repeated `font-size` in `h1/h2`) make intent ambiguous.
  - Hardcoded submenu hiding may reduce discoverability if menu behavior changes.
- **Study notes**: This is the “libinput identity” layer; adjust here before touching vendor `bootstrap.css`.

