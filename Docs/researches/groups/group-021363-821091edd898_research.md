## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/.dir-locals.el`

### Purpose
Defines Emacs directory-local editing behavior for this Radeon winsys subtree, mainly C/C++ formatting and Makefile tab behavior.

### Important symbols / configuration
- `prog-mode`:
  - `indent-tabs-mode . nil` (spaces for indentation)
  - `tab-width . 8`
  - `c-basic-offset . 4`
  - `c-file-style . "stroustrup"`
  - `fill-column . 78`
  - `eval` block:
    - `(c-set-offset 'innamespace '0)`
    - `(c-set-offset 'inline-open '0)`
- `makefile-mode`:
  - `indent-tabs-mode . t` (tabs preserved for Makefiles)

### Dependencies
- Emacs directory-local variables mechanism (`.dir-locals.el`)
- CC Mode settings (`c-basic-offset`, `c-file-style`, `c-set-offset`)
- Mode names: `prog-mode`, `makefile-mode`

### Integration role
Editor-only policy file that helps contributors keep consistent formatting in this subtree (not a runtime/build input).

### Risks
- `eval` in `.dir-locals.el` can trigger Emacs local-variable safety/trust prompts.
- If developer editors ignore these settings, formatting drift may still occur.
- Conflicts possible with personal/global Emacs config if forced/overridden.

### Study notes
- Useful as a local style reference when reading or editing C sources nearby.
- `makefile-mode` tab exception is intentional and important for Make syntax.
- Check whether repository-wide style docs/scripts enforce the same rules to avoid editor-vs-tool mismatch.
