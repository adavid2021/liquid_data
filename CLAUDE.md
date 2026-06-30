# CLAUDE.md — liquid_data

## Document Index

| Document | Path | Type | Status |
|---|---|---|---|
| Feature: Liquipedia Scraper | docs/feat-liquipedia-scraper.md | Feature | In Progress |
| Feature: Tekken 8 Scraper | docs/feat-tekken8-scraper.md | Feature | In Progress |

> Update this table whenever a doc is added, removed, or changes status.
> Every `docs/*.md` file must have a corresponding row.
> Feature docs use the format `feat-<slug>.md`. Non-feature docs use a descriptive name.
> Status values: `Not Started`, `In Progress`, `Complete`, `Deprecated`.

---

## Project Overview

**liquid_data** is a new project (initialized with a single commit). The codebase does not yet contain application code, dependencies, or configuration files. This section should be updated as the project takes shape.

---

## Git Workflow

### Branching Rules

- All feature work happens on independent branches off `main`.
- Always pull before branching.
- Branch naming: `feat/<short-slug>` (e.g., `feat/user-auth`, `feat/payment-flow`).
- Claude must never run git commands that push, commit, or modify remote state. Instead, it provides copy-paste terminal commands for the user.

### Commit Message Types

`feat` | `fix` | `docs` | `refactor` | `test` | `chore`

### Git Commands Reference

```sh
# Create a new feature branch
git checkout main
git pull origin main
git checkout -b feat/<branch-name>

# Stage, commit, and push
git add -A
git commit -m "<type>: <short description>"
git push origin feat/<branch-name>

# Keep branch up to date with main
git checkout feat/<branch-name>
git pull origin main
```

---

## Docs Directory

- A `docs/` directory must exist at the project root.
- Before starting any new feature, create `docs/feat-<slug>.md` describing the feature scope, design decisions, and acceptance criteria.
- Non-feature docs (architecture, onboarding, guides, ADRs) also live in `docs/`.
- Every doc in `docs/` must be referenced in the Document Index at the top of this file.
- Feature docs link back to any docs they depend on.
- If a feature branch depends on another feature, note it in both the Document Index table and the feature doc's Dependencies section.

---

## Feature Doc Template

When creating a new feature doc, use this structure:

```markdown
# Feature: <Name>

## Branch
`feat/<slug>`

## Summary
One-paragraph description of what this feature does and why.

## Design
Key design decisions, data flow, or architecture notes.

## Acceptance Criteria
- [ ] Criterion 1
- [ ] Criterion 2

## Dependencies
List any features or docs this depends on.

## Status
Not Started | In Progress | Complete
```

---

## Project-Specific Notes

> This section is for project-specific instructions: environment setup, test commands, deploy process, etc.

- **Language / Framework:** Not yet determined.
- **Build command:** TBD
- **Test command:** TBD
- **Lint command:** TBD
- **Dev server:** TBD

Update these as the project tooling is established.
