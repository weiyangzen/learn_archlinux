# Research: sources/arch-packaging/aurweb/aurweb/auth/creds.py

## Purpose
Defines numeric credential identifiers and maps each credential to allowed account-type IDs. This is the central static authorization matrix for many account, comment, package-base, and package-request actions.

## Important Symbols And Config
- Credential constants (examples):
  - Account: `ACCOUNT_CHANGE_TYPE`, `ACCOUNT_EDIT`, `ACCOUNT_EDIT_DEV`, `ACCOUNT_LAST_LOGIN`, `ACCOUNT_SEARCH`, `ACCOUNT_LIST_COMMENTS`
  - Comment: `COMMENT_DELETE`, `COMMENT_UNDELETE`, `COMMENT_VIEW_DELETED`, `COMMENT_EDIT`, `COMMENT_PIN`
  - Pkgbase: `PKGBASE_ADOPT`, `PKGBASE_SET_KEYWORDS`, `PKGBASE_DELETE`, `PKGBASE_DISOWN`, `PKGBASE_EDIT_COMAINTAINERS`, `PKGBASE_FLAG`, `PKGBASE_NOTIFY`, `PKGBASE_UNFLAG`, `PKGBASE_VOTE`, `PKGBASE_LIST_VOTERS`, `PKGBASE_MERGE`
  - Pkg request / voting: `PKGREQ_FILE`, `PKGREQ_CLOSE`, `PKGREQ_LIST`, `PM_ADD_VOTE`, `PM_LIST_VOTES`, `PM_VOTE`
- Role sets:
  - `user_developer_or_package_maintainer`
  - `package_maintainer_or_dev`
  - `developer`
  - `package_maintainer`
- `cred_filters`: dict mapping credential constant -> allowed role-ID set.
- `has_credential(user, credential, approved=[])`: shortcut allow for users present in `approved`, otherwise checks `user.AccountTypeID` membership in `cred_filters[credential]`.

## Dependencies
- Account type IDs from `aurweb.models.account_type`:
  - `USER_ID`, `PACKAGE_MAINTAINER_ID`, `DEVELOPER_ID`, `PACKAGE_MAINTAINER_AND_DEV_ID`
- Type reference: `aurweb.models.user.User`.
- Consumed by user permission checks elsewhere (for example `User.has_credential` call paths).

## Integration Role
- Acts as a policy table separate from route decorators.
- Supports fine-grained action checks after authentication.
- Enables centralized updates when permission rules change.

## Risks / Edge Cases
- `has_credential(..., approved=[])` uses mutable default argument; current logic only reads it, but this pattern is generally risky if later mutated.
- `cred_filters[credential]` can raise `KeyError` for unknown credential IDs; callers must pass valid constants.
- Numeric credential IDs are hard-coded; accidental reuse or mismatch with DB/audit expectations can cause policy drift.

## Study Notes
- Permission design is role-based with explicit action constants rather than string permissions.
- Some actions are intentionally broad (includes normal users), while moderation/maintenance actions require maintainer/developer classes.
- `ACCOUNT_EDIT_DEV` is strictly developer-tier (`DEVELOPER_ID` or combined maintainer+developer ID).
