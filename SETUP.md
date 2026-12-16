# Profile setup

1. Create a **public** repository named `Alexispher` under the `Alexispher` account.
2. Extract this ZIP and place `README.md`, `.github/` and `profile-3d-contrib/` at the root of that repository (not inside an extra folder). On Windows, make sure the dot-prefixed `.github` folder is included.
3. Commit and push the files to the default branch.
4. In the repository, open **Actions → Update 3D contribution calendar → Run workflow**. If needed, enable Actions for this repository first.
5. After a successful run, the placeholder is replaced by the real calendar. It refreshes daily. No personal access token is required for the default configuration.

If the workflow cannot push, check the repository's Actions permissions and branch protection rules. The workflow requests write access only to repository contents. It uses the third-party `yoshi389111/github-profile-3d-contrib` action at its documented `latest` ref; review its source and pin a reviewed commit SHA if you prefer stricter supply-chain controls.

The summary cards, shields and skill icons are provided by external public services and may temporarily fail or be rate-limited. The 3D calendar is stored in this repository after generation. No fabricated contribution numbers are included.

References:
- https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
- https://github.com/yoshi389111/github-profile-3d-contrib
- https://github.com/vn7n24fzkq/github-profile-summary-cards
- https://shields.io/
- https://skillicons.dev/
