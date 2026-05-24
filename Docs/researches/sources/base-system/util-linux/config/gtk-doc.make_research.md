# Research: sources/base-system/util-linux/config/gtk-doc.make

Source group: `group-009233-3e0493ccf88a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/util-linux/config/gtk-doc.make](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/config/gtk-doc.make)

- **Purpose**
  - Project-local `gtk-doc` build rules for util-linux, explicitly diverging from upstream `gtk-doc.make`.
  - Adapts doc generation/install behavior for util-linux policy: install to `$(datadir)` via `$(docdir)`, avoid tracking generated files in git, avoid shipping final HTML in dist artifacts, support out-of-tree builds, and relax dist requirements around `--enable-gtk-doc`.

- **Important symbols / configuration**
  - `GTK_DOC_USE_LIBTOOL` switch defines `GTKDOC_CC/LD/RUN` wrappers (libtool vs direct compiler/linker execution).
  - `GPATH=$(srcdir)` enforces source lookup semantics for GNU make in VPATH-style builds.
  - `TARGET_DIR=$(docdir)/$(DOC_MODULE)` controls install destination root.
  - Build flow stamps: `setup-build.stamp -> scan-build.stamp -> sgml-build.stamp -> html-build.stamp`.
  - `ENABLE_GTK_DOC` gates `all-local` behavior; docs build on normal `all` only when enabled.
  - `EXTRA_DIST` includes source doc inputs, not generated HTML.
  - `SCANOBJ_FILES` and `REPORT_FILES` define generated scan outputs and diagnostics.
  - `scan` stage includes util-linux-specific ignore decorator: `__ul_attribute__(...)`.
  - `install-data-local` handles optional `DOC_MODULE_VERSION` renaming of `.devhelp/.devhelp2` and optional `gtkdoc-rebase`.

- **Dependencies**
  - Toolchain utilities: `gtkdoc-scan`, `gtkdoc-scangobj`, `gtkdoc-mkdb`, `gtkdoc-mkhtml`, `gtkdoc-fixxref`, optional `gtkdoc-rebase`.
  - Autotools/make vars expected from including Makefile.am context: `DOC_MODULE`, `DOC_SOURCE_DIR`, `DOC_MAIN_SGML_FILE`, `HFILE_GLOB`, `CFILE_GLOB`, `IGNORE_HFILES`, `MKDB_OPTIONS`, etc.
  - Shell utilities: `cp`, `rm`, `grep`, `install`, `mv`, `which`.

- **Integration role**
  - Acts as shared include logic for util-linux documentation subdirs, standardizing doc generation and install/uninstall behavior across modules.
  - Supports both in-tree and out-of-tree builds by copying required doc inputs from `abs_srcdir` to `abs_builddir`.
  - Ties documentation artifacts into Automake targets (`all-local`, `docs`, `clean-local`, `distclean-local`, `install-data-local`, `uninstall-local`).

- **Risks / edge cases**
  - If gtk-doc tools are missing but docs are expected, builds can fail late in stamp pipeline.
  - `dist-check-gtkdoc` currently always fails when `ENABLE_GTK_DOC` is false, but `dist-hook` is commented; behavior depends on higher-level make/dist wiring.
  - Conditional `.types` handling may silently create empty `SCANOBJ_FILES` (touch fallback), potentially masking missing object-introspection metadata.
  - Cleanup/install logic is shell-heavy and sensitive to variable expansion correctness in atypical environments.

- **Study notes**
  - Key customization is policy-oriented, not algorithmic: distribution/install/docs lifecycle decisions are encoded here.
  - For troubleshooting, inspect stamp files in order; most downstream failures originate from missing inputs in `scan-build.stamp` or XML generation in `sgml-build.stamp`.
  - Out-of-tree robustness relies on `setup-build.stamp` copy step; verify `EXTRA_DIST`/`expand_content_files` completeness when adding new doc assets.

