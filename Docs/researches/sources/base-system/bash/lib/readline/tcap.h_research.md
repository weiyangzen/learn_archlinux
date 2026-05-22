# Research: sources/base-system/bash/lib/readline/tcap.h

## Purpose
Termcap header adapter: includes available termcap headers or declares fallback termcap symbols/functions.

## Important Symbols / Config
- Include selection: `<termcap.h>`, `<ncurses/termcap.h>`, or manual extern declarations.
- Fallback externs: `PC`, `UP`, `BC`, `ospeed`, `tgetent`, `tgetflag`, `tgetnum`, `tgetstr`, `tputs`, `tgoto`.
- Linux branch may include `rltty.h` first to ensure speed type availability.

## Dependencies
- `config.h` and terminal capability libraries.

## Integration Role
Used by terminal/display modules to query capability strings and drive cursor/output control.

## Risks
- Termcap/terminfo stack differences can produce build/link portability issues.

## Study Notes
- Contains Solaris `PC` macro undef workaround to avoid symbol conflict.
