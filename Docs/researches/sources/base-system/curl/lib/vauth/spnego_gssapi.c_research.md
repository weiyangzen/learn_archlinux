# Research: sources/base-system/curl/lib/vauth/spnego_gssapi.c

Source group: `group-001349-977d69eb36bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/vauth/cleartext.c`
- Purpose: builds SASL cleartext payloads for `PLAIN`, `LOGIN`, and `EXTERNAL`.
- Important symbols/config: `Curl_auth_create_plain_message`, `Curl_auth_create_login_message`, `Curl_auth_create_external_message`; compiled for IMAP/SMTP/POP3 (and OpenLDAP LDAP) builds.
- Dependencies: `Curl_creds_*` accessors, `curl_maprintf`, `Curl_bufref_set`, `CURL_MAX_INPUT_LENGTH`.
- Integration role: provides raw auth payloads that higher layers typically base64-wrap before protocol send.
- Risks: `LOGIN`/`EXTERNAL` path stores non-owning pointers (`freecb=NULL`), so caller lifetime assumptions must hold.
- Study notes: PLAIN format is `authzid\0authcid\0password`; explicit input-length guard returns `CURLE_TOO_LARGE`.

## `sources/base-system/curl/lib/vauth/cram.c`
- Purpose: generates CRAM-MD5 SASL response (`user + space + HMAC_MD5(challenge)`).
- Important symbols/config: `Curl_auth_create_cram_md5_message`; behind `!CURL_DISABLE_DIGEST_AUTH`.
- Dependencies: `curl_hmac.h` (`Curl_HMAC_MD5`), `curl_md5.h`, `Curl_creds_*`, `Curl_bufref_*`.
- Integration role: used in challenge-response SASL flows after server challenge decode.
- Risks: MD5-based mechanism is legacy/weak by modern standards; still needed for compatibility.
- Study notes: challenge may be empty; output buffer owns allocated response via `curl_free`.

## `sources/base-system/curl/lib/vauth/digest.c`
- Purpose: non-SSPI DIGEST implementation for SASL DIGEST-MD5 and HTTP Digest (MD5/SHA-256/SHA-512-256 variants).
- Important symbols/config: parsing helpers (`Curl_auth_digest_get_pair`, `auth_digest_get_key_value`), SASL builder (`Curl_auth_create_digest_md5_message`), HTTP decode/create (`Curl_auth_decode_digest_http_message`, `Curl_auth_create_digest_http_message`), cleanup (`Curl_auth_digest_cleanup`); excluded when `USE_WINDOWS_SSPI`.
- Dependencies: `curl_md5.h`, `curl_sha256.h`, `curl_sha512_256.h`, `curlx/strparse.h`, `curlx/base64.h`, `rand.h`, dynbuf helpers.
- Integration role: central stateful digest engine (`struct digestdata`) used across retries/nonce-count flows.
- Risks: strict challenge requirements can fail on non-conformant servers; `auth-int` branch hashes empty entity-body (documented limitation for request bodies); digest family includes weak legacy MD5.
- Study notes: DIGEST-MD5 path supports only `algorithm=md5-sess` and `qop=auth`; HTTP path tracks `stale`, `nc`, `cnonce`, and optional `userhash=true`.

## `sources/base-system/curl/lib/vauth/digest.h`
- Purpose: small digest parser interface shared across digest implementations.
- Important symbols/config: `DIGEST_MAX_VALUE_LENGTH`, `DIGEST_MAX_CONTENT_LENGTH`, `Curl_auth_digest_get_pair`.
- Dependencies: `curl_setup.h`; active only when digest auth enabled.
- Integration role: shared contract between `digest.c` and SSPI digest code for `key=value` extraction.
- Risks: fixed max token sizes can truncate/reject oversized directives.
- Study notes: header intentionally minimal; most behavior lives in `digest.c`.

## `sources/base-system/curl/lib/vauth/digest_sspi.c`
- Purpose: Windows SSPI-backed DIGEST-MD5 and HTTP Digest handling.
- Important symbols/config: `Curl_auth_is_digest_supported`, `Curl_auth_create_digest_md5_message`, `Curl_override_sspi_http_realm`, HTTP decode/create/cleanup; built with `USE_WINDOWS_SSPI && !CURL_DISABLE_DIGEST_AUTH`.
- Dependencies: SSPI APIs (`QuerySecurityPackageInfo`, `AcquireCredentialsHandle`, `InitializeSecurityContext`, `MakeSignature`), `Curl_create_sspi_identity`, digest parser helper.
- Integration role: replaces portable digest crypto/parsing steps with OS security provider token exchange.
- Risks: many handle/buffer lifetime paths; auth failures often surface as generic SSPI errors.
- Study notes: HTTP path caches SSPI context and invalidates it when credentials change (`Curl_creds_same`/`Curl_creds_link`).

