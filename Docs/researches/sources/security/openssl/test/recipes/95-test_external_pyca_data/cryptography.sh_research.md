# Research: sources/security/openssl/test/recipes/95-test_external_pyca_data/cryptography.sh

Source group: `group-027216-7f60dbcd87e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/95-test_external_pyca_data/cryptography.sh`

### Purpose
Runs OpenSSL external compatibility testing against the Python `cryptography` project (PyCA), using the locally built OpenSSL binaries/libraries/headers instead of system ones. It validates integration by building `cryptography` in a fresh virtualenv and executing its test suite (including Wycheproof vectors).

### Important Symbols / Configuration
- `set -e`, `set -x`: fail fast and trace commands.
- Paths derived from build/source roots:
  - `O_EXE=\`pwd\`/$BLDTOP/apps`
  - `O_BINC=\`pwd\`/$BLDTOP/include`
  - `O_SINC=\`pwd\`/$SRCTOP/include`
  - `O_LIB=\`pwd\`/$BLDTOP`
- Environment wiring:
  - `PATH=$O_EXE:$PATH` to prefer just-built `openssl` CLI.
  - `LD_LIBRARY_PATH=$O_LIB:$LD_LIBRARY_PATH` to prefer just-built shared libs.
- Version check/report:
  - `OPENSSL_VERSION=$(openssl version | cut -f 2 -d ' ')`
- Python env lifecycle:
  - creates/removes `venv-cryptography`
  - upgrades `pip`
- Build/install flags for binding against local OpenSSL:
  - `LDFLAGS="-L$O_LIB"`
  - `CFLAGS="-I$O_BINC -I$O_SINC "`
  - `pip install .[test]`
- Test execution:
  - `pytest -n auto tests --wycheproof-root=../wycheproof`
- Diagnostics:
  - `ldd $(find ../venv-cryptography/lib/ -iname '*.so')` prints shared library link targets.

### Dependencies
- Shell tools: `openssl`, `cut`, `find`, `ldd`, `rm`.
- Python tooling: `python -m venv`, `pip`, `pytest`.
- PyCA repository expected at `$SRCTOP/pyca-cryptography`.
- Wycheproof data expected at `$SRCTOP/wycheproof`.
- `pytest-xdist` implied by `-n auto` (typically included via `.[test]` extras).

### Integration Role
This script is a test recipe in OpenSSL’s external test pipeline (`95-test_external_pyca_data`). It acts as an interoperability gate: ensures third-party Python crypto bindings and their tests function against the OpenSSL build artifacts under test, not only against a host-installed OpenSSL.

### Risks / Fragility
- Linux-centric assumption: uses `LD_LIBRARY_PATH` and `ldd`; portability issues on macOS/Windows.
- Relies on `BLDTOP`, `SRCTOP`, and directory layout being correct.
- `rm -rf venv-cryptography` in repo root is destructive if path assumptions are wrong.
- `pip install -U pip` and unpinned dependencies reduce reproducibility.
- `find ... '*.so'` can expand to large arg lists or fail oddly if no matches.
- `pytest -n auto` can introduce nondeterminism/resource pressure in constrained CI.

### Study Notes
- Key mechanism to study: forcing extension module builds to consume local OpenSSL via compile/link flags plus runtime loader path.
- `ldd` output is the main proof point for correct linkage during debugging.
- Useful as a template for other external-consumer integration tests: isolate env, point toolchain to build outputs, run upstream test suite, clean up.

