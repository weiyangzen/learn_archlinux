# Research: sources/arch-packaging/pacman/HACKING

## Purpose
Contributor coding-style and code-organization guide for pacman/libalpm C code.

## Important Symbols / Config
- Core style rules:
- Tabs for code indentation, 80-column discipline (tab width interpreted as 2 for width checks).
- Mandatory braces even for single-line blocks.
- Function declarations use opening brace on new line.
- C89-style comments only (`/* ... */`).
- Prefer `return 0;` over call-style returns.
- Avoid `!strcmp(...)`; use explicit `== 0`/`!= 0`.
- Space around operators and separators.
- Variable declarations at block start.
- Include-order guidance for `libalpm` vs `pacman` translation units.
- Notes: never include `config.h` directly.

## Dependencies
- Human process dependency for review and patch acceptance.
- Tied to `.editorconfig` conventions.

## Integration Role
Acts as contribution contract that reduces style churn and prevents common C maintenance pitfalls.

## Risks
- Some guidance reflects legacy C constraints (e.g., declaration placement), which may conflict with modern habits.
- Inconsistent enforcement can create mixed-style code.

## Study Notes
- Document links to `submitting-patches` and translation guidelines for broader workflow.
