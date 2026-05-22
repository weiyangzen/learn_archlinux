# Research: sources/base-system/bash/builtins/declare.def

Purpose: Implements variable-attribute builtins `declare`/`typeset` and local-scoping builtin `local`.

Important symbols/config:
- Entrypoints: `declare_builtin`, `local_builtin`; core engine `declare_internal`.
- Attribute parsing via `DECLARE_OPTS` with on/off masks (`flags_on`, `flags_off`).
- Key helpers: `declare_find_variable`, `declare_transform_name`, `declare_build_newname`, `declare_invalid_opts`.
- Handles advanced attributes: arrays (`-a/-A`), nameref (`-n`), integer/casemod/export/readonly/trace/global/inherit options.

Dependencies:
- Tight coupling to variable subsystem, arrays, nameref mechanics, assignment parser, and function metadata.
- Feature-dependent behavior (`ARRAY_VARS`, `DEBUGGER`, `CASEMOD_ATTRS`).

Integration role:
- Central attribute and scope control plane for shell variable semantics.
- Coordinates local/global resolution, temporary env propagation, and readonly/noassign protections.

Risks:
- Very high complexity with many branch interactions (nameref resolution, array assignment forms, readonly rules).
- Compatibility-level conditionals and POSIX behavior edge cases increase regression risk.

Study notes:
- Treat as critical semantics code; targeted tests needed for nameref + local scope + array assignments + readonly transitions.
