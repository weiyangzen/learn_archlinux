# Research: sources/security/gnutls/fuzz/gnutls_srp_server_fuzzer.in/e72f0e0eab9be9abc221a0ede3d4d2369dbca75e

Source group: `group-026609-61f1f59f1e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Work item group-026609-61f1f59f1e68

Baseline: all files are fuzz corpus inputs for SRP server handshake parsing; integration path is `gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing`; primary risk class is parser length/state-memory safety.

## 9f3972d3c4840cf59b94e4547b70f0cbb57ccf09
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=472B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## 9fab29b70f6df9256aa6b9622bcd19240077cd38
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=127B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## 9fb1999e186969d7c5bf810664e64bcf971b5102
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=494B; hints=handshake; profile=mid-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## 9fbe71734bcb4eaf6e330cec5b840b8a395a9dbb
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=167B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## 9fe8313be8cdbddca83f7b0e63bfd7ff1f302db4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=342B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a0678d12a7601af90807d3483e38de6eab8847cd
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=168B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a06888d16eed492f3029cca24313282fc7b84bb8
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=18446744073709551615; size=505B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a08357f7d6e8fb9e63a851a486dc47affae8c938
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=375B; hints=handshake/alert; profile=high-repetition/concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a0e517a4a99ec280a95f63983a4049d84852407c
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=13B; hints=fragment; profile=mid-repetition/tiny. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a1a6fbd7d7940ad43632bff5478f39b94de97ce2
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=172B; hints=handshake/ccs; profile=mid-repetition/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a2effe6cad838d0f6dbae21b12897694f6769cf7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=127B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a2f19eb4dc085ffe1f79c62ec313adc3e396c5e2
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=218B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a2f4d7346a3daa6058bf6f3959e34573c94ac3b1
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=629B; hints=handshake/alert/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a4b3fb2fc2d72fc92dd803dcd5e3e7fd0e98527e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=349B; hints=handshake; profile=mixed-bytes/concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a51268f09cc83a4e02836206d836f79f111d0134
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=18446744073709551615; size=508B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a52a5950749290023f42b8ba2d20151cda1372c0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=265472B; hints=handshake; profile=high-repetition/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a5387a02b3de6121eff8299c2ca56e64e1b2d603
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=161B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a5d23d9f67e1d57595e2cefb58b44e37b1f82104
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=18446744073709551615; size=507B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a63476dc377084ab6dd481fbf83a7868663d8647
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=127B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a6ab3010266545eb3f67bbd3d04d339f1e280230
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=293B; hints=handshake; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a744c4a6013917513b412c4249a8d6bf5bbf07f7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=336B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a7d01322f2de5aac82295fc504f4f14112b72830
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=132B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a9bd30f71753d8857ba7738034b8e3f0e3061c11
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=95B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## a9da8edaa04c84686df57c96a801f3162fe4de6f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=383B; hints=handshake; profile=mid-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## aa125d34585d320bfc597ffa29ccf844474141e4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=536B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## aa1dee419596f27512c499cb880f2db904bce112
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=570B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## aa57aadeae119800e555855493bfc40190907cc7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=123B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## aafc1c5cbd5e9eec942709cae935eaafe5e7659b
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=162B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ab1c2830de3bfcc93e47116bba5d4ec594128803
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=419B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ab3545b71f3bc0fd748d454cdc00f0c67a41c55c
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=911B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ac7b00e7ba07eea77fd1da662cf5ce44e5c96164
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=2.5.29.19,1.3.14.3.2.29; size=1213B; hints=handshake/alert/ccs; profile=mid-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ac88f3ad95b0b4b64dcb71fd7340f494facdc781
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=95B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ac96fa26e54c56a3bc9105feb0dbd0a96b464ecf
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=527B; hints=handshake; profile=mid-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## acac93bf8ced37b3e08a28c68a464a7273c1f816
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=453B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ad880bc06078514b249f64f90c04e91879590c33
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=632B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## aeabc370e1677ead61f9d2ecca67362da3f06150
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=405B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## aef7a083e351467a3bb49f13638ebf44310e72a8
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## af71b6888ea7cd469eab0dc618cc2c51a2317c69
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=127B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## afe3a010693ce84ae1dae2168ed9f4e6129a31eb
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=460B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b03ca87834ce3ec344e28a37b92a1eb9b7d7dac2
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=342B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b074fe18c695e4116104ae48f981dea499518047
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=24832B; hints=handshake; profile=high-repetition/run-length,field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b14240235348817e64932293fa160b7ad6ee2490
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1126B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b1992bf7d6a321354adaa25d3c429043c3b6450f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=122B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b26ac2880dc4b4b73d78351ef9b52bd34060e262
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=2.5.29.35; size=387B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b2d7d6e6d8bad248c5a7f9b443f9e0626788b6fa
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=348B; hints=handshake; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b2df3e60dda835105d624e7a232830533a48cf7c
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=2061B; hints=handshake; profile=mid-repetition/numeric-padding,concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b327c69c383b39953075b12cac96dfd520f61085
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=162B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b35d977f4b65029422bef232ddb2bffd451a32e0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=443B; hints=handshake/alert; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b37dc3213f3e79cd36be894716be8bef37a572b6
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test,SECURE; size=690B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b38576de55b01a3f037919c2da05d88c8876c8ac
- Purpose: mutated TLS record seed. Symbols/config: keys=none; size=8B; hints=ccs; profile=mid-repetition/tiny. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b3bbf24d6112184e2a7b01348783369777c2ef0b
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1212B; hints=handshake; profile=mid-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b40e4f3da9df1682275455381e2375f07be2f20a
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test,SRP; size=173B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b47eb6efb06daa15bacdaf7601edcece667cabc8
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1012B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b571d99f8d5a1ed6b176aacfc93b6241b79ca4d0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=336B; hints=handshake/alert; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b58b305e25c2a24ec0bc763c235f0496b0c975a0
- Purpose: non-canonical fragment seed. Symbols/config: keys=SRP-DSS; size=63B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b648f9a4eeebffb39a38903c7f056898955c7b7a
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=162B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b75c88717b8d0cdfa13cc5db962ef8a33dd9fd1f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=347B; hints=handshake; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b78e876ed02b01ec3b7637b670c1933b5bf89469
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=18446744073709551615; size=967B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b86b99c057002a43ab3b3affe90cde950fdba48f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test,SRP; size=165B; hints=handshake; profile=mid-repetition/run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b8853fe2ee5d45b76cadcaac629b21aa62547324
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=DSAPrivateKey,2.5.29.19,PrivateKey; size=573B; hints=handshake; profile=mid-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b921be18e2a3d4e454d2b40f544c3ae95b93ec94
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=170B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## b9a93447d6f67b4dae87f34fdbb5e0848843d43f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=336B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ba6280e239fa1cdfa7381e9ec1e41a7413a73389
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=111B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bb03e4fe6e5fd77ce7b2bb52ff696b1f6df4ff27
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=764B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bb228ddf90b348d967b1c700fd9117ca8b62de1d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test,SRP-DS; size=2202B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bbc13f4d7cf8964bcde2cacd50d62ce415a02689
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=493B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bc1a35ccd68ceb984391b0c4aaa74516fd78e08e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=130B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bc4bce29e638238c8195208e8013442f7f2bf21c
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bc750f0da3d2d1e4bf7bb22026d251d89c3082c0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=441B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bcb4a4d9647bc5918b58125cbadea565c3ac2428
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=383B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bcb5989c2a4da411b53f112279364427ee917a25
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=507B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bd2716e5868fcf017a550898f6f125dbef02f67b
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=360B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bd91431820eb106b9fd22112c8c60037fefe9e62
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=NORM; size=976B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## beb2c06ef381e687852e97007a9a97be86c5d73d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=1.3.14.3.2.29,1.2.840.10045.2.1; size=509B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## bf8c6f405aaa97e4a4a6bf5acdd409bd2472d5c3
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=rest; size=162B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c0e503ea00f474b33e1ff7fb1675bd8c3a817b90
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=672B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c1d3b6bcd4680b59e190a1558e1522f32cf47812
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=157B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c2281b1a6afbcf13086b156d6ed587c66afc4c34
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=133B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c3c18d0d8b44aaf52db32723a733ad9b5d5878a0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=31B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c3cf3ef820566bc9eca5a06d4944cbb525cd34b5
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=126B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c44c388868ccff6bf626e7c14de90c1479d5c686
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=172B; hints=handshake/ccs; profile=mid-repetition/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c4515714dc5d48f9fbac71a50477e4772029aad7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=337B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c4ec2c7ae889de79ee085b891bf75aceeff3fa8e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=NORM; size=881B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c505a7742f38c084bb8940f4b8589ebb1197438a
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=2.5.29.35; size=528B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c52a1bcd7b9a15170ed3b60524a33601bf7c7c1e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=31B; hints=handshake; profile=mid-repetition/concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c5f881dfd53fab72a88f36f412742b187057d855
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c6281cdf1d4ecb9306a045f54e392e29fd9cfff9
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=336B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c629fe2bcbbf3c476a651172cca769841a7e0cdd
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=170B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c665b62a271697f3129532cc4cc5f3992f9e2bb3
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test,SRP-DSS,SEC; size=4404B; hints=handshake/alert/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c679b7c2e633212ff1c68a0db86c38b5938fbcc1
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=2058B; hints=handshake; profile=mid-repetition/numeric-padding,concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c6b50df34574a1230a25c67cdf95eb2e6b34b9e9
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=123B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c6babd502a159a20f5731e8a95f93bd00d938ab5
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=142B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c716c82293385891d9a541d213dd2095088f7f58
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c718a66ab5ab140a52436c57442240b686a58ecc
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=NORM; size=630B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c73fd320cffbac45c3944390c747825fb9932ea4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=629B; hints=handshake/ccs; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c7db883a36408e6fd358b52f8423caaabf174dc0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=127B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c7fa19159553e9d3c7c7ca651f7fc86bb7fe2baa
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=KX-ALL,RSA-EX,test; size=1005B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c86592e2449ce5640fef0cbfd5e552dd6d41b296
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=13B; hints=fragment; profile=mid-repetition/tiny. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c8a2c308abbc238b0ef773d5e9c2a536a06b4d9b
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=159B; hints=handshake/alert; profile=mid-repetition/concatenated-records,field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c91dc7c00cb8d3942fa1934b57b0f71cd6c920b7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=170B; hints=handshake/ccs; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c923cd8fd74c9e78479dcf046c2be69882653385
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=10B; hints=fragment; profile=high-repetition/tiny,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## c949ca05ad28214011486b2c0c1d926946d742a4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=361B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ca51fb50d2dc381417619ab6bb738ed86bffd03c
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=2057B; hints=handshake; profile=mid-repetition/numeric-padding,concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ca5d06db4425b043f74ebdbb1c8670409c38c527
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=31B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ca805aab489e7ab3814a0c20f8a7a850eb35ba60
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=282B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cae440e33810512e115c925f16daafd73d900da3
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1074B; hints=handshake; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cb9cc48f4df6f3c36b4d7fb848e455ce06cfcd08
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=662B; hints=handshake/alert; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cbad9d4b7b72b6f6abebffe01c7265144a3d46b3
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=127B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cc6d466d36918dc1211dce2f79d53fbaad9d8302
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=63B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cc92d50d0d561006d8233d7142dce939aaa67fe4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=KX-ALL; size=707B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cc9dd26ec4429015638beeb9e96d02162d320cc4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=62B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cce6563d86db5375f4356512deac7aa84b9f0498
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=281B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cd3e560b9e040c892b1396c1b4b4e18a9518032d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test,AEAD; size=145B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cd6ca8614c5ceba16416d85b9e10733c3c6199d6
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1048B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cdad0fba9a904659c08b6079aa042f439adcb782
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1377B; hints=handshake/alert; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ce2f85395cedefd9d75bd36bfb07bad9a3b0cd73
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=44B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ce40cb52326387ff71d87243c388ecf13bf43250
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=142B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ce52c3645292a08415f05a5706d3aeb650280487
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=494B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cef06c423e5548a4298996c47be5782007bcc5ed
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=105B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cefd6014d462e763258639ad3b92a58e22b017e2
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=2.5.29.35; size=389B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cf5f7263bbe5da35d07b96a1dbcdbdb571d98f30
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=142B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## cf727767d1826f96640b045bddbec0fc80f03067
- Purpose: mutated TLS record seed. Symbols/config: keys=none; size=6B; hints=alert; profile=mid-repetition/tiny. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d02caf882bd9c34f7a92ccdcf00f81706f87c6b7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=143B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d076bc8993d531f4d03005a1b460b564b61d210d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=613B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d13beb68a30ac0cc0d36cb1523fcafb538a52cdb
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=95B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d1e94ab3efdb5aa0ab57c3a55a8c87f6d06e5e9d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=56320B; hints=handshake; profile=high-repetition/concatenated-records,field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d2460eb2e7b39e14025d11143834049fbbdcd837
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=491B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d3e482f2c8fa6fdb0de2b3135f89065fd135cfda
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=62B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d46d08114260f9dbb2db9757cb17d6bd58840400
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=127B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d48be2cd770880076dcacddf404474fa42188426
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=508B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d49845632bf6e1398065b9d5cf6cd250bc2f4108
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1146B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d4cc1bf54470ebfd03e560de56b41f117cceeac0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1535B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d53c6ce7bc14ee51379d20f51d093dbf248b11a9
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=2.5.29.19; size=1330B; hints=handshake/alert; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d570a1e9e04ab871a850f5c609525eeaf6ed0f8b
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1838B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d6cf27c313055346f40de087e9992e0165701c1f
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=857B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d74e6c70d2cc4dc7f0fc63f7722782402ba32b7f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=758B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d77584a87b79dc61f269063a5e3723568321ebb4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d878a4afec370c35bdd2a6f02869f2a5228c3584
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=10B; hints=fragment; profile=mid-repetition/tiny. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d8a7e0b4ebb94e4451e30970a30df51950b6e16e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=337B; hints=appdata/handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d8ff33fe1c6ac2f09f15aecf085d1238ca76033c
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=170B; hints=handshake; profile=mid-repetition/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d913726f0963c1918e5be10a0f1d19aa53b741a0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=16913B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d915c010cd30e0a4de372b6245f21df7af863e04
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=18B; hints=fragment; profile=high-repetition/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d9247f6e0d7e8452f21c17a080bfdc8f676b1e31
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=761B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d95368f956bdcd390df61b716e28f74776964c6b
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=4400B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## d9b216d5530104b4d17547fbcadde9b017043a35
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=161B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## daeeed012ddb79a3a2516f57002abdf89858b47e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=122B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## db194cb49e5b7b063a01a39d7148f4fcedf16cd4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## db6a4e93297a6b52c5595eab81a1ad929903da28
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=129B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dbc0e86aa4053e60c848a5b837d565a9e346609d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=336B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dbe0e1a655e23f6ae32df93140f17dfc1b1e08dc
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=NORM; size=855B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dc31d24b1f1cb4854b22aff2f5c4dc19ecafbed0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=383B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dc783446c9fd5eadc5edcdef318bc00dc4629b59
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=383B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dd226bd577c43ef2a083bf469f9c2164fe0e239b
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=31B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dd4f60208b2b4568c2c4dc455d99dc983df58f1d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1542B; hints=handshake; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dda021160d9a53a78ffad49bee9280d9a8834cd7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=rest; size=163B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dda7e64b2ae8c8a59379a456e36bb960b9ed1ae9
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=SRP-DSS,SRP,universalString; size=1018B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## de392fc875ff897ff082cbc317f190da9b1278d1
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=rest; size=162B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## de44ed9b6f34eec3a0c9ed96c1421d1049b386cc
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=18446744073709551615; size=757B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## dea99d7e52be8bbc1b3e3e43fad7c27a206c71d4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1146B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## df17600e44bbb427ed1f90ca7ee29162e19bc2d1
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=63B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## df2aa418ebcb466c64370ccf2a6b1cfeddb18a6c
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=320B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## df2f18e9b5e94770d41e837669ba51ed41417afd
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1646B; hints=handshake; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## df4a8463358b927319119051b46aaf84ea9bc1d7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=465B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## df501aa2838bc9d96eee38fbe14b21bdf35c38aa
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=161B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## df82f71b42a580c450fa574173a439e5b681ceaf
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=63B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## df838260b1770d33c7491f4a5d00346a8f974488
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=176B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e00d55d0c1ea6bc8df7d44ed8c0879390b920c46
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=167B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e011cf005aa0d4f9bb13fea7d7231560db0399b9
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=130B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e0c06fbfc253bcae9bf5ec81b15a8af23f16da07
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=126B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e144e99cd047770bfcff99758116491346e06a38
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=122B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e153b8fe6df23c0fcef62d2d186129a4a00a8998
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=132B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e15c6e87ba824cee434e14030c70442093eeeb70
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=161B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e176111e575707206ee9a6862107c5a77d308779
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=376B; hints=handshake/alert; profile=high-repetition/concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e18c94cfc2e9938ce444de9044504d35e2cc8068
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=5B; hints=fragment; profile=mid-repetition/tiny. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e1aec54f8b5251f901caee0c94df5ea8876f8554
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=761B; hints=handshake; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e1d2c7016e7210db4bd56ce590c9db23301ae6db
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=168B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e25058a3e21d2b6a85a5d2ca5f0be314ef01ba52
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=676B; hints=handshake/alert; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e27f052fc80efb7b4e82cffe780a57085023819f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost; size=141B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e2bd4c09e969f5da76177c76435c1f5147fedee6
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=173B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e2ec8d7267ad245b516d6520dbdc5a018ba260c6
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=743B; hints=handshake; profile=high-repetition/concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e311a81434a8c9c2b5bea17074d297850ee2fff7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e381e92484583b8b6382db229a7a42b4c6718e84
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=507B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e3d77981cfc84108d296121590fceaf920124f43
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=162B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e3fb9a9adb25ab449742ffb4681934be07786f53
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=247B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e3fffa77099f462c699a678692034fa1459158ec
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=2018B; hints=handshake; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e4869c4d3f387b39057400f28de3c11f08a114e8
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=220B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e4be511976ae7f9af6607d29c29adb15eaf22566
- Purpose: non-canonical fragment seed. Symbols/config: keys=SRP-DSS; size=70B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e54cc609fcbbaf9578d1113341bcbd94c6401493
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=674B; hints=handshake/alert; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e6295fb30734a8e215327016eeecb642fe92fbf7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=160B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e6496b42c26610043d21c4b53fc1c9fc5690e4e9
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=31B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e72f0e0eab9be9abc221a0ede3d4d2369dbca75e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=190B; hints=handshake/alert; profile=mid-repetition/concatenated-records,field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e75751553d6b1b234cea791d1bb68167fab57868
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=123B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e764056ac6abc80b190d0cb1f1c3ac2f85dc6f48
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=170B; hints=handshake; profile=mid-repetition/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e7a5fe7c38205a862dff134418871ed3a7628534
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=675B; hints=handshake/alert; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e7be3720809f2c2216be8995bb83a45ddac5eb67
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test,MAC-NUL; size=593B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e832cfb81d6e284d57d49237481eb07807aef81e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1455B; hints=handshake; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e83da82ac78b9fb26739392f7af3f5d0110581c2
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e88227f55f93ef4d0578066d8e4e25579553ba55
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=266B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e93fe5523dd9869f66492204599c0fdce18dbc5d
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=4B; hints=fragment; profile=mid-repetition/tiny. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e965568dc2e10f0c3c218401c623fb875044c062
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=IDEA,HEAD; size=1116B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e965c6cb669a1ab4b08b6e5bad983f74133daf97
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=167B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e971df0807e5f1d8363013e92eba804db0472e75
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=758B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e987ca9e880234d9383e27c79ff47899d10f8209
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=493B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## e9dbd5bb196486326ff26424404d33eb214dbc1b
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=764B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ea0e6eaf0af1430c51964f46f0e9d5cd71fb30ac
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=43B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ea2b72679920f1628dc72064c0a1e38edec925dc
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=493B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## eac061123a2dd651967328b8ddcb48f9f7b7d635
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=173B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ead9d2b7d0ca7006140b5facf67774365c6eacb1
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=348B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## eb0c3cc506a4ccb35a2f7a7b95d83142d3c159f0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## eb1bd6fe3c638da713aa7dd2e9305c4925b381d7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=173B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## eb2afbd68c4e5832d60ea9c206d15c0ecbb7d923
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=2376B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## eb500d06415a2be38e9581ff31beb8a6dfbe9620
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=336B; hints=handshake/alert/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ebb1c8d2b6c45d17ce8e677367063cc9c36a912d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=122B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ec114cb639e8c885db6a899f71013698eb29c3f9
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=157B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ec3db3780080df112d7d5ccd17edb0be5a77099f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=493B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ec65a51ea223c3435c2f0a0eebc3d6888cd53cd7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=173B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ed28a0fce2532b149662de749ec18dc9fffd7adb
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=1238B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ee40effd20993229499f6e7afc1e3f2280867f9c
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=147B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ee53fc08006d97be7516adf1858f5dc1e4a53d1b
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=17B; hints=fragment; profile=high-repetition/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ef1d3b66e0190a0daf7d7fc8cfaf78aec3dc583a
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=KX-ALL; size=12952B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ef4fc8bcbae6296525c880e94d1bc8fb138db4a1
- Purpose: non-canonical fragment seed. Symbols/config: keys=SRP-DSS; size=68B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## efb24fc5e86feefbc86b9987a4b08c4797d026d5
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=759B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## efc8b1a6cc3b6bd8fa87a1afbf6b4f10779934bd
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=DSAPrivateKey,2.5.29.19,PrivateKey; size=696B; hints=handshake; profile=mid-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f0add59ea9186c1ec2a493e80fe33195ecccedc8
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=391B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f190f89a9ef3a252e93daf73e597c3ec8ae8c621
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test,AEAD; size=228B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f1ab6f7d7b01c90fe3c891a702669684a1f82546
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=506B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f1b1f28556ee0267970f1fcc60d7b214ffadb723
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=SRP-DSS,test; size=339B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f1cd36043ed8ff81b85b6c441668d308639985e1
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=44B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f1e8d87e178b853389b7c9fa9c014232636dfd06
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=160B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f2e6b4292dab0fe6fb18751aeda6ddf0e1dd2977
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=374B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f35b32ed5382b95dd0e319ff7537aa8aaa72b9ba
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=163B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f375969a666be6eb8b095f486bfed36c56354f71
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=280B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f3cccb9ef81d718640cc1a505f7d7fafcb2cecae
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=161B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f42ba36b71459a722b0c3be2bc1b56dcfbc213e8
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=131B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f4c63231522758fb8c0a9179fca57a35706bae65
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=736B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f54e9deba11dc941c20c00aa22202ca9f4c8ce2a
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=835B; hints=handshake/alert; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f5a66670e59ade1d804da2dd8220424053f55acc
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=18446744073709551615; size=1273B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f5d899fad4b9cea1c8d7c17a09906d9a438dbc34
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=534B; hints=handshake; profile=high-repetition/numeric-padding,run-length,concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f64087dbd830ba498028d7142c20fb2436b625d9
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=468B; hints=handshake; profile=high-repetition/run-length,concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f653fa7935560f285a35fec17a624fcadf8c679d
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=rest; size=162B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f6bbf22694237a6c96dbbc9708b8debf1ad0d1c0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=160B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f6e3075111c159f791e07975ece5997902ec23d0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=468B; hints=handshake; profile=high-repetition/run-length,concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f75eb93c44eb078fff63a1393f568e655700665a
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=163B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f79bb544d3b8629b32211b652973caad2756cfd3
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=127B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f7a9b8903145391e8214b1197cf8907680e4ff7f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=23B; hints=handshake; profile=high-repetition/concatenated-records. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f7e4b6bae3169ff02b8b486691d2faf09ba62e97
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=CONN,PUT; size=1317B; hints=handshake/alert/ccs; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f7f4f06e0634521dbcb99a72c3c90b6339d6e433
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost; size=162B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f868d008cf630c7444db3493acd36a6883cb4d23
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test,SRP,NORM; size=256B; hints=handshake/alert/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f87d450baf59f36b20cc572a1c6288e96d15e17f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=rest; size=161B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## f8b430ca7751940107ce83eb40e59c732e791d33
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=268B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fa6e16e7a3c9a99cc1d47c5ac9de0096472148ea
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=387B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fb7791c2c825f6c08212b75c66606f8313da138f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=154B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fc0751811916228c5ffff85eaf6c31e5f033b671
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=18446744073709551615; size=432B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fc8baf883ff11561bee96f6aec69ed74f0eee2e0
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=377B; hints=handshake; profile=mid-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fca8587fe299fae9f8aaa645887b6a92427415a8
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=380B; hints=handshake; profile=mid-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fcba43c583d400a9a781bc70df811ce47de5eeb4
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=323B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fcbde523337a0e68573d2963b59ec6500219d68e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=450B; hints=handshake; profile=mid-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fccfd54e877615b523ef9cbc841abc7ce70d8bb8
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=815B; hints=handshake/alert/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fcd57a4e2fd92809deab98f32f694ac1a3e3caa7
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=16B; hints=handshake; profile=mixed-bytes/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fcee2012a29610d93d02909b23129edde05abb31
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=2.5.29.35; size=389B; hints=handshake; profile=high-repetition/numeric-padding,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fcf46f6b290ee939f79d600048ee7496d1ca5704
- Purpose: mutated TLS record seed. Symbols/config: keys=none; size=44B; hints=alert; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fd0bef3d9102f9fa38224cec2d32a5d681d2b1fb
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=291B; hints=handshake/alert/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fd18ee7f1ca0436095d723df6d6d6b90a478c889
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=377B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fd46c01f0f509476b6c6f73442eb5d6a6639df7f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=63B; hints=handshake; profile=high-repetition/field-mutated. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fd78857f1d0b769cc8183a9f4e6c6d996904bc0d
- Purpose: non-canonical fragment seed. Symbols/config: keys=none; size=43B; hints=fragment; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fe2681d2f547cfbd520511e4facd387af76df6fb
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=1.3.14.3.2.29,18446744073709551615; size=378B; hints=handshake; profile=high-repetition/numeric-padding. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fe33498bf8e3bb9dae668fc54f823fb5bb0346d1
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=HEAD; size=740B; hints=handshake; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fe5ff2a8d95597350827369a7f80bc0c75d93abb
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=161B; hints=handshake; profile=mid-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fe6d12eef6cb4acddca563140f2202531b0b7e2e
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=localhost,test; size=336B; hints=handshake/ccs; profile=mixed-bytes/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## fe8a0097f142877cc22b302dcd4cfc106954b10f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=132B; hints=handshake; profile=high-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ff06855a81f6157ddf5d7a486f1afbe64c22c1bf
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=469B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ff2f5d8e81e26e342477a230ea99a5ea879630f6
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=132B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ff5999efe7037343664d110e62ef18679d1d9452
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=123B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ff885fc576c2aeeb7a3e3df28ce2ae6f5d8430af
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=test; size=193B; hints=handshake/ccs; profile=mid-repetition/concatenated-records,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ffd545dd5b7b940431db32bba3040462a56e3c6f
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=150B; hints=handshake; profile=high-repetition/null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.

## ffd67155f707e11c86047504beefca0889153c2a
- Purpose: mutated SRP ClientHello/handshake seed. Symbols/config: keys=none; size=469B; hints=handshake; profile=high-repetition/numeric-padding,run-length,null-heavy. Dependencies/integration: gnutls_srp_server_fuzzer -> TLS record decoder + SRP/cipher-suite extension parsing; used as regression corpus seed across malformed SRP/TLS paths. Risks/study: check record-length and extension-boundary handling, state transitions, and repeated-byte induced edge cases.



