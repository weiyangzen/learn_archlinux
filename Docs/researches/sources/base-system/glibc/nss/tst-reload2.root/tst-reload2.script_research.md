# Research: sources/base-system/glibc/nss/tst-reload2.root/tst-reload2.script

Source group: `group-002509-49634ada0826`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-reload2.root/tst-reload2.script`

**Purpose**
- Root-side setup script for `tst-reload2` in glibc NSS tests.
- Copies two test NSS shared objects into a target library directory under canonical NSS sonames (`.so.2`), likely to make them discoverable by NSS module loading logic during reload behavior testing.

**Important symbols / configuration**
- `su`: indicates the script expects privilege escalation / root context before file installation.
- `$B`: source base path (appears to point to build artifacts).
- `$L`: destination library path (appears to be runtime library directory used by the test environment).
- Installed filenames:
  - `libnss_test1.so` -> `libnss_test1.so.2`
  - `libnss_test2.so` -> `libnss_test2.so.2`

**Dependencies**
- Built test modules must already exist at:
  - `$B/nss/libnss_test1.so`
  - `$B/nss/libnss_test2.so`
- Destination directory `$L` must exist and be writable by the elevated user.
- Test harness must define `$B` and `$L` correctly.

**Integration role**
- Prepares NSS plugin binaries in expected soname form so later test steps can trigger module resolution/reload paths against controlled test modules.
- Acts as environment staging, not test logic itself.

**Risks / failure modes**
- `su` may fail or block in non-interactive environments.
- Incorrect `$B`/`$L` can silently stage wrong artifacts or fail with missing files.
- Copying into shared library locations can contaminate environment if cleanup/isolation is weak.
- No explicit error handling in this snippet; failures rely on surrounding harness behavior.

**Study notes**
- Confirm where `$B` and `$L` are defined in the test framework.
- Check companion scripts/tests for cleanup to avoid stale `libnss_test*.so.2`.
- Compare with other `tst-reload*` scripts to understand module swap/reload sequencing.

