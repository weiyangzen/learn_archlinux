# Research: sources/arch-packaging/mkinitcpio/CONTRIBUTING.adoc

## Purpose
Developer style and workflow guide for mkinitcpio contributions.

## Important symbols/config
- Coding standards: prefer bash-native constructs (`[[ ]]`), strict naming conventions (local/global/API variables), heavy quoting.
- Build/test workflow: `meson setup build`, `meson install -C build`, `meson test --suite bats|shellcheck`.
- Documents meson template variables: `VERSION`, `BINDIR`, `SYSCONFDIR`, `INITCPIO_LIBDIR`, `UDEVD_PATH`, `TMPFILES_PATH`, etc.
- Requires tests for newly added functions.

## Dependencies
- Aligns with `meson.build`, `.shellcheckrc`, and repository test layout.

## Integration role
- Defines contribution contract that keeps shell-heavy code maintainable and portable.

## Risks
- Conventions are strict and bash-centric; contributors unfamiliar with shell pitfalls may introduce subtle regressions.

## Study notes
- Especially relevant when editing `functions` and hook scripts due to global variable conventions and templating model.
