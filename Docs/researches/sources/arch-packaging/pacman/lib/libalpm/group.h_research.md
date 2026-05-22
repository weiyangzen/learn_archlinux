# group.h Research

## Purpose
Declares internal group helper APIs.

## Important Symbols And Config
- `_alpm_group_new`
- `_alpm_group_free`
- Include guard: `ALPM_GROUP_H`

## Dependencies
- `alpm.h`.

## Integration Role
- Shared by db/group management code.

## Risks
- Small API; misuse generally stems from package-list ownership confusion.

## Study Notes
- Keeps group object lifecycle isolated from db cache logic.
