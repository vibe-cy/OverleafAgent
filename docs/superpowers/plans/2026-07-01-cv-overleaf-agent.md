# CV Overleaf Agent Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a GitHub-ready template repository for a Chinese resume to English CV and Overleaf LaTeX agent.

**Architecture:** Use a documentation-first repository with agent prompts, reusable LaTeX templates, examples, and Overleaf guidance. Avoid runtime dependencies so users can copy the content directly into ChatGPT, Custom GPT Builder, or another agent.

**Tech Stack:** Markdown, LaTeX, Git, GitHub CLI.

---

### Task 1: Create Repository Content

**Files:**
- Create: `README.md`
- Create: `agent/custom-gpt-instructions.md`
- Create: `agent/system-prompt.md`
- Create: `agent/user-prompts.md`
- Create: `templates/resume.tex`
- Create: `templates/resume-cn-to-en-notes.md`
- Create: `examples/input-brief.md`
- Create: `examples/output-latex.tex`
- Create: `docs/overleaf-workflow.md`
- Create: `docs/quality-checklist.md`

- [ ] **Step 1: Create the directory tree**

Run:

```bash
mkdir -p cv-overleaf-agent/agent cv-overleaf-agent/templates cv-overleaf-agent/examples cv-overleaf-agent/docs
```

Expected: command exits with status 0.

- [ ] **Step 2: Write public-facing README**

Add a concise README that explains the agent purpose, quick start, workflow, repository structure, output standards, and license.

- [ ] **Step 3: Write agent prompts**

Add Custom GPT instructions, a portable system prompt, and copyable user prompts that cover extraction, English rewriting, LaTeX generation, Overleaf debugging, and bullet improvement.

- [ ] **Step 4: Write LaTeX template and examples**

Add a complete Overleaf-compatible `article` template and a fictional example output that both include `\documentclass` and `\end{document}`.

- [ ] **Step 5: Write support docs**

Add Overleaf workflow guidance and a final CV quality checklist.

### Task 2: Validate Repository Content

**Files:**
- Read: all Markdown and LaTeX files in the repository.

- [ ] **Step 1: Check required files exist**

Run:

```bash
find cv-overleaf-agent -maxdepth 3 -type f | sort
```

Expected: all files listed in Task 1 are present.

- [ ] **Step 2: Check placeholder hygiene**

Run:

```bash
rg -n "TO-DO|TO-BE-DETERMINED|FIX-ME" cv-overleaf-agent
```

Expected: no matches. The hyphenated marker names intentionally avoid creating false positives in this plan file.

- [ ] **Step 3: Check LaTeX completeness**

Run:

```bash
rg -n "\\documentclass|\\end\\{document\\}" cv-overleaf-agent/templates cv-overleaf-agent/examples
```

Expected: each `.tex` file has both markers.

### Task 3: Initialize Git and Publish

**Files:**
- Create: `.git/`
- Create remote GitHub repository: `cv-overleaf-agent`

- [ ] **Step 1: Initialize git**

Run:

```bash
git init
git add .
git commit -m "Create CV Overleaf agent template"
```

Expected: a root commit is created.

- [ ] **Step 2: Create GitHub repository**

Run:

```bash
gh repo create cv-overleaf-agent --public --source=. --remote=origin --push
```

Expected: GitHub creates a public repository and pushes the local commit.
