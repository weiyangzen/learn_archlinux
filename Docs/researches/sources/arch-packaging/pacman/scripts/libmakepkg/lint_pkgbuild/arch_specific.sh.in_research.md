# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/arch_specific.sh.in

- Purpose: Ensures only schema-approved variables can be architecture-specific (`*_x86_64`, etc.).
- Important symbols/config: `lint_arch_specific`; loops over `pkgbuild_schema_arch_arrays`, `pkgbuild_schema_arrays`, `pkgbuild_schema_strings`.
- Dependencies: `util/schema.sh` (schema lists), `util/util.sh` (`exists_function_variable`, `in_array`), plus message/pkgbuild utility modules.
- Integration role: Guards both global variables and `package_<pkg>()` local assignments from illegal arch-specific variants.
- Risks: Behavior is schema-driven; if schema lists drift from actual supported fields, false positives/negatives can occur.
- Study notes: Special-cases `arch=any` to ban all arch-specific variables, including inside package functions.
