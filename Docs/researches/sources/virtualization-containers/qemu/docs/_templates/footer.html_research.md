# Research: sources/virtualization-containers/qemu/docs/_templates/footer.html

Source group: `group-036162-6b61e16a2439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/docs/_templates/footer.html`

**Purpose**
- Overrides Sphinx’s default footer template to add QEMU-specific footer content (version notice + GPLv2/license link) while retaining upstream footer output.

**Important symbols / configuration**
- `{% extends "!footer.html" %}`: inherits the theme/default `footer.html` (`!` means use the original template from the theme path).
- `{% block extrafooter %}`: injects custom content into the footer extension block.
- `{{ version }}`: renders the QEMU docs version passed from Sphinx config.
- `{% trans path=pathto('about/license') %} ... {% endtrans %}`: i18n-friendly block with a resolved internal link to `about/license`.
- `{{ super() }}`: appends original parent block content after custom additions.
- `<p></p>`: deliberate blank paragraph used as a spacing hack.

**Dependencies**
- Sphinx/Jinja2 templating engine.
- Sphinx i18n `trans` support.
- Existence of the `about/license` docs page.
- Availability of `version` in template context (typically from `conf.py`/Sphinx metadata).

**Integration role**
- Part of QEMU documentation theme customization under `_templates`.
- Affects footer rendering across generated docs pages during Sphinx build.

**Risks**
- Spacing hack (`<p></p>`) is brittle and may cause layout/accessibility inconsistencies.
- If `about/license` moves/renames, link breaks.
- If theme block structure changes upstream, `extrafooter` override behavior could drift.
- Missing/incorrect `version` context could render empty or wrong version text.

**Study notes**
- Verify where `version` is set in the QEMU docs Sphinx config.
- Confirm `about/license` target path exists in all build variants/locales.
- Consider replacing empty `<p>` with CSS-based spacing for cleaner markup.

