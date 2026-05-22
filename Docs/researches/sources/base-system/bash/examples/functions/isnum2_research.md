# Research: sources/base-system/bash/examples/functions/isnum2
- Purpose: Numeric-string validators for integers (`isnum2`) and permissive decimals/signs (`isnum3`).
- Important symbols/config: Pattern-case based checks for sign placement, non-digits, decimal count.
- Dependencies: Bash `case` glob patterns only.
- Integration role: Input validation utilities for shell argument parsing.
- Risks: `isnum3` accepts some ambiguous forms (e.g., standalone `.` or `+.`) because it validates character classes, not full numeric grammar.
- Study notes: Fast and dependency-free; useful baseline before stricter regex-based validation.
