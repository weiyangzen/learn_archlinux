# Research: sources/base-system/linux-pam/modules/pam_xauth/pam_xauth.8.xml

Source group: `group-003762-4e5d647c4310`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [README.xml](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/modules/pam_xauth/README.xml)
- **Purpose:** DocBook wrapper that assembles module documentation by XIncluding sections from `pam_xauth.8.xml`.
- **Important symbols/config:** Uses `xi:include` with `xpointer(id("..."))` for `name`, `description`, `options`, `examples`, `implementation`, `author`.
- **Dependencies:** DocBook/XInclude toolchain (`xmllint`, `xsltproc`) and stable XML IDs in the manpage source.
- **Integration role:** Source for generated `README.html`/`pam_xauth.txt` in build/install docs.
- **Risks:** Build/doc generation breaks if referenced IDs in `pam_xauth.8.xml` are renamed/removed.

### [meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/modules/pam_xauth/meson.build)
- **Purpose:** Shared per-module build script; in this directory it builds `pam_xauth` module, docs, and tests.
- **Important symbols/config:** `module = fs.name(...)`; `shared_module(...)`; `pam_module_map`; man/doc custom targets; test hooks.
- **Dependencies:** Base PAM deps always (`libpam_internal_dep`, `libpam_dep`); for `pam_xauth` specifically adds `libselinux`.
- **Integration role:** Produces `pam_xauth.so`, installs docs/manpages, and runs `dlopen` test.
- **Risks:** Script is highly branchy for many modules; edits can accidentally affect unrelated modules. `pam_xauth` hard-links to SELinux dependency path here, so build portability depends on top-level feature wiring.

### [module.map](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/modules/pam_xauth/module.map)
- **Purpose:** ELF version script controlling exported symbols for the PAM shared object.
- **Important symbols/config:** Exports only `pam_sm_open_session` and `pam_sm_close_session`; `local: *;` hides everything else.
- **Dependencies:** Linker support for `--version-script`.
- **Integration role:** Enforces minimal module ABI surface expected by PAM loader.
- **Risks:** If new PAM entry points are added in C but not exported here, runtime loading/dispatch can fail.

### [pam_xauth.8.xml](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/modules/pam_xauth/pam_xauth.8.xml)
- **Purpose:** Authoritative module manual (man8 + README source sections).
- **Important symbols/config:** Options `debug`, `xauthpath=`, `systemuser=UID`, `targetuser=UID`; session-only module; ACL files `~/.xauth/import` and `~/.xauth/export`; default behavior around root/system UIDs.
- **Dependencies:** Runtime assumptions on `su`, `xauth`, `$DISPLAY`, PAM session lifecycle (`pam_open_session`/`pam_close_session`).
- **Integration role:** Defines operator-facing behavior and policy knobs used by `pam_xauth.c`.
- **Risks:** Documentation has minor quality issues (e.g., `pam_lastlog-files` section id/name mismatch, placeholder-like `XXX` file descriptions), which can mislead maintainers.

### [pam_xauth.c](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/modules/pam_xauth/pam_xauth.c)
- **Purpose:** Implements session open/close hooks that copy X11 auth cookies from invoking user to target user and remove temporary auth file on session close.
- **Important symbols/config:**  
  - `run_coprocess()` executes `xauth` under dropped privileges via pipes.  
  - `check_acl()` enforces wildcard ACLs in `~/.xauth/export` and `~/.xauth/import`.  
  - `pam_sm_open_session()` parses options, validates users/UID policy, fetches cookie (`xauth nlist`), creates temp authority file (`mkstemp`), merges cookie (`xauth nmerge -`), sets PAM env (`XAUTHORITY`, `DISPLAY`, optional `XAUTHLOCALHOSTNAME`), stores temp file via `pam_set_data(DATANAME, ...)`.  
  - `pam_sm_close_session()` unlinks stored temp file as target user.
- **Dependencies:** PAM APIs (`pam_get_user`, `pam_putenv`, `pam_set_data`), pam_modutil privilege helpers, external `xauth` binary, POSIX process/file APIs, optional SELinux labeling (`WITH_SELINUX`).
- **Integration role:** Bridges privilege transition tools (notably setuid `su`) with X11 usability by preserving access to source display.
- **Risks:**  
  - Returns `PAM_SESSION_ERR` for several policy denials/non-cookie cases, which can be operationally harsh depending on PAM stack control flags.  
  - Child `xauth` exit status is not validated beyond I/O path; silent command failure is possible.  
  - Security posture depends heavily on ACL file defaults/wildcards and correct uid/euid semantics of caller.  
  - Default `systemuser=499` is distro-era dependent and may not match modern UID allocation policies.

### [tst-pam_xauth](/home/sansha/Github/learn_archlinux/sources/base-system/linux-pam/modules/pam_xauth/tst-pam_xauth)
- **Purpose:** Minimal shell smoke test to `dlopen` the built module.
- **Important symbols/config:** Calls shared helper `../../tests/tst-dlopen .libs/pam_xauth.so`.
- **Dependencies:** Build output path `.libs/pam_xauth.so` and shared test harness script.
- **Integration role:** Verifies module can be dynamically loaded (basic link/export sanity).
- **Risks:** Very shallow coverage; does not validate session behavior, ACL logic, or xauth execution paths.

