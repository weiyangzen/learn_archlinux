# Research: sources/base-system/bash/pcomplete.h

## Purpose
Public interface for programmable completion internals: defines completion spec structures, action/option bitfields, itemlist cache abstraction, and exported APIs/shared globals.

## Important symbols/config
- `COMPSPEC`: completion specification object (actions/options + `globpat`, `words`, `prefix`, `suffix`, `funcname`, `command`, etc.).
- Action flags `CA_*`: alias/builtin/command/directory/file/function/job/keyword/signal/user/variable sources.
- Option flags `COPT_*`: `DEFAULT`, `FILENAMES`, `DIRNAMES`, `NOQUOTE`, `NOSPACE`, `BASHDEFAULT`, `PLUSDIRS`, `NOSORT`, `FULLQUOTE`.
- Internal completion result bits: `PCOMP_RETRYFAIL`, `PCOMP_NOTFOUND`.
- `ITEMLIST`: cached or dynamic string source with generation fields and flags (`LIST_DYNAMIC`, `LIST_DIRTY`, etc.).
- Reserved compspec keys: `EMPTYCMD`, `DEFAULTCMD`, `INITIALWORD`.

## Dependencies
- Includes `stdc.h`, `hashlib.h`.
- Exposes `HASH_TABLE *prog_completes` and function interfaces from `pcomplib.c` and `pcomplete.c`.

## Integration role
- Shared contract for completion builtin implementation and completion runtime.
- Centralizes bit allocations for actions/options used across parser, builtin, and runtime completion code.

## Risks
- Bitfield expansion must preserve compatibility with existing semantics and user expectations.
- Global extern state (`pcomp_line`, `pcomp_ind`, itemlists) assumes strict single-threaded orchestration.

## Study notes
- Header cleanly separates storage (`COMPSPEC`) from source catalogs (`ITEMLIST`) and runtime APIs.
- `COPT_LASTUSER` boundary marks the handoff from user-facing options to internal runtime flags.