## `sources/base-system/curl/lib/vauth/gsasl.c`
- Purpose: wrapper for libgsasl client-side SASL mechanisms.
- Important symbols/config: `Curl_auth_gsasl_is_supported`, `Curl_auth_gsasl_start`, `Curl_auth_gsasl_token`, `Curl_auth_gsasl_cleanup`; requires `USE_GSASL` and libgsasl >= 1.6.0.
- Dependencies: `<gsasl.h>`, curl creds/bufref utilities, trace logging.
- Integration role: provides mechanism-agnostic SASL stepping where libgsasl handles mechanism internals.
- Risks: runtime mechanism availability differs by libgsasl build; error mapping is coarse (`BAD_CONTENT_ENCODING` on step failure).
- Study notes: newer libgsasl versions return status on property set; code handles both old/new API behavior via version guards.

## `sources/base-system/curl/lib/vauth/krb5_gssapi.c`
- Purpose: Kerberos V5 SASL (GSSAPI) implementation using generic GSS-API.
- Important symbols/config: `Curl_auth_create_gssapi_user_message`, `Curl_auth_create_gssapi_security_message`, `Curl_auth_cleanup_gssapi`; built with `HAVE_GSSAPI && USE_KERBEROS5`.
- Dependencies: `curl_gssapi.h`, `curl_sasl.h`, GSS functions (`gss_import_name`, `gss_unwrap`, `gss_wrap`), SPN builder.
- Integration role: runs token exchange and final security-layer negotiation for RFC4752.
- Risks: rejects malformed/empty tokens hard; supports only `no security layer` (`GSSAUTH_P_NONE`), so no integrity/confidentiality layer negotiation.
- Study notes: final security message is 4-byte layer/max-size plus optional authzid, then wrapped via GSS.

## `sources/base-system/curl/lib/vauth/krb5_sspi.c`
- Purpose: Kerberos V5 SASL via Windows SSPI.
- Important symbols/config: same high-level APIs as GSSAPI variant; compiled with `USE_WINDOWS_SSPI && USE_KERBEROS5`.
- Dependencies: SSPI context/credential APIs, `EncryptMessage`/`DecryptMessage`, `QueryContextAttributes(SECPKG_ATTR_SIZES)`.
- Integration role: Windows-native handshake/state machine for SASL GSSAPI flows.
- Risks: complex multi-buffer wrap/unwrap logic and memory choreography; failures return generic auth/content errors.
- Study notes: also enforces only non-encrypted security layer (`KERB_WRAP_NO_ENCRYPT`) during SASL security negotiation.

## `sources/base-system/curl/lib/vauth/ntlm.c`
- Purpose: portable (non-SSPI) NTLM Type1/Type2/Type3 implementation.
- Important symbols/config: NTLM flag definitions, `Curl_auth_decode_ntlm_type2_message`, `Curl_auth_create_ntlm_type1_message`, `Curl_auth_create_ntlm_type3_message`, `Curl_auth_cleanup_ntlm`; enabled by `USE_NTLM && !USE_WINDOWS_SSPI`.
- Dependencies: `curl_ntlm_core.h` crypto primitives, `rand.h`, endian helpers.
- Integration role: builds/consumes raw NTLM blobs for protocols using NTLM auth.
- Risks: legacy protocol with known cryptographic weaknesses; fallback to NTLMv1 path when NTLM2 key negotiation unavailable; fixed `NTLM_BUFSIZE` requires careful bounds checks.
- Study notes: parses domain from `Domain\User` or `Domain/User`; uses fixed workstation name `"WORKSTATION"` to avoid local hostname leakage.

## `sources/base-system/curl/lib/vauth/ntlm_sspi.c`
- Purpose: NTLM auth using Windows SSPI token generation.
- Important symbols/config: support probe + type1/type2/type3 + cleanup APIs; `USE_WINDOWS_SSPI && USE_NTLM`.
- Dependencies: SSPI credential/context APIs, optional endpoint bindings (`SECPKG_ATTR_ENDPOINT_BINDINGS`) for IIS extended protection.
- Integration role: OS-managed NTLM negotiation, storing tokens/context in `struct ntlmdata`.
- Risks: context/token reuse and cleanup ordering are critical; SSPI status handling can hide root causes behind auth error.
- Study notes: type3 uses stored type2 token and optional channel bindings from Schannel SSL context.

