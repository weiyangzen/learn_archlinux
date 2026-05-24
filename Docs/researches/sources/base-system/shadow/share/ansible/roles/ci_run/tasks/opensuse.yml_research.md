# Research: sources/base-system/shadow/share/ansible/roles/ci_run/tasks/opensuse.yml

Source group: `group-004543-fd00989e725b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/share/ansible/roles/ci_run/tasks/alpine.yml`
- **Purpose**: Provision Alpine CI host, build/test/install `shadow` from `/usr/local/src/shadow`, then collect artifacts and test config.
- **Important symbols/config**:
  - Bootstraps Python via `raw` (`apk add python3`) so Ansible modules can run.
  - Installs build/runtime deps with `community.general.apk`.
  - Symlink fix: `/bin/expect -> /usr/bin/expect`.
  - UID probe via `getent` on key `1000`; conditional `ci` user creation.
  - `./autogen.sh` flags: `--disable-man --disable-nls --with-yescrypt --without-selinux`.
  - `ignore_errors: true` on configure/build/test/install.
  - Fetches `config.log`, `config.h`, `build.log`, unit test log.
- **Dependencies**: `community.general` collection (apk module), Alpine package set, source tree present at `/usr/local/src/shadow/`.
- **Integration role**: Alpine-specific branch of shared CI role contract (prepare, build, test, install, export logs, install test `login.defs`).
- **Risks**:
  - `ignore_errors` can mask hard failures unless downstream checks enforce pass/fail.
  - Hardcoded paths/log filenames can break if upstream layout changes.
  - `/bin/expect` symlink assumes filesystem layout compatibility.
- **Study notes**: Good example of distro bootstrapping with `raw` before Python; compare autogen flags against other distros for feature-matrix intent.

### `sources/base-system/shadow/share/ansible/roles/ci_run/tasks/debian.yml`
- **Purpose**: Prepare Debian CI image, enable source repos/build-deps, then build/test/install `shadow` and collect logs.
- **Important symbols/config**:
  - `raw` steps: `apt update`, install `python3`.
  - Installs baseline deps via `ansible.builtin.apt`.
  - Gathers `ansible_distribution_release` and injects `deb-src` repo line.
  - Uses `apt` with `state: build-dep` for package `shadow`.
  - Same UID 1000 probe + conditional `ci` user creation.
  - `autogen.sh` flags differ: `--enable-man --with-yescrypt --without-selinux`.
  - `ignore_errors: true` on build pipeline stages.
- **Dependencies**: Debian APT repositories (binary + source), Ansible fact gathering, local shadow source checkout.
- **Integration role**: Debian path includes distro-native build-dependency resolution (`build-dep`) instead of fully enumerating toolchain packages.
- **Risks**:
  - Modifying apt sources in-run may have side effects for later tasks/jobs.
  - `ignore_errors` weakens CI failure signaling.
  - Build-dep behavior tied to repo metadata availability and release correctness.
- **Study notes**: Shows cleaner dependency strategy than Alpine/OpenSUSE manual lists; useful for portability analysis.

### `sources/base-system/shadow/share/ansible/roles/ci_run/tasks/fedora.yml`
- **Purpose**: Configure Fedora CI environment with build deps and Fedora-specific workarounds, then build/test/install and export logs.
- **Important symbols/config**:
  - Python bootstrap: `dnf install -y python3 python3-dnf` via `raw`.
  - Dependency install via `ansible.builtin.dnf` (`use_backend: dnf4`).
  - Build deps via `dnf builddep -y shadow-utils`; custom `changed_when`.
  - PAM workarounds: copies `/etc/pam.d/chfn` to `newusers` and `chpasswd`.
  - Rich `autogen.sh` feature set: PAM, SELinux, audit, bcrypt/yescrypt, shared libs, etc.; disables some integrations (`--without-sssd`, etc.).
  - Same UID 1000 logic and log fetch pattern.
- **Dependencies**: Fedora DNF + plugins/builddep metadata, PAM file availability, shadow source tree.
- **Integration role**: Fedora config appears closest to full-feature upstream build surface (many compile-time toggles enabled).
- **Risks**:
  - Temporary PAM file cloning may diverge from real service semantics.
  - Feature-heavy configure set increases chance of env-sensitive failures.
  - `ignore_errors` again may hide regressions.
- **Study notes**: Key file for understanding intended “maximal feature” CI coverage and known distro-specific test unblockers.

### `sources/base-system/shadow/share/ansible/roles/ci_run/tasks/main.yml`
- **Purpose**: Dispatcher entrypoint for role tasks.
- **Important symbols/config**:
  - `include_tasks: '{{ distribution }}.yml'`.
- **Dependencies**: Requires `distribution` variable to map exactly to an existing task file basename.
- **Integration role**: Single switchboard that selects distro-specific pipeline implementation.
- **Risks**:
  - Missing/invalid `distribution` causes include failure.
  - No guard/validation/default for unsupported distros.
- **Study notes**: Central coupling point; any new distro support must align naming with this include convention.

### `sources/base-system/shadow/share/ansible/roles/ci_run/tasks/opensuse.yml`
- **Purpose**: Prepare openSUSE CI host, resolve build deps, apply workaround for `/etc/gshadow`, then build/test/install and gather logs.
- **Important symbols/config**:
  - Python bootstrap with `zypper --non-interactive in python3` (`raw`).
  - Package install via `community.general.zypper`.
  - Enables all repos (`zypper mr -ea`) to support `zypper si`.
  - Build deps via `zypper si -d shadow`; custom `changed_when`.
  - Workaround creates `/etc/gshadow` with mode `0000`.
  - `autogen.sh` enables ACL/attr/audit/PAM/SELinux and disables libbsd/libcrack/sssd.
  - Same UID 1000 logic, ignored build errors, log fetch, `login.defs` copy.
- **Dependencies**: `community.general` zypper module, enabled SUSE repos with source/install metadata, source tree at fixed path.
- **Integration role**: openSUSE branch with explicit repo-state manipulation and filesystem workaround before build/test.
- **Risks**:
  - Enabling all repos can affect reproducibility/security posture.
  - `0000` permissions on `/etc/gshadow` may interact with tests/tools unexpectedly.
  - `ignore_errors` can produce false-green pipelines.
- **Study notes**: Most environment-mutating setup among files; likely hotspot for CI flakiness and distro-policy drift.

