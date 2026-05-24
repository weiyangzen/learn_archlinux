# Research: sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/085eb97d40b2f47521c6bee7af2a3dda5681ab07

Source group: `group-026545-e5345277e976`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/002432133028e6bdfcdcfd4b008eb7e80aac91c3`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1055 bytes; record-bytes: 0x16=38, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0053a77d9843fe602ebac5461839499ede3b9d71`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=770 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/00ea40761ce11e769f1817a04b3d3f7dcc0ab4571cf0df3b67ab7e1005e9e7a8`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=671 bytes; record-bytes: 0x16=2, 0x15=1, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/015256ec186d825ddd0d2bf160b6689abce95d1e`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=610 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/022dc6673cd952e8b6549b310c6149cf75faaa25`
- **Purpose:** Burst of alert-style records to exercise alert state machine and loop bounds.
- **Important symbols/config:** size=113 bytes; record-bytes: 0x16=1, 0x15=9, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/02545e9d8fc6abcbfc1be9ae4fdca4f00b5f189a`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=390 bytes; record-bytes: 0x16=65, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0346790568d241e95ac4245f7136d28ca4365937`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1347 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/036c4f60f9cd017b135c0c4875991af98ac03c90`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=7 bytes; record-bytes: 0x16=0, 0x15=1, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/03ba650c2c0421b24f59ababb9b41f06cb73a756`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=524 bytes; record-bytes: 0x16=29, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/03f035685963c8a83d9345dad676ea0b6d59e2e4`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=90 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/04929a209140cdbbf33123e17fea80f4ffb8b149`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=120 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/049e4b0ee719aac950b194acbcbcb6b126613fbb`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=64 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/063753fef098f84adf36c8df54fbc1eb2b7bd4f5`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=3160 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/071e73232b16b805b50a23b09a82ca8394b1dabd`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1759 bytes; record-bytes: 0x16=4, 0x15=1, 0x17=2, 0x14=2; markers: RSA OID, DER/X.509 markers; repeat: 'B' x32
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/075c12272d2e7c3b9dacac07ea89f69c76d8968f`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=736 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/07b919fba4f519475d6a325bb0835a0b3fa7490f`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=6 bytes; record-bytes: 0x16=0, 0x15=1, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/085eb97d40b2f47521c6bee7af2a3dda5681ab07`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=7962 bytes; record-bytes: 0x16=11, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: '0' x128
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/08716f790be819321ba8515d43d595aeb4279f62`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=1163 bytes; record-bytes: 0x16=194, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/08b225d3473cbae8d0c6493bac77b9dabdca2973`
- **Purpose:** Certificate-handshake corpus with heavy ASCII `0` padding/corruption for ASN.1 robustness.
- **Important symbols/config:** size=1031 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: '0' x257
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/08f223bf2a0ab5c7561e2beaf78b4f8303ed57f5`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=544 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/09672e6134047f58e2d05add7c663a8fd2eb8fcb`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=717 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0a2ed2475f75ad29d7644b5e89065841bfff0f3f`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=51 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0a404a4f31bd20d000178541e95c679d0f4d75ec`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1670 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0a786adadfa7d748b519f7b77a9a76b74edf9fd4`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=544 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0b397347ea69e46bda492d21d1e37318f23d3a4e`
- **Purpose:** Burst of alert-style records to exercise alert state machine and loop bounds.
- **Important symbols/config:** size=155 bytes; record-bytes: 0x16=1, 0x15=15, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0b6adcffdbdc259dfd95b484d0cadbe329a404bd`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=610 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0b8cbc136eb6882e48ce9f3688ed843f15eaf262`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=87 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0cc5d698ce7c1d73ab56832275bf1c6ed205e9d9`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=509 bytes; record-bytes: 0x16=85, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0d082a8551836eb158684927c44193f9e35ab532`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=582 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0d15f422a66f6544d8b5a3a67bce97f7a9093a80`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1366 bytes; record-bytes: 0x16=5, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0d75747299811443069d4ee133b325b16f245139`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1599 bytes; record-bytes: 0x16=10, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0d9f28575d78eeb1da9c00dae452e41ca1ee3bb6`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=826 bytes; record-bytes: 0x16=42, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0e1815972aa10e92b4967335625261ccd58082e8`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=64 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/0f1f96c313717731b2833104b837e6457550083f`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=800 bytes; record-bytes: 0x16=2, 0x15=19, 0x17=1, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: 'B' x9
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/107a0c2096ac07dee4450277377b7324dd5bc864`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=669 bytes; record-bytes: 0x16=3, 0x15=15, 0x17=0, 0x14=0; markers: RSA OID, EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** alert-loop / CPU spin risk; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/10874d695c193397f66bf69bd0370683543f64d2`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=97 bytes; record-bytes: 0x16=16, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/108ac0b104c4f017c6927b3fde577c0e1538b13a`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=53 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/10ae19aad866d132535c3c6cd463fa80ae982610`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=696 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/10cbd4a78384d5dbc8c5a93481ddb7e8a84fd42d`
- **Purpose:** ClientHello-like seed carrying `DOWNGRD` marker to stress version-downgrade handling.
- **Important symbols/config:** size=120 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; marker: DOWNGRD
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Targets downgrade sentinel and version-negotiation logic in pre-auth handshake.
- **Risks:** version-check regression around downgrade marker
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/120778ce65c0ce0b9b2b16df2f53afb2d2a7e436`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=491 bytes; record-bytes: 0x16=3, 0x15=9, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1214f073742ce436b6bc8ad3ef2d0742860ce02c`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=685 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/12557fda3e0ce47ba95b3f1a62b250c07e9ea423`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=1346 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/12842f2e7746f97f86879941dbd4efdd6da9a874`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=7 bytes; record-bytes: 0x16=0, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/12df4c6e9677aaed45c35b17c32c5e82cf9eec6b`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=3492 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/131b9137b4566bbf832cd3f8151fe26224da1225`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=544 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/134165a3b32256cbe5d141869293d84f2ea22723`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1032 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/13c1d5a9f4c354e6ade34d4183bbacc571fa00f4`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=47 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/13e72bf3d42e3511d0f1e2e1c5208751e24ab2a9`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=452 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=1, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/13faae2115b35f75673968462a217a96ecbf4f94`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=49615 bytes; record-bytes: 0x16=114, 0x15=8, 0x17=2, 0x14=9; markers: RSA OID, EC OID, EdDSA OID, DER/X.509 markers; repeat: '0' x128
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** alert-loop / CPU spin risk; length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/13ffccae1f6022db7b7dfa8acba5c179f7bf3358`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=1471 bytes; record-bytes: 0x16=131, 0x15=1, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1448f74d6e77c5718918d759beefbc5664c4f94c`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=669 bytes; record-bytes: 0x16=25, 0x15=3, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/144adbb4eae63259425ddebc3f8fe615a574906a`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=325 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/14640518f7a85f0add0fb813d61a677e27f2f11e`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=934 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: '0' x43
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/14a625e5df60a702aa5635a382b86ad5c21d5978`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=2252 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=1, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/14d42fb2e70fa43af00e7a2cbdb6d146e3f48c8e`
- **Purpose:** Burst of alert-style records to exercise alert state machine and loop bounds.
- **Important symbols/config:** size=168 bytes; record-bytes: 0x16=1, 0x15=17, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/14fc868742efaf55e54eac8e61d6469af28da3a3`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=3601 bytes; record-bytes: 0x16=7, 0x15=1, 0x17=1, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/154fffe0506cbca4b8e7f90cdaf7756ac5bbfd71`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1003 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1578b1bb8d187af6e2997bffad3e7526c11892ec`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1156 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/15bf7bbc968aca5a76fcee14f61e5f8f3a034ddc`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=431 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1688b37efb8ed6f72fd3b78c6ebf800e72144457`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1345 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/171dba30cd2d12d89a5787c7cd32b453216fb6f9`
- **Purpose:** Certificate-handshake corpus with heavy ASCII `0` padding/corruption for ASN.1 robustness.
- **Important symbols/config:** size=1049 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers; repeat: '0' x181
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/17910532a6fee1c36b668dc66e8372a933a84294`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=540 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/17ea220756b7d90f4307f1385dc88d303b3f84b2`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=690 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/17f2c79b4dfa1a093ccbfcc24103fd9e3d1f6f23`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=177 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1801c59754753a82bca1f05b25e32e837fda6a2d`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=2399 bytes; record-bytes: 0x16=7, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/18057e0f9a7bf160d1950eeca5c8ca4654e36cf1`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1055 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/186c64cadd74cc7803a2df06ae23eadcca509673`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=1347 bytes; record-bytes: 0x16=3, 0x15=1, 0x17=1, 0x14=1; markers: RSA OID, DER/X.509 markers; repeat: 'B' x32
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/18acd3e45ae970eb8c17fdd3f57cc6509e67fd61`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=874 bytes; record-bytes: 0x16=6, 0x15=1, 0x17=1, 0x14=1; markers: EC OID, DER/X.509 markers; repeat: 'B' x32
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/18d558a08dc869a93c3450edfbed5080d9389cb5`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=3156 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1907c8173e076a71d46bb3747c46b159e6f5eb4f`
- **Purpose:** ClientHello-like seed carrying `DOWNGRD` marker to stress version-downgrade handling.
- **Important symbols/config:** size=48 bytes; record-bytes: 0x16=2, 0x15=1, 0x17=0, 0x14=0; marker: DOWNGRD
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Targets downgrade sentinel and version-negotiation logic in pre-auth handshake.
- **Risks:** version-check regression around downgrade marker
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1979e411d76c7f9174b445c268a5da431a9290c2`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=424 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/197bfc54bca18550d64e5165253813a99e8838cb`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=64 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/199ce4e9cf3f1aeb5a8e1d05ff693cff8056ff6d`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=153 bytes; record-bytes: 0x16=25, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/19d19905b73c4bffec6de8db92e8c10e5dbf9252`
- **Purpose:** Burst of alert-style records to exercise alert state machine and loop bounds.
- **Important symbols/config:** size=79 bytes; record-bytes: 0x16=0, 0x15=10, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/19efaa36973a3811bd0a6128295510955313eebd`
- **Purpose:** Burst of alert-style records to exercise alert state machine and loop bounds.
- **Important symbols/config:** size=69 bytes; record-bytes: 0x16=1, 0x15=3, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1a2aff65bee0d53fb6a58175790eba98ce85da22`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=7 bytes; record-bytes: 0x16=0, 0x15=2, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1a6856542dc604064f2d7fa392e0983c03847626`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=604 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1aa4c8680f4bcf9d8c1475d0919a6be2bc6dea0a`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=192 bytes; record-bytes: 0x16=32, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1b051c35ed28a07295f56244e0a0bf93f418651b`
- **Purpose:** ClientHello-like seed carrying `DOWNGRD` marker to stress version-downgrade handling.
- **Important symbols/config:** size=120 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=1, 0x14=0; marker: DOWNGRD
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Targets downgrade sentinel and version-negotiation logic in pre-auth handshake.
- **Risks:** version-check regression around downgrade marker
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1b81f7ab7a1469bba032816615e2aac214da70d6`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=610 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1b85a9759fdcec5850a33c7893d431c1d54a348f`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=1037 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1b940ccde9e898dde8dee41d21e581fe5bcb3c64`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1088 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1b96d2b1420fc14409e6b0884d13116930ab240f`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=83 bytes; record-bytes: 0x16=1, 0x15=2, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1b9b2a7dc7ffebb979b25863468aef82ec752392`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=120 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1bdbf2162911b391e02f230a6e54ef1dbbb13ea4`
- **Purpose:** ClientHello-like seed carrying `DOWNGRD` marker to stress version-downgrade handling.
- **Important symbols/config:** size=1783 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=7, 0x14=1; marker: DOWNGRD
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Targets downgrade sentinel and version-negotiation logic in pre-auth handshake.
- **Risks:** version-check regression around downgrade marker
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1c550b1fc4893d911efe24752955ff630b583e3e`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=539 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1c63042137d47ffec88253078e99cbc0926bc7c3`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=803 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=2; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1cca3e19bea174a67e958ca9e0b54ccdffffcb01`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=3505 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1cec3cae1f2bfdc1453ee0afd763cab4cf8288bd`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=336 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1d3490969461e53b6226530e3fded18ca8a5c1f5`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=3492 bytes; record-bytes: 0x16=5, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1dd596d4174fdf1b3df58d9f86930a286e63142f`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=340 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1df3895d34d9c81c52f5928994dc0cd0054e55dd`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=593 bytes; record-bytes: 0x16=4, 0x15=25, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1e0c05a962be36889d286f087c3994eff7b18c49`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=327 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1e4a36974fc8a5f293c0ee37aa51a0bdccb8cc83`
- **Purpose:** Certificate-handshake corpus with heavy ASCII `0` padding/corruption for ASN.1 robustness.
- **Important symbols/config:** size=1049 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers; repeat: '0' x71
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1ef637a6a866dd32e98a54e988f4eb609c148ca5`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=90 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/1f54287e6210d25f9521eac102742a7e7286394b`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=431 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2070454f2b8d3ce6bb585c05c638774c86968553`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1852 bytes; record-bytes: 0x16=9, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2076dc40ef6cd418f812715c472f68a6f6fac02d`
- **Purpose:** TLS handshake with modern EdDSA OID mutations to test uncommon algorithm paths.
- **Important symbols/config:** size=484 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: EdDSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/20c8b51e13c8ed9985272297fcdf22175387c68c`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=455 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=1, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/210b51b8e7d87962efee287ff325ef87a384aa57`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=131 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2164aafbd090cc117fa7b5d2fb14ae3975967dda`
- **Purpose:** Burst of alert-style records to exercise alert state machine and loop bounds.
- **Important symbols/config:** size=112 bytes; record-bytes: 0x16=0, 0x15=16, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/21d006ca4488d8174528af0aa7e68413ffa70b23`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=1278 bytes; record-bytes: 0x16=6, 0x15=16, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** alert-loop / CPU spin risk; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/220d043d210c0498c694a890ba8dbec8032ed709`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=69 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2216410736fb40f29bdb9bba16797985fb2e9f69`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=536 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/22321a981a383b288259bc2bd2f7c94308daa8e8`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=455 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=1, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2247909817a16af1dfb1fdfa0798b3a26eec4882`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1510 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: 'B' x29
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/22b68a32180f397c4f1b0ab54c91ae5c1a182dd1`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=483 bytes; record-bytes: 0x16=3, 0x15=8, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/23579f6305ac80ac493698e1ab325a9edd0d0cad`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=423 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/23658c990f9cc127d7283039e8bce3246cb20f87`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=455 bytes; record-bytes: 0x16=4, 0x15=7, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2394814bd53f2b6735298fe012f6efbe47d2dcfb`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=48 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/239e451c5c4392dafaa30f9b02c718f6319a7de1`
- **Purpose:** Certificate-handshake corpus with heavy ASCII `0` padding/corruption for ASN.1 robustness.
- **Important symbols/config:** size=54 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; repeat: '0' x32
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/23ab7b1f7237c3ea2e409294394a42bf59b02f3d`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1345 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: 'B' x29
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2480c105a7a4564e8167df23ddfc7cf177e97e86`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=423 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/24daadcb4c57102c6045a6aec88d96ff3e17313c`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=717 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/256afd7d5fb4baedcaabcf09a0f8bec5a120f2a4`
- **Purpose:** TLS handshake with modern EdDSA OID mutations to test uncommon algorithm paths.
- **Important symbols/config:** size=484 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: EdDSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/259826fca11b09a28896b25cff2522f964f81b75`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=66 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/266c1fa87be26f84b5fb50ae4019887cd4f71351`
- **Purpose:** Burst of alert-style records to exercise alert state machine and loop bounds.
- **Important symbols/config:** size=120 bytes; record-bytes: 0x16=0, 0x15=17, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2696bea71bf2ce9fd5fa5dfe9731a6db260b0a38`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=1276 bytes; record-bytes: 0x16=98, 0x15=1, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2748d710965af4547e03e69f163406997fec4c08`
- **Purpose:** Certificate-handshake corpus with heavy ASCII `0` padding/corruption for ASN.1 robustness.
- **Important symbols/config:** size=955 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers; repeat: '0' x139
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/28038518f9a22f96efd39352bc61673fafa395e4`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=940 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: '0' x86
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/28b8b95dd91eb80187497ca1771442127b52c434`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=544 bytes; record-bytes: 0x16=1, 0x15=1, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/28da8ec1e761463c782824a45a7a231708ab4141`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=24943 bytes; record-bytes: 0x16=73, 0x15=28, 0x17=0, 0x14=5; markers: RSA OID, EC OID, DER/X.509 markers; repeat: 'B' x11; repeat: '0' x104
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** alert-loop / CPU spin risk; length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2926c5b9c8e6654928a8dd1d4419071a6d32cbac`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=1312 bytes; record-bytes: 0x16=6, 0x15=17, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** alert-loop / CPU spin risk; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/29af92e268427abde6b1b6f41723f2ef40532de1`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1399 bytes; record-bytes: 0x16=5, 0x15=1, 0x17=2, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2ae5070701e5558b04cdeebbc5681f6f4f5ca85a`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=1345 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers; repeat: 'B' x9
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2af8c5d158657c84c74c21cb20445c642cba1d95`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=64 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2afbe10ca102fef79590b888b620c18d78475b1b`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=1934 bytes; record-bytes: 0x16=258, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2afc7c4bda5b2ea6ce35be821477e2ce501f7923`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=56 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; repeat: '0' x32
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2b5aa6527c794311e3a0719d2d629ad06824b195`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=336 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2ba38ca69bc85ebee0c422ad522af4550236f6bb`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=13 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2bd1ab6a5d2ed857972653cea4abb7c38eb50b46`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=885 bytes; record-bytes: 0x16=2, 0x15=31, 0x17=1, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: 'B' x9
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** alert-loop / CPU spin risk; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2bf6f4abc1b2cb262451f042f0aef6a67a84a67f`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=3156 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2c5a3ab54a4f0e867275db43c363fe1437d079b2`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=490 bytes; record-bytes: 0x16=3, 0x15=5, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2c6b6f4b543427c0c1c7c329aa1ea9460de2fc10`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=14 bytes; record-bytes: 0x16=0, 0x15=1, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2c72095a08ec1a4ddfbef83db389e8cbb5dd6ae9`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=2332 bytes; record-bytes: 0x16=28, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: '0' x23
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2de27d16e1924dfb397be9144588b8258983cdcc`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=559 bytes; record-bytes: 0x16=1, 0x15=3, 0x17=0, 0x14=1; markers: RSA OID, EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2df7c5626fc63ffd98689fd13899b4068b5ce5a5`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=966 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: '0' x86
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2ed2401145cc3b59dfb32f1ae554e5250322ef6c`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=47 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2f68ac1b465fb4a145b186952501513ffebd3fab`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=132 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/2f7a44b86c01992a089912c62726433d1a93697a`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=544 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/30b438c4b4a3edcb2b3c891d9b3d6c266ab874ec`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=1206 bytes; record-bytes: 0x16=140, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/316805a046079cbeb9c057bd0d0c2326e29d6c9e`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1345 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: 'B' x29
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/31f779223bc6f44ef7a9a464fe11b31ca5abd5e8`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=915 bytes; record-bytes: 0x16=5, 0x15=1, 0x17=1, 0x14=1; markers: RSA OID, DER/X.509 markers; repeat: 'B' x32
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/31fd06334ceab6d413849c5d3a3506561853ba61`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=748 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/320499e5a0a08d5c28f8aa196382b46129e5d50f`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=2252 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=1, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/329341ff5cfb0c0b01b66fd5dd87457e793b3d87`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=365 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/335f3abc44876858473b77937017a49306fa7d68`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=230 bytes; record-bytes: 0x16=26, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/33d94b103da936f6e768dc5661ebe84b1a3f6a6d`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=279 bytes; record-bytes: 0x16=47, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/33ec7fb9f452c06e6162d16824d94197f895d5a9`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=66 bytes; record-bytes: 0x16=2, 0x15=2, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/34ba5e2cd43e915ec97ea74d77de424834f680cf`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=545 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/35fb4c4393eec5eadc30c4f839ce9c4ae3512b3a`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=201 bytes; record-bytes: 0x16=34, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/369a56597687d86d3ab284942331ac7fdd055b85`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=580 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/36a3fde8877fe40adecc96879100d214c1d0e249`
- **Purpose:** Partial certificate-bearing handshake fragment for boundary and truncation behavior.
- **Important symbols/config:** size=538 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=1; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/36f22376b50e57840a5fd1f2a99348531e424fca`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=1346 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=2; markers: RSA OID, DER/X.509 markers; repeat: 'B' x29
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/370addea8a4b21cd137de1203f2474822962d538`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=6618 bytes; record-bytes: 0x16=1103, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/38183ed3113981e532e78b8ef5797e991cdb6c95`
- **Purpose:** Certificate-handshake corpus with heavy ASCII `0` padding/corruption for ASN.1 robustness.
- **Important symbols/config:** size=544 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers; repeat: '0' x71
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/382df68c90bb2bb2f8e8b0dcd9d88dcfb717cdf1`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=610 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3859e4c9e1f1640e66eb35a037ec9422ee92a3dd`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=208 bytes; record-bytes: 0x16=32, 0x15=1, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/38a01e750f63c9b79abf7aec740c109f12ffa8bd`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=357 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/38a4720a633f114984040c80ce41affbedf66916`
- **Purpose:** Certificate-handshake corpus with heavy ASCII `0` padding/corruption for ASN.1 robustness.
- **Important symbols/config:** size=845 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers; repeat: '0' x104
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/38d4760261ec36cb13967bed3bd2f1914082ade5`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=898 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3967b9cb3dfef6d7fd95aa14adeb6dd69480903e`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1345 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: 'B' x28
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/39eaa17ca277e733373f01548d63b3c67072cb76`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=73 bytes; record-bytes: 0x16=1, 0x15=1, 0x17=0, 0x14=0; repeat: '0' x32
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3a200cfac4075ec3c8b6e29c83142896af57cbe0`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=3154 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3a7ab5179d841527dd340b120aa1739aa39f0c9e`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=262 bytes; record-bytes: 0x16=44, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3ae172681e0499f3883aa6e281b573793410a683`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=13 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3af3aff666c43b94942af5450e7500e635e0c591`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=68 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3b30f29b302de161a760ee1ca9c6670051b332df`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1346 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: 'B' x9
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3b6d9131ff71c3834db0e771f05588802e6d455d`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=98 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3b78945034b6ba9ad8db01399f6fb23a10ff198a`
- **Purpose:** ClientHello-like seed carrying `DOWNGRD` marker to stress version-downgrade handling.
- **Important symbols/config:** size=128 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=1, 0x14=0; marker: DOWNGRD
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Targets downgrade sentinel and version-negotiation logic in pre-auth handshake.
- **Risks:** version-check regression around downgrade marker
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3c9be15a7213621de5291c894f503c607e660fa9`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=1525 bytes; record-bytes: 0x16=254, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3cae5ba0bb03f96371564f78e43c6a0d7479a963`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=716 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3cedab355338cee2ee3375bb875a3218c6831a7f`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=328 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3d001432b7f3e5ebf2bc65199fa02760ec127430`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=47 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3d0bf6d0a4aeebe5fa522d9cf47bef8b8553b69b`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=455 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=1, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3d94c37220dc128cfd9307b79540c43095537fb9`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1030 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3db1eacde509497013bb509c22eb1f72d6a84093`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=12 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=1
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3e1c61a29aa427f8eee01df38ac40e7d555d2cd9`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1010 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: '0' x86
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads; ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3eda459377c426f68ac1081bf68534814b8a0713`
- **Purpose:** TLS handshake + ECDSA X.509 material targeting EC cert and sig parsing.
- **Important symbols/config:** size=648 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: EC OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3f13aa84e86cafece64aa7aabf5aba56967529c0`
- **Purpose:** Minimal TLS record stub to hit early parse/dispatch error paths.
- **Important symbols/config:** size=13 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** very short frame handling
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3ff16496f33d5c12aba0a56496015ac5c6d95b7f`
- **Purpose:** Mixed handshake/alert/application fragments to test cross-state transitions.
- **Important symbols/config:** size=100 bytes; record-bytes: 0x16=1, 0x15=5, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine, alert processing
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/3ff4a7536ebcd75032798768c6f1e5067ac67182`
- **Purpose:** Certificate-handshake corpus with heavy ASCII `0` padding/corruption for ASN.1 robustness.
- **Important symbols/config:** size=53 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; repeat: '0' x32
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** length/accounting drift under repetitive payloads
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4025d2b21171433fe7afee741de09b29f2a59d0d`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=328 bytes; record-bytes: 0x16=7, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/404caed32ce127791ce571bfaab9932f6f49e65a`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=115 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/406c79fbea35b6dff902b056737914fefd61bb90`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=697 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/40f4174caf0ef46b8fddd39a09148f389ec61494`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1055 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/418d28f2d197803d84e74040dc75b98e5e75b1b5`
- **Purpose:** ClientHello-like seed carrying `DOWNGRD` marker to stress version-downgrade handling.
- **Important symbols/config:** size=1518 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=5, 0x14=1; marker: DOWNGRD
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Targets downgrade sentinel and version-negotiation logic in pre-auth handshake.
- **Risks:** version-check regression around downgrade marker
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/41a48739c80674442162e6174f24381f3149f3e7`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1441 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/41e3154ddc2776ffa95cec907f436bf8986c121a`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=2332 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers; repeat: '0' x23
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/422bfa206f7186fa3b4699f4c62a41e972c655db`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1052 bytes; record-bytes: 0x16=1, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/42560a1ae89fac5107a55880be32bfc35a48fe64`
- **Purpose:** Mutated handshake fragment focused on parser resilience.
- **Important symbols/config:** size=326 bytes; record-bytes: 0x16=2, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Covers early input sanitization and short-read behavior in the client fuzz entrypoint.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/4277f9f074603e0e0d5a46d3f88e2f45a56bf6d0`
- **Purpose:** Dense sequence of tiny TLS records to stress reassembly, loops, and state transitions.
- **Important symbols/config:** size=389 bytes; record-bytes: 0x16=65, 0x15=0, 0x17=0, 0x14=0
- **Dependencies:** TLS record parser, handshake state machine
- **Integration role:** Exercises transport/state transitions after initial handshake parsing.
- **Risks:** state desynchronization on malformed record boundaries
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/42b7bb64896d9a6296fe59740bf4a08f2479b583`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=861 bytes; record-bytes: 0x16=4, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_client_fuzzer.in/430f13c0ebd30a3a532ca941fec8c7c0a51dc270`
- **Purpose:** TLS handshake + RSA X.509 material targeting certificate parsing and signature checks.
- **Important symbols/config:** size=1032 bytes; record-bytes: 0x16=3, 0x15=0, 0x17=0, 0x14=0; markers: RSA OID, DER/X.509 markers
- **Dependencies:** TLS record parser, handshake state machine, ASN.1/X.509 decoder, public-key algorithm dispatch
- **Integration role:** Feeds cert-heavy client-fuzzer corpus path; validates cert parsing hardening in client mode.
- **Risks:** ASN.1 length recursion / OOB on malformed certs
- **Study notes:** Re-run with ASan/UBSan and compare coverage around record decode, cert decode, and state transition edges.

I wrote the full group notes to `/home/sansha/Github/learn_archlinux/.cron/research_claims/group-026545-e5345277e976.output.md`.

