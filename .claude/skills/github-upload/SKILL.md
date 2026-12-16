---
name: github-upload
description: "Use for github upload. Only after a supplied destination and authorization check git remote, push the reviewed commit and compare remote HEAD."
disable-model-invocation: true
---
# Github Upload
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and README.md, .gitignore and models.lock first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Only after a supplied destination and authorization check git remote, push the reviewed commit and compare remote HEAD. Work directly in the source or project notes and record the evidence.
3. Produce a verification log with file inventory. Do not include private inputs, secrets or unverified success claims. Where applicable run `python run.py doctor` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example dry review only with git status --short and git remote -v. Never infer a destination.
