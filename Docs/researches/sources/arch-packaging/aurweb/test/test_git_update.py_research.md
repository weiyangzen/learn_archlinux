# Research: sources/arch-packaging/aurweb/test/test_git_update.py

## Purpose
Validates git update parsing behavior shared between ALPM relation parser and legacy parser, plus CLI dispatch selection.

## Important Symbols/Config
- `size_humanize`
- `parse_dep`
- `sql_rel_name/sql_rel_description/sql_rel_requirement`
- `cli_main parser dispatch via module-level alpm_parser`

## Dependencies
- Test functions: 4
- Fixtures: none
- Key imports: typing.Any, pytest, alpm.alpm_types.ALPMError, alpm.alpm_types.OptionalDependency, alpm.alpm_types.relation_or_soname_from_str, aurweb.git.update.GenericRelation, aurweb.git.update.sql_rel_description, aurweb.git.update.sql_rel_name, aurweb.git.update.sql_rel_requirement, aurweb.git.update_common.size_humanize, aurweb.git.update_legacy.parse_dep

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 193 lines; confidence anchor is the named tests in this module.

## Risks
- Dual parser behavior can drift if one path gets updated without equivalent tests.
- CLI tests catch call routing, but tolerate broad exceptions and can hide unrelated failures.

## Study Notes
- Parametrized dependency strings include soname v1/v2 edge cases and optional dependency descriptions.
- Primary tests: test_size_humanize, test_parse_dep, test_cli_main_dispatches_to_legacy_parser, test_cli_main_dispatches_to_alpm_parser
