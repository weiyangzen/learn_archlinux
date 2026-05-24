# Research: sources/base-system/networkmanager/contrib/editors/networkmanager-style.el

Source group: `group-003891-c1827f18ba20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/contrib/editors/networkmanager-style.el`

### Purpose
Defines an Emacs C editing style (`"NetworkManager"`) for NetworkManager contributors, mainly to enforce project-specific indentation, alignment, and comment formatting behavior.

### Important Symbols / Configuration
- `c-add-style "NetworkManager" ...`
  - Inherits from `"bsd"` and overrides:
  - `c-label-minimum-indentation . 0` (labels can be flush-left)
  - `tab-width . 4`, `c-basic-offset . 4`
  - `smart-tabs-mode . t` (tabs for indentation, spaces for alignment)
  - `c-offsets-alist` for `arglist-cont-nonempty` and `arglist-close` using `nm-lineup-arglist`
  - `sentence-end-double-space . t`, `fill-column . 80`
- `nm-lineup-arglist`
  - Custom offset function for multi-line condition/arg alignment (notably the “if (...) && ...” style).
- `dir-locals-set-class-variables 'nm ...`
  - Defines dir-local class `nm` to apply `c-file-style` = `"NetworkManager"` in `c-mode`.
- `provide 'networkmanager-style`
  - Makes the feature loadable via Emacs Lisp `require`.

### Dependencies
- Emacs CC Mode APIs (`c-add-style`, `c-offsets-alist`, `c-go-up-list-backward`, etc.).
- External package: `(require 'smart-tabs-mode)`.
- Optional directory bindings via commented `dir-locals-set-directory-class` examples.

### Integration Role
Lives under `contrib/editors`, so it is tooling for developer workflow rather than runtime NetworkManager behavior. It standardizes editor behavior to reduce style drift in C source contributions.

### Risks / Caveats
- Hard dependency on `smart-tabs-mode`; missing package breaks load.
- Style behavior is Emacs-specific and may diverge from other editor configs.
- Directory-class mapping is manual (commented examples), so adoption can be inconsistent across contributors.
- Custom alignment function assumes CC-mode parse/navigation behavior; unusual code constructs may misalign.

### Study Notes
- Compare this style with any `.clang-format` or other editor configs to detect cross-tool formatting mismatches.
- Verify whether `smart-tabs-mode` is still the preferred project convention.
- Check if this file is actively referenced in contributor docs or has become legacy support.

