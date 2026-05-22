# version.c Research

## Purpose
Implements ALPM package version comparison (`alpm_pkg_vercmp`) using RPM-derived EVR parsing and segment-wise comparison logic.

## Important Symbols / Config
- `parseEVR`: splits `[epoch:]version[-release]` and normalizes absent epoch to `0`.
- `rpmvercmp`: compares alphanumeric segments, handling separators, numeric length precedence, leading-zero normalization.
- `alpm_pkg_vercmp`: public compare wrapper with null/shortcut handling and epoch/version/release ordering.

## Dependencies
- Standard C string/ctype functions.
- No heavy external module dependencies.

## Integration Role
Used throughout libalpm to decide upgrades/downgrades and version equality in dependency/transaction logic.

## Risks
- Version comparison semantics are subtle and compatibility-sensitive; small changes can alter upgrade behavior ecosystem-wide.
- Algorithm is inherited and historically nuanced; separator handling and alpha-vs-numeric edge cases are especially delicate.

## Study Notes
Key rule: compare epoch first, then version, then release (if both releases exist). Numeric segments dominate alpha segments.
