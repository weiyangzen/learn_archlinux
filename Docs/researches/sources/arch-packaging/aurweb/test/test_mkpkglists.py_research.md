# Research: sources/arch-packaging/aurweb/test/test_mkpkglists.py

## Purpose
Validates mkpkglists output generation for base and extended package lists, including gzip/json payload shape.

## Important Symbols/Config
- `aurweb.scripts.mkpkglists entrypoint usage via sys.argv patch`
- `META_KEYS expectation`
- `config.get patching for output paths`
- `constants: META_KEYS`

## Dependencies
- Test functions: 3
- Fixtures: setup, user, packages, config_mock
- Key imports: gzip, json, os, typing.Generator, unittest.mock, py, pytest, aurweb.config, aurweb.db, aurweb.models.License, aurweb.models.Package, aurweb.models.PackageBase

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 243 lines; confidence anchor is the named tests in this module.

## Risks
- Filesystem and compression assertions are sensitive to formatting changes.
- Extended schema evolution requires synchronized META_KEYS updates.

## Study Notes
- Covers empty extended output and populated metadata/relationships cases.
- Primary tests: test_mkpkglists, test_mkpkglists_extended_empty, test_mkpkglists_extended
