# Research: sources/base-system/iwd/autotests/misc/secrets/eap-user.text

Source group: `group-003379-12c66c703032`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/misc/secrets/eap-user.text`

### Purpose
Static credential/method mapping used by iwd autotests for EAP user lookup. It enumerates test identities and associates each with an EAP method, optional password, and optional phase marker.

### Important symbols / configuration
- Row shape (as observed):  
  `"identity"` `<EAP-METHOD>` `["Password"]` `[2]`
- Methods covered:
  - SIM-family: `SIM`, `AKA`, `AKA'`
  - Password/challenge methods: `MSCHAPV2`, `PWD`, `MD5`, `GTC`
  - Tunneled methods and variants: `TLS`, `TTLS`, `PEAP`, `PEAP [ver=0]`, `PEAP [ver=1]`, `TTLS-CHAP`, `TTLS-MSCHAP`, `TTLS-MSCHAPV2`, `TTLS-PAP`
- Phase handling:
  - `# Phase 1 users` block for outer auth identities.
  - `# Phase 2` entries tagged with `[2]` (inner auth lookup context).
- Wildcard fallback:
  - `*    PEAP,TTLS`
  - Explicitly documented as a stopgap due to hostapd reauth lookup behavior.

### Dependencies
- Consumed by iwd autotest secret/user lookup logic (parser for this file format).
- Behavior is coupled to hostapd in test environment (comment references hostapd phase1 lookup issue).

### Integration role
Acts as a shared fixture in `autotests/misc/secrets`, enabling deterministic EAP auth/reauth test scenarios across multiple methods and phase combinations, including outer/inner method routing.

### Risks
- Plaintext test passwords (`"Password"`) are intentional but sensitive if reused elsewhere.
- Duplicate identity reuse across phases (e.g., SIM entry appears with and without `[2]`) can mask lookup bugs if parser precedence is unclear.
- Wildcard `* PEAP,TTLS` may hide regressions by allowing broad matches instead of strict identity-method binding.
- Format appears whitespace/quote sensitive; parser fragility risk if edited inconsistently.

### Study notes
- Verify parser precedence: exact identity vs wildcard, and phase-specific (`[2]`) vs non-phase entries.
- Confirm how `PEAP [ver=0/1]` is interpreted by secret lookup and test harness.
- Track upstream hostapd fix status; remove wildcard workaround when possible to tighten test fidelity.

