# Group Research: group-000076-71127c303fd6

## Scope Summary
This group covers static documentation assets in `archinstall` Sphinx docs:
- One active logo binary (`logo.png`) wired in `conf.py`
- One alternate pride logo binary (`logo.pride.png`) currently unreferenced
- One custom CSS override (`style.css`) injected via template to remove content max-width

## Cross-File Integration Notes
- `conf.py` sets static asset loading and active logo (`html_static_path`, `html_logo`).
- `_templates/layout.html` ensures `style.css` is linked in page `<head>`.
- Binary assets and CSS are co-located in `_static`, matching Sphinx static asset conventions.

## Risks Across Group
- Binary assets require hash/provenance checks to detect unintended updates.
- Theme coupling (`.wy-nav-content`) may break after `sphinx_rtd_theme` upgrades.
- Alternate branding asset is unreferenced and can drift without explicit usage policy.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/docs/_static/logo.png_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/docs/_static/logo.pride.png_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/docs/_static/style.css_research.md`
