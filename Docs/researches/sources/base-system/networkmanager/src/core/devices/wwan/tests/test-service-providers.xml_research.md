# Research: sources/base-system/networkmanager/src/core/devices/wwan/tests/test-service-providers.xml

Source group: `group-003962-b7082b5bd915`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/devices/wwan/tests/test-service-providers.c`

**Purpose**
- GLib unit test for `nm_service_providers_find_gsm_apn()`, validating success, no-match, and missing-file behavior for GSM APN lookup.

**Important Symbols / Configuration**
- `test_positive_cb()`: asserts successful parse/match for MCC/MNC `"13337"` and checks returned APN/auth/DNS/gateway fields.
- `test_negative_cb()`: expects `NM_UTILS_ERROR` with code `NM_UTILS_ERROR_UNKNOWN` when lookup has no provider match (`"78130"`).
- `test_nonexistent_cb()`: expects `G_IO_ERROR` with code `G_IO_ERROR_AGAIN` for missing XML file.
- `test_positive()`, `test_negative()`, `test_nonexistent()`: each creates a `GMainLoop`, calls async lookup, runs loop until callback quits.
- `main()`: registers tests under:
  - `/service-providers/positive`
  - `/service-providers/negative`
  - `/service-providers/nonexistent`
- Uses `NM_BUILD_SRCDIR/.../test-service-providers.xml` for fixture path in positive/negative tests.

**Dependencies**
- Internal: `nm-service-providers.h`, `nm-default-daemon.h`, `nm-test-utils-core.h`.
- Runtime/test framework: GLib (`GMainLoop`, `g_test_add_func`, `GError`, `GSList` assertions).

**Integration Role**
- Acts as regression coverage for WWAN service-provider database parsing and APN selection behavior in NetworkManager core device stack.

**Risks / Fragility**
- DNS assertion order is opposite of XML declaration (`192.0.2.2` then `192.0.2.1`), implying ordering behavior in parser/list construction; tests are brittle if internal list-order semantics change.
- Error-code expectations are strict and may fail if error mapping evolves (especially `G_IO_ERROR_AGAIN` for nonexistent file).

**Study Notes**
- `"13337"` likely represents concatenated `mcc="133"` + `mnc="37"` from fixture XML.
- Async callback contract appears “single callback with either data or error,” with caller responsible for owning event loop lifecycle.

---

## FILE: `sources/base-system/networkmanager/src/core/devices/wwan/tests/test-service-providers.xml`

**Purpose**
- Fixture XML providing controlled service-provider/APN data for unit tests of GSM APN lookup.

**Important Symbols / Configuration**
- Root: `<serviceproviders format="2.0">`, DTD `serviceproviders.2.dtd`.
- Countries:
  - `code="feh"`: provider `Sophia`, network `666/999`, internet APN `access.example.com`.
  - `code="meh"`: provider `Demiurge` with networks `133/37` and `133/666`; includes:
    - MMS APN (`usage type="mms"`) with MMS-specific fields.
    - Internet APN `gprs.example.com` with username/password, DNS, gateway, `authentication method="pap"`.
    - Second internet APN `second.example.com`.
  - Additional provider `Personal` under `meh`, network `666/999`.
- Test-critical values:
  - Positive match data: APN `gprs.example.com`, user `praise`, pass `santa`, gateway `192.0.2.3`, auth `pap`, DNS `192.0.2.1` and `192.0.2.2`.

**Dependencies**
- Consumed by `test-service-providers.c` via `nm_service_providers_find_gsm_apn()`.
- Constrained by `serviceproviders.2.dtd` schema expectations.

**Integration Role**
- Encodes multi-provider, multi-network, and multi-APN scenarios to exercise APN filtering (internet vs MMS), credential extraction, and field parsing.

**Risks / Fragility**
- Fixture includes multiple APNs and multiple providers; selection logic changes could alter which APN is returned for the same MCC/MNC.
- DNS element order may be interpreted differently by parser implementation; tests depend on current observed output order.

**Study Notes**
- Data intentionally mixes internet and MMS APNs to verify correct usage filtering.
- Presence of two `network-id` entries under one provider is useful for confirming MCC/MNC matching breadth.

