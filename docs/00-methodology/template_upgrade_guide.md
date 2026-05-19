# AI-DLC Template Upgrade Guide

**Policy Version:** v0.2.0  
**Default Tool:** Copier  

## Core Rule

Template upgrades may update reusable AI-DLC methodology assets, including `session-logs/README.md`, but they must not overwrite project-owned files. In particular, root `README.md` and `.gitignore` are preserved during both Template-Adopted Project upgrades and Newly Adopting Project brownfield adoption.

## Template-Adopted Project Upgrade Flow

Use this flow when a project already adopted an earlier AI-DLC template version.

1. Confirm the project has `.ai-dlc-template.yml` and `.copier-answers.yml`.
2. Create an upgrade branch, for example `upgrade/ai-dlc-template-v0.2.0`.
3. Run the sync wrapper from the project root:

```bash
python tools/ai_dlc_template_sync.py update --vcs-ref v0.2.0
```

4. Review the policy report:
   - Project-owned changes must be blocked.
   - `README.md` must remain unchanged.
   - `.gitignore` must remain unchanged.
   - `AGENTS.md` changes require manual merge.
5. Review `.gitignore` recommendations and apply them only if approved.
6. Run `ai-dlc-setup` in audit mode.
7. Commit the upgrade as a single template-governance change.

## Newly Adopting Project Brownfield Adoption Flow

Use this flow when an existing project never used the AI-DLC template.

1. Create an adoption branch, for example `adopt/ai-dlc-template-v0.2.0`.
2. Preserve existing project identity, source code, tests, `README.md`, and `.gitignore`.
3. Add the AI-DLC governance layer:
   - `AGENTS.md` through manual merge
   - `docs/00-methodology/**`
   - reusable `*_TEMPLATE.md` lifecycle artifacts
   - `TEMPLATE_CHECKLIST.md`
   - template sync metadata
4. If no `.gitignore` exists, create a minimal starter `.gitignore` only after setup approval.
5. Run `ai-dlc-setup` in audit mode.
6. Run `ai-dlc-brownfield-discovery` before design or implementation changes.

## Conflict Handling

- Keep project-owned content when conflicts involve root `README.md`, `.gitignore`, `PROJECT_STATUS.md`, `src/**`, `tests/**`, generated lifecycle artifacts, or real session log entries.
- Treat `session-logs/README.md` as template-owned.
- For `AGENTS.md`, merge reusable AI-DLC governance with existing project rules and keep deeper or more specific project instructions.
- For template-owned files, prefer the new template version unless a project-specific approved addendum says otherwise.

## Release Process

1. Draft release notes under `docs/00-methodology/releases/`.
2. Run the sync wrapper tests and compile checks.
3. Tag the baseline release, for example `v0.1.0`.
4. Commit governance updates.
5. Tag the governance release, for example `v0.2.0`.
