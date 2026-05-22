# Research: sources/base-system/bash/examples/loadables/template.c

## Purpose
Provides a minimal template for authoring Bash loadable builtins, including optional load/unload hooks.

## Important symbols/config
- `template_builtin(WORD_LIST *list)`: skeletal option loop and usage/error return pattern.
- `template_builtin_load(char *name)`: load hook, returns `1` to allow enabling.
- `template_builtin_unload(char *name)`: unload hook placeholder.
- `template_struct`: canonical builtin descriptor structure.

## Dependencies
- Bash loadable framework headers: `loadables.h`, plus standard config/stdio/errno includes.

## Integration role
Serves as a starter scaffold for new loadables, documenting expected function signatures and registration metadata.

## Risks
- Not production logic; copying without replacing placeholders can produce misleading command behavior.

## Study notes
- Good reference for lifecycle hook wiring (`*_load`, `*_unload`) which many simple examples omit.
