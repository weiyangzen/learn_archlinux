# Research: sources/arch-packaging/aurweb/test/test_git_update_legacy.py

## Purpose
Exercises legacy .SRCINFO parsing compatibility and architecture-specific source field extraction.

## Important Symbols/Config
- `SRCINFO fixture blob`
- `EXPECTED JSON structure`
- `extract_arch_fields`
- `constants: SRCINFO, EXPECTED`

## Dependencies
- Test functions: 2
- Fixtures: none
- Key imports: json, srcinfo.parse, aurweb.git.update_legacy.extract_arch_fields

## Integration Role
- Protects aurweb behavior in the test pyramid at model, utility, script, or route level depending on this module.
- File size profile: 134 lines; confidence anchor is the named tests in this module.

## Risks
- Test currently validates only a subset of extracted values after length checks.
- Large inline fixture can be hard to maintain when srcinfo parser semantics change.

## Study Notes
- Covers mixed generic and arch-scoped source/sha256sums keys.
- Primary tests: test_srcinfo_parse, test_git_update_extract_arch_fields
