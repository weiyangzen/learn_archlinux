# Research: sources/desktop/sddm/data/man/sddm-state.conf.rst.in

Source group: `group-017519-a61c195c319f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/data/man/CMakeLists.txt`

- **Purpose**: Build/install SDDM man pages from `.rst.in` templates at CMake configure/build time.
- **Important symbols/config**:
  - `find_program(RST2MAN_EXECUTABLE ...)` locates `rst2man` (docutils toolchain).
  - Hard fail via `message(FATAL ...)` if tool missing.
  - `function(BUILD_MAN_PAGE _sources _src _dst)`:
    - `configure_file(... @ONLY)` expands `@VAR@` placeholders from `.rst.in` to `.rst`.
    - `add_custom_command(...)` converts `.rst` to final man page (`.1`, `.5`).
    - Appends outputs into caller list via `PARENT_SCOPE`.
    - `add_custom_target("man_${_src}" ALL ...)` forces generation in default build.
  - Invocations generate:
    - section 1: `sddm.1`, `sddm-greeter.1`
    - section 5: `sddm.conf.5`, `sddm-state.conf.5`
  - `install(FILES ...)` places outputs in `${CMAKE_INSTALL_FULL_MANDIR}/man1|man5`.
- **Dependencies**: CMake, python-docutils (`rst2man`), parent-defined install/config vars used by template substitution.
- **Integration role**: Connects documentation templates to packaging/install artifacts; ensures generated manpages match current build configuration/version.
- **Risks**:
  - Build-time hard dependency on docutils can break minimal build environments.
  - `ALL` custom targets increase default build work even when docs aren’t needed.
  - Placeholder vars must be defined upstream; missing values can produce wrong docs.
- **Study notes**: CMake command/function names are case-insensitive, so `build_man_page(...)` correctly calls `BUILD_MAN_PAGE`.

## `sources/desktop/sddm/data/man/sddm-greeter.rst.in`

- **Purpose**: Template source for `sddm-greeter(1)` manual.
- **Important symbols/config**:
  - Metadata includes `@SDDM_VERSION_STRING@`.
  - CLI options documented: `--theme`, `--socket`, `--test-mode`, `--help`.
  - File path placeholders: `@SYSTEM_CONFIG_DIR@`, `@CONFIG_DIR@`, `@CONFIG_FILE@`, `@DATA_INSTALL_DIR@/themes`.
- **Dependencies**: Substitution variables from CMake configure step; conversion via `rst2man`.
- **Integration role**: User/admin-facing contract for greeter process invocation and config lookup paths.
- **Risks**:
  - Drift between documented options and actual runtime flags.
  - Path placeholders reflect build-time install layout; package overrides may diverge.
- **Study notes**: Explicitly states greeter is daemon-launched, not intended for direct end-user execution.

## `sources/desktop/sddm/data/man/sddm-state.conf.rst.in`

- **Purpose**: Template for `state.conf(5)` manual (state persistence file).
- **Important symbols/config**:
  - Describes `[Last]` section keys:
    - `Session=` last selected session
    - `User=` last logged-in user
  - Indicates defaults are empty.
- **Dependencies**: `@SDDM_VERSION_STRING@` substitution and manpage generation pipeline.
- **Integration role**: Documents persisted login/session state used for greeter preselection behavior.
- **Risks**:
  - If behavior changes (e.g., additional state keys), docs can become stale.
  - Contains user/session hints; operationally may be privacy-sensitive if misinterpreted.
- **Study notes**: This is state, not primary policy config; complements but is distinct from `sddm.conf`.

## `sources/desktop/sddm/data/man/sddm.conf.rst.in`

- **Purpose**: Main template for `sddm.conf(5)` configuration reference.
- **Important symbols/config**:
  - Precedence model: system config dir, local config dir, compatibility file (later entries override earlier).
  - Extensive section/key docs: `[General]`, `[Theme]`, `[X11]`, `[Wayland]`, `[Users]`, `[Autologin]`.
  - Many build-time defaults are placeholders:
    - `@HALT_COMMAND@`, `@REBOOT_COMMAND@`, `@DATA_INSTALL_DIR@`, `@SESSION_COMMAND@`, `@WAYLAND_SESSION_COMMAND@`, `@UID_MIN@`, `@UID_MAX@`, `@SDDM_VERSION_STRING@`.
  - Notes deprecated/removed options (`MinimumVT`, `XauthPath`, `UserAuthFile`).
- **Dependencies**: Strong coupling to compile-time CMake cache/config values and runtime platform capabilities (Linux namespaces, X11/Wayland environment).
- **Integration role**: Canonical admin-facing behavior contract for SDDM runtime configuration.
- **Risks**:
  - High drift risk due to broad option surface and platform-specific behavior.
  - Security-sensitive knobs (autologin, namespace/session command paths) can be misconfigured.
  - Potential doc typo/grammar artifacts (e.g., “run it” wording) may indicate maintenance debt.
- **Study notes**: Good source-of-truth for expected defaults and compatibility constraints across X11/Wayland backends.

## `sources/desktop/sddm/data/man/sddm.rst.in`

- **Purpose**: Template for `sddm(1)` daemon manual.
- **Important symbols/config**:
  - Describes daemon role, Qt/QML greeter model, user/runtime requirements (`sddm` user, `/var/lib/sddm` home).
  - Environment guidance around PAM/systemd/logind and fallback `video` group.
  - X11 auth cookie behavior (`/tmp/xauth_XXXXXX`).
  - Options: `--test-mode`, `--example-config`, `--help`.
  - Placeholder paths: `@SYSTEM_CONFIG_DIR@`, `@CONFIG_DIR@`, `@CONFIG_FILE@`, `@DATA_INSTALL_DIR@/themes`, version placeholder.
- **Dependencies**: CMake substitution vars; runtime stack expectations (PAM/systemd/X11).
- **Integration role**: Top-level operational manual for service behavior and runtime prerequisites.
- **Risks**:
  - Security/permission guidance can become outdated as backend behavior evolves.
  - Packaging differences may alter path assumptions in docs.
- **Study notes**: Complements `sddm.conf(5)` by focusing on daemon behavior and environment requirements rather than full option matrix.

