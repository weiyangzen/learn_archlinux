# Research: sources/base-system/glibc/resolv/tst-leaks2.root/etc/nsswitch.conf

Source group: `group-002566-3ce118fef898`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/resolv/tst-leaks2.root/etc/hosts`

- **Purpose:** Provides a deterministic local hostname mapping for the `tst-leaks2` test root.
- **Key configuration/symbols:**  
  - `192.0.2.1 www.gnu.org`  
  - Uses `192.0.2.0/24` (TEST-NET-1), a documentation/test-only range, avoiding real routable dependency.
- **Dependencies:** Read by libc name resolution path when `hosts` lookup includes `files` (via NSS).
- **Integration role:** Ensures lookups of `www.gnu.org` resolve from local test data, not external DNS, helping isolate resolver/leak behavior under test.
- **Risks/edge cases:**  
  - If other NSS sources are enabled, resolution might bypass or supplement this entry.  
  - If test code expects IPv6 or multiple records, this single IPv4 entry may be insufficient.
- **Study notes:** This file is intentionally minimal; it exists to make hostname resolution reproducible inside the test root.

## `sources/base-system/glibc/resolv/tst-leaks2.root/etc/nsswitch.conf`

- **Purpose:** Constrains host lookup policy for the test environment.
- **Key configuration/symbols:**  
  - `hosts: files`  
  - Only `files` backend is used for host resolution.
- **Dependencies:** NSS dispatch in glibc; specifically the `files` service/module behavior for host queries.
- **Integration role:** Prevents DNS/network-based resolution during `tst-leaks2`, forcing `/etc/hosts`-only lookup to reduce nondeterminism and isolate memory/resource-leak checks.
- **Risks/edge cases:**  
  - Missing `dns` here means tests do not exercise resolver network paths.  
  - Test behavior may diverge from real systems where `hosts: files dns` is common.
- **Study notes:** Together with the local `hosts` file, this creates a tightly controlled resolution environment suited for leak-focused tests rather than full resolver-path coverage.

