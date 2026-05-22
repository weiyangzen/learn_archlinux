# Research: sources/arch-packaging/archinstall/docs/_templates/layout.html

## Purpose
This file is a Sphinx theme template extension that injects one custom stylesheet into the HTML `<head>` for archinstall documentation pages.

## Important Symbols / Config
- `{% extends "!layout.html" %}`: Extends the active theme's base `layout.html` (the `!` tells Sphinx/Jinja to use the theme template, not a local one with the same name).
- `{% block extrahead %} ... {% endblock %}`: Overrides/adds to the head-injection block used by Sphinx themes.
- `pathto("_static/style.css", True)`: Resolves the absolute docs-relative URL to the custom CSS asset.
- `<link ... rel="stylesheet" type="text/css">`: Declares the stylesheet inclusion.

## Dependencies
- Sphinx templating system (Jinja2 syntax and block inheritance).
- Theme-provided `layout.html` and `extrahead` block contract.
- Presence of `_static/style.css` in docs static assets.

## Integration Role
- Acts as a minimal customization layer between archinstall docs content and the selected Sphinx theme.
- Ensures project-specific styling is globally applied to generated documentation pages without modifying upstream theme files.

## Risks / Caveats
- If the active theme changes or removes the `extrahead` block, this injection may stop working silently.
- If `_static/style.css` is renamed/moved/not copied, the generated `<link>` will reference a missing asset.
- No version pinning or conditional logic is present; behavior relies entirely on Sphinx/theme compatibility.

## Study Notes
- This is intentionally tiny and maintainable: one responsibility (CSS injection), no logic branching.
- Good pattern for keeping docs branding/style changes separate from theme internals.
