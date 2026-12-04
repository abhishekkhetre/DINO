# Exporting to a new GitLab repository

Goal: a clean student-facing repository with no personal media and no development-agent history.

## Before export

- [ ] `python -m pytest -q` passes
- [ ] No Tobii TSV/MP4 or checkpoints under the tree
- [ ] Configs use relative `data/` placeholders only
- [ ] README lists install + all CLI commands
- [ ] `STATUS.md` reflects open successor tasks

## Create the remote

1. Create an **empty** GitLab project (no auto README).
2. From this cleaned tree as the new repository root:

```bash
cd <path-to-this-cleaned-tree>
git init
git checkout -b main
git add .
git commit -m "Initial import of gaze-objects pipeline for student handoff."
git remote add origin <GITLAB_REPO_URL>
git push -u origin main
```

## Notes

- Prefer a fresh `git init` rather than copying development remotes if you want a clean history.
- Grant successors Developer (or equivalent) access; share workstation GPU / conda notes out of band if needed.
- Confirm licence and citation rules with the project supervisor before public mirrors.