## `sources/base-system/curl/lib/vauth/oauth2.c`
- Purpose: creates SASL OAuth bearer initial responses (`OAUTHBEARER` and `XOAUTH2` forms).
- Important symbols/config: `Curl_auth_create_oauth_bearer_message`, `Curl_auth_create_xoauth_bearer_message`; compiled for mail/LDAP-capable builds.
- Dependencies: `Curl_creds_user`, `Curl_creds_oauth_bearer`, `curl_maprintf`, `Curl_bufref_set`.
- Integration role: converts configured bearer token + user (+host/port for OAUTHBEARER) into wire-format control-A delimited payloads.
- Risks: no escaping/validation of user/token fields in formatter; assumes upstream sanitization.
- Study notes: port field omitted for `0` or `80`, included otherwise.

## `sources/base-system/curl/lib/vauth/spnego_gssapi.c`
- Purpose: SPNEGO (Negotiate) using GSS-API.
- Important symbols/config: decode (`Curl_auth_decode_spnego_message`), encode (`Curl_auth_create_spnego_message`), cleanup; built with `HAVE_GSSAPI && USE_SPNEGO`.
- Dependencies: `curlx/base64`, `curl_gssapi.h`, optional channel binding data (`GSS_C_CHANNEL_BOUND_FLAG` path), SPN builder/import.
- Integration role: manages iterative negotiate tokens and keeps `nego->context/status/output_token`.
- Risks: if auth already completed but server challenges again, code fails closed (`LOGIN_DENIED`); empty challenge handling strict.
- Study notes: `create_spnego_message` only base64-encodes previously generated token; decode step owns protocol progression.

## `sources/base-system/curl/lib/vauth/spnego_sspi.c`
- Purpose: SPNEGO (Negotiate) via Windows SSPI.
- Important symbols/config: same decode/create/cleanup API set as GSSAPI variant; `USE_WINDOWS_SSPI && USE_SPNEGO`.
- Dependencies: SSPI package/context/credential APIs, base64 helpers, optional endpoint bindings from Schannel, delegation flags from `data->set.gssapi_delegation`.
- Integration role: Windows-native Negotiate token loop with persisted context and output token buffers.
- Risks: channel-binding and delegation behavior depend on platform/server support; SSPI errors propagate as generic auth failures.
- Study notes: `create` just base64-encodes `output_token[0..output_token_length)` populated by decode/init step.

## `sources/base-system/curl/lib/vauth/vauth.c`
- Purpose: shared auth utility layer and per-connection auth-state object lifecycle.
- Important symbols/config: SPN builders (`Curl_auth_build_spn` portable/SSPI variants), host/origin auth policy checks, meta get/remove helpers for NTLM/KRB5/GSASL/SPNEGO with destructors.
- Dependencies: `creds.h`, `url.h`, `curlx/multibyte.h`, connection metadata APIs (`Curl_conn_meta_get/set/remove`).
- Integration role: glue between protocol state machines and mechanism-specific modules; centralizes allocation/cleanup of auth structs.
- Risks: meta-key mismatch bugs would leak or mix auth state; policy helper must match redirect/cross-origin security expectations.
- Study notes: `Curl_auth_allowed_to_origin` enforces same-origin auth forwarding unless `allow_auth_to_other_hosts` is enabled.

## `sources/base-system/curl/lib/vauth/vauth.h`
- Purpose: primary internal auth interface and mechanism data-structure definitions.
- Important symbols/config: prototypes for all auth builders/decoders/cleanup routines; compile-time guards for DIGEST/NTLM/KERBEROS/GSASL/SPNEGO; meta key constants.
- Dependencies: `bufref.h`, `curlx/dynbuf.h`, `urldata.h`, and SSPI headers when enabled.
- Integration role: contract unifying all `vauth/*.c` implementations and callers in protocol/auth orchestration code.
- Risks: heavy conditional struct layout means ABI/field assumptions must always follow the same compile flags.
- Study notes: includes platform-split struct members (`ntlmdata`, `kerberos5data`, `negotiatedata`) and helper macros (e.g., `GSS_ERROR` on SSPI).

