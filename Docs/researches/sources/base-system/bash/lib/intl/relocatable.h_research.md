# Research: sources/base-system/bash/lib/intl/relocatable.h

## Purpose
Declares relocatable-installation APIs and compile-time behavior toggles.

## Important Symbols / Config
- Feature gate: `ENABLE_RELOCATABLE`.
- APIs: `set_relocation_prefix`, `relocate`, `relocate2`, `compute_curr_prefix`.
- Export macro: `RELOCATABLE_DLL_EXPORTED` for shared-library builds.
- Non-relocatable fallback macros map `relocate*` to no-op behavior.

## Dependencies
- Requires consistent `config.h` feature macros across users.
- Uses `_GL_ATTRIBUTE_*` annotations for allocation/deallocation contracts.

## Integration Role
Public/private contract for runtime relocation helpers across libintl and dependent libraries.

## Risks / Edge Cases
- Mixed compilation with different `ENABLE_RELOCATABLE` settings can cause semantic mismatch.
- API returns may be borrowed or allocated depending on path; callers must follow documented ownership.

## Study Notes
- Header docs clearly describe memory-management patterns; follow them strictly.
