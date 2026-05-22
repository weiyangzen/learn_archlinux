# Research: `models/packages.py`

## Purpose
Provides package/repository data models for remote search results, local package info, available package metadata, and package grouping.

## Important symbols/config
- `Repository` enum includes standard and testing repos (`core`, `extra`, `multilib`, `*-testing`).
- `PackageSearchResult` and `PackageSearch` dataclasses parse API JSON payloads.
- `LocalPackage`/`AvailablePackage` are Pydantic models with comparison helpers and pretty-print `info()` methods.
- `AvailablePackage` computed properties:
  - `longest_key`
  - `get_depends_on`
  - `get_optional_deps`
- `PackageGroup` builds groups from pacman-like output or `AvailablePackage` dict.

## Dependencies
- `pydantic.BaseModel`, `cached_property`, translation helper `tr(...)`.

## Integration role
- Intermediate typed layer between package manager/API data and installer UI/search/grouping features.

## Risks
- Version comparisons use plain string comparison (`__lt__`, `__eq__` on `version`/`pkgver`) rather than Arch `vercmp` semantics.
- `PackageGroup.from_available_packages` checks `'None' in pkg.groups` using substring logic; may produce false positives.

## Study notes
- Good place to insert robust version comparison if package sorting bugs appear.
- Data models are display-oriented as much as they are transport-oriented.
