# Mock Exam Set 1: Claude Code, hooks, skills, permissions

Topics: CLAUDE.md, hooks, skills, subagents, permission modes, plugins, headless runs.

Instructions:
- 13 questions. Q1 to Q12 have one correct answer. Q13 has two.
- Answer without notes. Write your choice for each question first.
- Check your answers with `answer-key.md` only after you finish.
- Time limit suggestion: 25 minutes.

---

**Q1.** A team needs "never push to main" enforced, even if Claude ignores its instructions. Where should this rule go?

A. `CLAUDE.md`
B. The description of a skill
C. A `PreToolUse` hook that exits with code 2
D. A subagent's system prompt

---

**Q2.** Which file holds project instructions that the whole team shares through Git?

A. `~/.claude/CLAUDE.md`
B. `CLAUDE.local.md`
C. `./CLAUDE.md` or `./.claude/CLAUDE.md`
D. The managed policy file

---

**Q3.** A hook exits with code 1. What happens?

A. The tool call is blocked and the message goes to Claude
B. The hook is non-blocking, and Claude continues
C. Claude retries the tool call
D. The session ends

---

**Q4.** Can a `PostToolUse` hook stop a tool call from running?

A. Yes, by exiting with code 2
B. Yes, by returning `permissionDecision: "deny"`
C. No. It runs after the tool has already run.
D. Only in bypass permissions mode

---

**Q5.** A skill has the description "Helps with code." What is the most likely result?

A. It loads in every conversation
B. It rarely triggers, because the description does not say when to use it
C. It overrides `CLAUDE.md`
D. It runs as a hook

---

**Q6.** A personal skill and an enterprise skill both have the name `code-review`. Which one is used?

A. Personal
B. Project
C. Enterprise
D. Plugin

---

**Q7.** You want a skill that reviews code but does not edit files. Which setting is the best fit?

A. `allowed-tools: Read, Grep, Glob, Bash`
B. `allowed-tools: Read, Edit, Bash`
C. No `allowed-tools` line
D. `model: opus`

---

**Q8.** A nightly CI job runs Claude with no one to approve prompts. Which permission mode fits best?

A. Manual
B. Plan
C. Don't ask, with the needed tools pre-approved
D. Bypass permissions on a developer laptop

---

**Q9.** A custom subagent in `.claude/agents/` needs a skill. What must you do?

A. Nothing. Subagents inherit all skills.
B. List the skill in the subagent's `skills` frontmatter field
C. Copy the skill text into `CLAUDE.md`
D. Use the built-in Plan agent instead

---

**Q10.** Before you install a plugin, what should you check first?

A. Its version number
B. The hooks, agents, and MCP servers it adds
C. The length of its name
D. Its icon

---

**Q11.** You need a rule to come back into context after compaction. Which hook pattern does this?

A. `PostCompact` hook that prints the rule
B. `SessionStart` hook with the `compact` matcher that prints the rule
C. `Stop` hook that prints the rule
D. `PreToolUse` hook that prints the rule

---

**Q12.** A CI job needs structured data from Claude for a script. Which command pattern fits best?

A. An interactive session where you copy the answer by hand
B. `claude -p` with `--output-format json` and `--json-schema`, then read `structured_output`
C. `claude` with plan mode and no output options
D. A routine that posts its answer in a PR comment

---

**Q13. (Select TWO)** Which two statements about `CLAUDE.md` are true?

A. It loads into every conversation.
B. It enforces rules by blocking actions.
C. Imports with `@path` are expanded when the session launches.
D. Imports reduce the context Claude loads.

Choose two: ____ and ____
