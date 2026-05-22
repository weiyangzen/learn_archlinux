# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/package_function_variable.sh.in

- Purpose: Restricts variable assignments inside `package_<pkg>()` to schema-approved override set.
- Important symbols/config: `lint_package_function_variable`; checks both plain and arch-suffixed vars; skip list `pkgbuild_schema_package_overrides`.
- Dependencies: `util/schema.sh` for allowed lists, `util/util.sh` for `exists_function_variable`/`in_array`, plus message/pkgbuild modules.
- Integration role: Prevents accidental or unsupported metadata mutation inside package functions.
- Risks: If override schema is incomplete, legitimate assignments can be blocked.
- Study notes: Explicitly skips `arch=any` suffix checks and audits every split package function for illegal assignments.
