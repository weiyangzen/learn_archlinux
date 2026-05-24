# Research: sources/graphics/wayland/doc/book/meson.build

Source group: `group-022243-49b616408362`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland/doc/book/.gitignore`
- **Purpose**: Ignores generated `/book` output directory for the Wayland documentation book build.
- **Important symbols/config**: Single pattern `"/book"` (repo-root-relative within this subdir), indicating build artifacts are not source-controlled.
- **Dependencies**: Implicitly tied to whatever build system emits docs into `doc/book/book` (confirmed by `meson.build` target output).
- **Integration role**: Keeps generated mdBook HTML/static output out of commits, reducing noise and merge churn.
- **Risks**:
  - If build output path changes, ignore rule may become stale.
  - Leading slash semantics are directory-scoped; maintainers must understand Git ignore path anchoring.
- **Study notes**: Cross-check generated artifact location against Meson `-d .../book` and target `output: 'book'` to ensure ignore still matches.

## `sources/graphics/wayland/doc/book/book.toml`
- **Purpose**: mdBook configuration for the Wayland documentation set.
- **Important symbols/config**:
  - `[book]`: `title`, `authors`, `language`.
  - `[output.html]`:
    - `git-repository-url` for source linking.
    - `edit-url-template` for “Edit this page” links (`{path}` substitution).
    - `site-url = "/docs/book/"` for deployment base path behavior.
- **Dependencies**:
  - Requires `mdbook` tooling.
  - URL settings depend on GitLab repository layout and branch (`main`).
- **Integration role**: Controls published HTML metadata/navigation links and edit workflow for docs contributors.
- **Risks**:
  - Hardcoded branch/path in `edit-url-template` can break if default branch or doc path changes.
  - `site-url` mismatch can cause broken links when hosted under a different prefix.
- **Study notes**: Validate this against deployment environment and CI publish location; treat as authoritative config for docs UX.

## `sources/graphics/wayland/doc/book/meson.build`
- **Purpose**: Meson build definition that assembles and installs the mdBook output for Wayland docs.
- **Important symbols/config**:
  - `srcs = files(...)`: explicit dependency manifest of markdown chapters and image assets.
  - `custom_target('Wayland-book', ...)`:
    - `command`: `mdbook build -d <builddir>/book <sourcedir>`.
    - `depend_files: srcs` to retrigger on content/asset changes.
    - `output: 'book'`, `build_by_default: true`, `install: true`.
    - `install_dir: publican_install_prefix` (external install location variable from parent build context).
- **Dependencies**:
  - Build-time tool: `mdbook` Meson variable/executable must be defined upstream.
  - Content files under `src/` must exist and stay in sync with manifest.
  - Depends on Meson project-level variable `publican_install_prefix`.
- **Integration role**:
  - Bridges doc sources into project build/install pipeline.
  - Makes docs part of default build artifacts and installable outputs.
- **Risks**:
  - Manual file list is high-maintenance; missing new chapters/assets causes silent omission from dependency tracking.
  - If `mdbook` is unavailable in build env, docs target fails.
  - `publican_install_prefix` coupling can break if parent Meson config changes or omits it.
- **Study notes**:
  - Consider whether globbing/automation is intentionally avoided for reproducibility.
  - Check parent Meson files for `mdbook` discovery and `publican_install_prefix` definition.
  - Confirm whether installing docs by default is desired for all packaging profiles.

