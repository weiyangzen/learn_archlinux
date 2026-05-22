# Research: `package_metadata.html`

## Purpose
Displays dependency graph surfaces for a package: dependencies, reverse dependencies, and source file links, with truncation controls and virtual provider annotations.

## Important Symbols / Config
- Counts/limits: `dependencies_count`, `required_by_count`, `max_listing`, flags `all_deps`, `all_reqs`.
- Resolution sets/maps: `aur_packages`, `official_packages`, `dependency_providers`.
- Dependency formatting helpers: `dep_extra`, `dep_extra_desc`, `provides_markup`, `pkgname_link`, `package_link`.
- “Show more” links extend query with `all_deps=1` or `all_reqs=1` anchored to section IDs.

## Dependencies
- Data collections: `dependencies`, `required_by`, `sources`, request query object `q`, current `package`.
- Source parsing helper: `source_uri` returning `(file, uri)` tuple.

## Integration Role
Acts as the package relationship explainer on details pages, especially important for installability and ecosystem impact analysis.

## Risks
- Broken dependency highlighting logic depends on complete upstream package index sets; stale indexes can mislabel packages.
- Provider markup is rendered `safe`; sanitizer correctness is critical.

## Study Notes
- Distinguishes optional dependencies (`DepTypeID == 4`) for richer human-readable hints.
- Virtual dependency model is surfaced clearly via “requires X” and provider markup.
