# Research: sources/graphics/wayland/doc/publican/html/css/meson.build

Source group: `group-022256-eaa9d84260d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/doc/publican/html/css/common.css`

- **Purpose**
  - Primary stylesheet for Publican-generated Wayland HTML docs; defines global typography, layout, TOC/navigation behavior, content components (tables, admonitions, code blocks), print/PDF tweaks, and legacy browser compatibility.
- **Important Symbols / Configuration**
  - Global baseline: `* { widows/orphans }`, `body` font stack, `max-width: 770px`.
  - Rendering modes via body classes: `.desktop`, `.pdf`, `.toc_embeded`, `.notoc`, `.results`, `.reports`.
  - Content structure selectors suggest DocBook/Publican HTML output: `.book`, `.chapter`, `.section`, `.qandaset`, `.revhistory`, `.titlepage`, `.docnav`.
  - Extensive print/pagination controls: many `page-break-*` rules, PDF-specific overrides (`body.pdf pre` etc.).
  - Legacy compatibility: vendor-prefixed gradients/radius/shadows and old `white-space` variants.
- **Dependencies**
  - Depends on generated HTML class/id conventions from Publican/DocBook transforms.
  - Uses no external assets in this file; behavior is purely selector-driven.
- **Integration Role**
  - Acts as the base theme consumed by `default.css` (`@import`), then installed by Meson into the documentation output CSS directory.
- **Risks**
  - Highly coupled to exact HTML structure (`> div > div > div > h2.title` style selectors); transformer output changes can silently break styling.
  - Uses deprecated/legacy properties and very broad selectors (`*`, many global `div/p/li` rules), increasing override conflicts.
  - Mixed screen/print concerns in one file can cause hard-to-debug regressions across targets.
- **Study Notes**
  - If modernizing, map selectors to current generated DOM first, then split into layered files (`base/layout/components/print`).
  - Audit class names used by current generator to remove dead legacy rules safely.
  - Treat `.docnav`, `.toc`, admonition/table/code styles as core “contract” areas for regression testing.

### `sources/graphics/wayland/doc/publican/html/css/default.css`

- **Purpose**
  - Thin entrypoint stylesheet aggregating theme layers.
- **Important Symbols / Configuration**
  - `@import` chain order:
    1. `common.css`
    2. `overrides.css`
    3. `lang.css`
  - Order implies later files are intended to override base styles and apply language-specific adjustments.
- **Dependencies**
  - Requires `common.css`, `overrides.css`, and `lang.css` to exist in the same CSS directory at runtime.
- **Integration Role**
  - Likely the single stylesheet linked by HTML pages; delegates actual styling to imported files.
- **Risks**
  - `@import` can delay style loading versus direct `<link>` tags (render-path performance risk).
  - In this work item, only `common.css`/`default.css` are shown installed by Meson; missing install of `overrides.css` and `lang.css` would break imports if not handled elsewhere.
- **Study Notes**
  - Verify packaging/install path includes all imported CSS files.
  - Consider replacing `@import` with build-time concatenation or multiple `<link>` tags for better load behavior.

### `sources/graphics/wayland/doc/publican/html/css/meson.build`

- **Purpose**
  - Meson rule that copies CSS assets into installed Publican HTML documentation tree.
- **Important Symbols / Configuration**
  - Iterates over `files(['common.css', 'default.css'])`.
  - Uses `fs.copyfile(..., install: true, install_dir: publican_install_prefix + '/html/css')`.
  - Appends outputs to `publican_inputs`.
- **Dependencies**
  - Meson `fs` module and project variable `publican_install_prefix`.
  - Assumes `publican_inputs` is defined/consumed by higher-level build logic.
- **Integration Role**
  - Build/install bridge from source CSS to final docs artifact directory.
- **Risks**
  - Potential incomplete install set: `default.css` imports `overrides.css` and `lang.css`, but they are not copied here.
  - If `publican_install_prefix` changes semantics, docs runtime paths can break.
- **Study Notes**
  - Confirm whether `overrides.css`/`lang.css` are installed in another Meson file; if not, this is a packaging bug candidate.
  - Track where `publican_inputs` is later used to ensure install artifacts are part of the final doc target.

