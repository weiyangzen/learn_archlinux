# Folder Research: sources/security/gnutls/fuzz

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 43
- Recursive files: 6168
- Direct child folders: 36

## Direct Child Folders

- `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_base64_encoder_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_client_rawpk_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_dn_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_handshake_client_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_handshake_server_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_ocsp_resp_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_ocsp_resp_parser_fuzzer.repro`
- `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.repro`
- `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_pkcs8_key_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.repro`
- `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.repro`
- `sources/security/gnutls/fuzz/gnutls_reverse_idna_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_server_rawpk_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.repro`
- `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_srp_server_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.repro`
- `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.repro`
- `sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.repro`
- `sources/security/gnutls/fuzz/gnutls_x509_verify_fuzzer.in`
- `sources/security/gnutls/fuzz/gnutls_x509_verify_fuzzer.repro`

## Direct File Signals

### `sources/security/gnutls/fuzz/Makefile.am`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/README-adding-traces.md`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/README.md`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/certs.h`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/fuzzer.h`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/get_all_corpora`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/get_ossfuzz_corpora`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_base64_decoder_fuzzer.dict`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_base64_encoder_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_client_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_client_rawpk_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_dn_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_handshake_client_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_handshake_server_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_ocsp_req_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_ocsp_resp_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_pkcs7_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_pkcs8_key_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_private_key_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_psk_client_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_reverse_idna_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_server_rawpk_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_set_trust_file_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_srp_client_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_srp_server_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_x509_crq_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_x509_parser_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_x509_verify_fuzzer.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/handshake.h`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/main.c`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/mem.h`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/psk.h`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/run-afl.sh`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/run-clang.sh`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/srp.h`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/view-coverage.sh`

- Status: `OK`
- Source group: `group-026542-f957d11d4a24`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
