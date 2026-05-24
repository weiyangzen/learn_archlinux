# Research: sources/desktop/gnome-shell/man/gnome-shell.rst

Source group: `group-010248-7096480cd7e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/man/gnome-shell.rst`

- **Purpose**: Source for the `gnome-shell(1)` man page, documenting CLI usage and runtime modes of GNOME Shell.
- **Important symbols/configuration**:
  - Command synopsis: `gnome-shell [OPTION...]`
  - Mode/runtime flags:
    - `--wayland`, `--display-server`, `--no-x11`
    - `--wayland-display=DISPLAY`
    - `--mode=MODE` (example: `gdm`)
    - `--list-modes`, `--version`, `--help`
  - Session integration detail: listed in `RequiredComponents` of `/usr/share/gnome-session/sessions/gnome.session`; started in the window-manager phase.
- **Dependencies**:
  - GNOME session infrastructure (`gnome.session`)
  - Desktop entry path: `/usr/share/applications/org.gnome.Shell.desktop`
  - External project resources: GNOME GitLab issue tracker and README URL.
- **Integration role**:
  - User-facing contract for how GNOME Shell is invoked in desktop and display-server/compositor contexts.
  - Serves packagers/admins/users validating startup mode behavior.
- **Risks / caveats**:
  - Documentation can drift from actual runtime behavior/options if code changes are not reflected here.
  - Flags such as `--display-server` / `--no-x11` are operationally sensitive; misuse can alter session/Xwayland behavior.
- **Study notes**:
  - Confirms GNOME Shell is a required GNOME desktop component, not optional.
  - Useful anchor for comparing documented modes (`--list-modes`) against build/runtime defaults elsewhere in source.

## FILE: `sources/desktop/gnome-shell/man/meson.build`

- **Purpose**: Meson rule to generate and install the `gnome-shell(1)` man page from reStructuredText.
- **Important symbols/configuration**:
  - `custom_target('man page', ...)`
  - `input: 'gnome-shell.rst'`
  - `output: 'gnome-shell.1'`
  - `command: [rst2man, '--syntax-highlight=none', '@INPUT@']`
  - `capture: true`
  - `install_dir: mandir + '/man1'`
  - `install: true`
- **Dependencies**:
  - Build-time tool variable `rst2man` (Docutils converter).
  - Meson variables such as `mandir`.
  - Input doc file `gnome-shell.rst`.
- **Integration role**:
  - Connects documentation source to packaging/install pipeline so man page ships with artifacts.
  - Ensures section-1 manual placement under `man1`.
- **Risks / caveats**:
  - Build failure or missing man page if `rst2man` is unavailable/misconfigured.
  - `capture: true` means output is taken from command stdout; command behavior changes could break generation.
- **Study notes**:
  - This is a minimal docs build target; no extra post-processing besides disabled syntax highlighting.
  - Good checkpoint when auditing whether shipped man pages match current RST sources.

