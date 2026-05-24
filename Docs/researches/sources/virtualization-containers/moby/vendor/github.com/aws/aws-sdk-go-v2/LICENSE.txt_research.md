# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/LICENSE.txt

Source group: `group-032961-3018106de8f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/LICENSE.txt`

**Purpose**
- Carries the full Apache License 2.0 text governing use and redistribution of vendored `aws-sdk-go-v2` sources inside this repository.

**Important Symbols / Configuration**
- No code symbols; legally significant sections are:
- `§2` copyright grant (broad reuse rights).
- `§3` patent grant plus patent-retaliation termination trigger.
- `§4` redistribution conditions (must include license, mark modifications, retain notices, propagate `NOTICE` attributions).
- `§7-§8` warranty disclaimer and liability limitation.
- Appendix provides standard Apache header template for downstream files.

**Dependencies**
- Paired with `NOTICE.txt` for attribution obligations under Apache-2.0 `§4(d)`.
- Operationally depends on downstream packaging/release workflows correctly carrying license + notices.

**Integration Role**
- Compliance anchor for third-party licensing in `vendor/`.
- Defines legal constraints for internal forks, patching vendored code, and redistributing binaries/images containing this dependency.

**Risks**
- Missing license/notice propagation in distributed artifacts creates compliance risk.
- Local modifications to vendored files without “prominent notices” can violate `§4(b)`.
- Patent-litigation trigger in `§3` is a legal risk factor for organizations with active IP disputes.

**Study Notes**
- Treat this file as immutable legal text.
- Verify build/release containers include Apache-2.0 text and required notices.
- If vendored code is patched, ensure change markers and attribution retention are documented.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/NOTICE.txt`

**Purpose**
- Provides attribution notices required by Apache-2.0 for AWS SDK for Go and included third-party contributions (Amazon, Stripe).

**Important Symbols / Configuration**
- No code/config symbols.
- Key content is attribution lines and copyright ownership statements.

**Dependencies**
- Referenced by Apache-2.0 `LICENSE.txt` redistribution clause `§4(d)`.
- Must be carried into derivative distributions where NOTICE propagation is required.

**Integration Role**
- Complements `LICENSE.txt` to satisfy third-party notice obligations for vendored AWS SDK content.
- Should be included in source and potentially binary/container attribution bundles.

**Risks**
- Omitting or altering attributions can create license non-compliance.
- Inconsistent notice aggregation across distributed artifacts can cause audit failures.

**Study Notes**
- Keep NOTICE text intact when updating vendor snapshots unless upstream changes it.
- Ensure any centralized THIRD_PARTY_NOTICES process ingests this file verbatim.

