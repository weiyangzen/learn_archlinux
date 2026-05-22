# Research: `parseopts.sh.in`

## Purpose
Portable `getopt_long`-like parser for makepkg scripts, supporting short and long options with required/optional arguments.

## Important Symbols / Config
- `parseopts(shortspec, longspec..., --, argv...)` populates global `OPTRET` array.
- Short option grammar:
  - `x` no arg, `x:` required arg, `x?` optional arg.
- Long option grammar:
  - `name` no arg, `name:` required arg, `name?` optional arg.
- Optional args normalize to `--long=arg` or `-s=arg` form in `OPTRET`.
- Nested helper `longoptmatch()` supports unique-prefix matching and emits ambiguity errors.
- Always appends `--` separator and positional args to `OPTRET`.

## Dependencies
- External `gettext` for localized error text.
- Caller contract: declare/consume global `OPTRET` after successful parse.

## Integration Role
Core CLI parsing primitive reused by multiple makepkg-related scripts to avoid non-portable `getopt(1)` behavior.

## Risks
- Ambiguous long-option prefixes are fatal; adding similarly prefixed options can create regressions.
- Parser treats clustered short options with required args by consuming remainder or next token; callers must match this contract.
- Uses global `OPTRET`, so concurrent/reentrant usage in same shell context is unsafe without isolation.

## Study Notes
- Non-option tokens encountered before explicit `--` are preserved and reattached after parsing rather than ending option scan immediately.
