# Research: sources/base-system/bash/lib/termcap/termcap.h

## Purpose
Public declaration header for the termcap compatibility API exposed by Bash’s bundled termcap library.

## Important Symbols / Config
- API declarations:
  - `tgetent`, `tgetnum`, `tgetflag`, `tgetstr`
  - `tputs`, `tparam`, `tgoto`
- Public globals:
  - `char PC`
  - `short ospeed`
  - `char *UP`, `char *BC`
- Include guard: `_TERMCAP_H`.

## Dependencies
- No direct includes; consumers include this header and link with the termcap objects/archive.

## Integration Role
Defines the contract expected by Bash/readline-style terminal logic and any code that needs traditional termcap capability lookup and cursor-address parameter expansion.

## Risks
- Prototype constness/argument-style differs from internal implementation style in places (legacy C compatibility surface), which can hide warnings depending on compiler mode.
- Exposes mutable globals, encouraging shared-state coupling.

## Study Notes
- This is a classic termcap API shape; terminal abstraction remains capability-string driven rather than terminfo object-driven.
