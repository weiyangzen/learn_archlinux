# Research: sources/security/gnutls/tests/nist-pkits/pkits_test_list_generator.tgz

Source group: `group-026724-196584d0c4e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/tests/nist-pkits/pkits_test_list_generator.tgz`

- **Purpose**: Bundled NIST PKITS helper tool (source + Glade UI) used by GnuTLS PKITS tests to generate an HTML test matrix and, after local patching, execute per-test checks through `gnutls_test_entry`.
- **Archive contents (observed)**: `pkits_test_list_generator/` with `src/{main.c,interface.c,interface.h,callbacks.c,callbacks.h,generate_html.c,generate_html.h,Makefile,IMPLEMENTATION_NOTES,...}` and a Glade file.

- **Important symbols/configuration**:
- `generate_html.c` owns capability flags (global `int`s) such as `DSA_signature`, `nameConstraints_*`, `DeltaCRLs`, `policyMappings`, etc.
- `struct path_validation_input` encodes trust anchor, EE cert/message/pkcs12, policy set, and policy-inhibit knobs.
- Result constants: `VALID`, `INVALID_PATH`, `REVOKED`, `STATUS_UNKNOWN`.
- Core functions: `get_title()`, `print_header()`, `print_test_entry()`, `print_notest_entry()`, `print_trailer()`, `generate_HTML(file_name)`.
- GTK UI wiring: `callbacks.c` toggle handlers mutate globals and refresh label `PVM_type`; `on_SaveButton_clicked` calls `generate_HTML(...)`.
- Build config in bundled `Makefile` originally used `gtk-config`; repo patch switches to `pkg-config ... gtk+-2.0`/`gdk-2.0`/`atk`.

- **Dependencies**:
- GTK/Glade-generated C UI (`gtk/gtk.h`, generated `interface.c`).
- Standard C runtime (`stdio`, `stdlib`, `string`).
- Repo test harness shell tools: `tar`, `patch`, `make`, `unzip`.
- Patched behavior depends on external helper binary `./gnutls_test_entry` and temp file `out.txt`.

- **Integration role in repo**:
- `tests/nist-pkits/pkits_test` extracts this tarball, applies `pkits_test_list_generator.patch`, builds `pkits_test_list_generator/src/PKITS_test_list_generator`, then runs it.
- README documents this as an interactive step to produce HTML (sample: `gnutls-nist-tests.html`) and notes linkage to chain validation scripts/tools.

- **Risks / maintenance concerns**:
- Interactive GUI requirement is unfriendly to headless/CI automation.
- Very old GTK/Glade code style (`gtk_exit`, globals everywhere) increases porting friction.
- Toggle handlers flip globals by inversion, not by reading widget state; can desync if signals fire unexpectedly.
- Patched `print_test_entry()` uses `system(...)` and fixed temp file `out.txt` (command-execution surface, race/clobber risk, brittle I/O path).
- Hardcoded large test table in `generate_html.c` is difficult to audit/update; logic and data are tightly coupled.

- **Study notes**:
- Treat this tarball as a vendored legacy test utility, not core library code.
- To understand expected behavior, read together: `IMPLEMENTATION_NOTES`, `pkits_test_list_generator.patch`, and `tests/nist-pkits/pkits_test`.
- `get_title()` is the feature-profile classifier (Enterprise vs Bridge-Enabled + CRL/DSA capability suffixes), while `generate_HTML()` is the PKITS test catalog/decision engine.

