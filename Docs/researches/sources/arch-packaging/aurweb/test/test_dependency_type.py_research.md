# Research: sources/arch-packaging/aurweb/test/test_dependency_type.py

## Purpose
Tests `DependencyType` model bootstrap data presence and create/default behaviors.

## Important Symbols / Config
- Confirms canonical dependency type rows exist: `depends`, `makedepends`, `checkdepends`, `optdepends`.
- Tests manual creation with `Name="Test Type"`.
- Verifies null `Name` defaults to empty string.

## Dependencies
- DB helpers: `begin`, `create`, `delete`, `query`.
- Model: `DependencyType`.

## Integration Role
Ensures package dependency classification enums are stable for package metadata handling.

## Risks
- Assumes bootstrap seed data is loaded before test; failures may indicate migration/seed issues beyond model itself.

## Study Notes
- Good smoke test for initial schema data completeness.
