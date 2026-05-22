# Research: sources/arch-packaging/aurweb/test/test_official_provider.py

## Purpose
Tests OfficialProvider model creation, case-sensitivity behavior, and required columns.

## Important Symbols/Config
- `OfficialProvider(Name, Repo, Provides)`
- `IntegrityError for null Name/Repo/Provides`

## Dependencies
- Test functions: 5
- Fixtures: setup
- Key imports: pytest, sqlalchemy.exc.IntegrityError, aurweb.db, aurweb.models.official_provider.OfficialProvider

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 71 lines; confidence anchor is the named tests in this module.

## Risks
- Case-sensitivity expectation depends on DB collation configuration.

## Study Notes
- Focused ORM contract coverage for official provider records.
- Primary tests: test_official_provider_creation, test_official_provider_cs, test_official_provider_null_name_raises_exception, test_official_provider_null_repo_raises_exception, test_official_provider_null_provides_raises_exception
