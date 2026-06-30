# CLAUDE.md Bootstrap Template

Use this file as a prompt to have Claude generate a `CLAUDE.md` for your project. Drop it into your project root, open a conversation with Claude, and paste or reference this file. **Remove the "Bootstrap Prompt" section at the bottom before committing.**

---

## Principles for the Generated CLAUDE.md

### 1. Document Index (Top of File)

The very top of `CLAUDE.md` must contain a **Document Index** table. This serves as a memory anchor so Claude (or any LLM) can quickly locate every referenced document in the repo. Every doc created — feature-related or not — gets a row here.

```
| Document | Path | Type | Status |
|---|---|---|---|
| Feature: User Auth | docs/feat-user-auth.md | Feature | In Progress |
| Architecture Overview | docs/architecture.md | Reference | Current |
```

**Rules:**
- Every `docs/*.md` file must have a corresponding row.
- Feature docs use the format `feat-<slug>.md`.
- Non-feature docs (architecture, onboarding, ADRs, etc.) use a descriptive name.
- Status values: `Not Started`, `In Progress`, `Complete`, `Deprecated`.
- Update this table whenever a doc is added, removed, or changes status.

### 2. Git Workflow — Feature Branches

All feature work happens on independent branches off `main`. The CLAUDE.md must include a **Git Workflow** section with these rules:

- **Always pull before branching:**
  ```sh
  git checkout main
  git pull origin main
  ```
- **Branch naming:** `feat/<short-slug>` (e.g., `feat/user-auth`, `feat/payment-flow`).
- **Claude must never run git commands that push, commit, or modify remote state.** Instead, it provides copy-paste terminal commands for the user.

Include a ready-made **Git Commands Reference** subsection with templates:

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

Commit message types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`.

### 3. Docs Directory

The project must have a `docs/` directory. The CLAUDE.md should instruct:

- Before starting any new feature, create `docs/feat-<slug>.md` describing the feature scope, design decisions, and acceptance criteria.
- Non-feature docs (architecture, onboarding, guides, ADRs) also live in `docs/`.
- Every doc in `docs/` must be referenced in the Document Index at the top of `CLAUDE.md`.

### 4. Feature Doc Template

When Claude creates a new feature doc, it should follow this structure:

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

### 5. Cross-Referencing

- The CLAUDE.md Document Index links to every doc.
- Feature docs link back to any docs they depend on.
- If a feature branch depends on another feature, note it in both the Document Index table and the feature doc's Dependencies section.

### 6. Customization Section

Leave a clearly marked `## Project-Specific Notes` section near the bottom of the generated CLAUDE.md where project-specific instructions can be added (environment setup, test commands, deploy process, etc.). This keeps the boilerplate structure clean while allowing per-project customization.

---

## What the Generated CLAUDE.md Should Contain (Outline)

1. **Document Index** — table of all docs in `docs/`
2. **Project Overview** — brief description (filled in from context or left as a placeholder)
3. **Git Workflow** — branching rules + command reference
4. **Docs Directory** — rules for creating and referencing docs
5. **Feature Doc Template** — inline template for new feature docs
6. **Project-Specific Notes** — placeholder section for custom instructions

---

## Bootstrap Prompt

> **REMOVE EVERYTHING BELOW THIS LINE BEFORE COMMITTING**

---

**Prompt to paste into Claude:**

