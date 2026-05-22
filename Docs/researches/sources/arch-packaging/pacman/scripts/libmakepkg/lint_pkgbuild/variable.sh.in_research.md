# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/variable.sh.in

- Purpose: Enforces variable type discipline (array vs scalar) and disallows empty array members in schema arrays.
- Important symbols/config: `lint_variable`, `lint_array`; uses `pkgbuild_schema_arrays`, `pkgbuild_schema_arch_arrays`, `pkgbuild_schema_strings` and split-package extraction helpers.
- Dependencies: `util/schema.sh`, `util/pkgbuild.sh`, `util/message.sh`.
- Integration role: Foundational consistency layer that validates variable shapes globally and within `package_<pkg>()` context.
- Risks: Schema mismatch can cause broad false positives; also checks only declared variables, so undeclared-but-implicit shell behavior is out of scope.
- Study notes: `lint_array` pulls merged split attributes and fails on empty elements, tightening metadata quality beyond pure type checks.
