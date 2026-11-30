# Answer key: mock sets 1 and 2

Do not read this until you have finished both sets.

## Scoring

| Score | Your result | What to do |
|---|---|---|
| 22 to 26 | Ready for a practice exam | Review any wrong topics, then schedule |
| 17 to 21 | Close | Study the topics you missed for one week, then retake |
| Below 17 | Not ready | Follow the four-week plan again, focusing on the weakest topic |

The real passing score is not published here. Check the exam guide.

---

## Set 1

**Q1. C.** A hook that exits with code 2 blocks the action, and Claude cannot skip it. `CLAUDE.md` and skills are guidance, so Claude can ignore them.

**Q2. C.** `./CLAUDE.md` or `./.claude/CLAUDE.md` is committed to Git. `~/.claude/CLAUDE.md` is personal, and `CLAUDE.local.md` is gitignored.

**Q3. B.** Only exit code 2 blocks. Exit 1 is a non-blocking error, so Claude continues anyway.

**Q4. C.** `PostToolUse` runs after the tool has already run. It can feed text back to Claude, but it cannot prevent the call.

**Q5. B.** A vague description gives Claude no trigger words to match, so the skill rarely loads.

**Q6. C.** Enterprise skills have the highest priority. The order is enterprise, personal, project, then plugins.

**Q7. A.** It allows reading and searching, and no `Edit` or `Write` tools. Note that `Bash` can still run write commands. A hook can add a guard.

**Q8. C.** Unattended runs need pre-approved tools. Anything not on the list is denied, so the job does not hang. Bypass mode is only for an isolated container or VM.

**Q9. B.** A subagent uses only the skills listed in its `skills` field. Subagents do not inherit skills.

**Q10. B.** Plugin hooks and agents run with your privileges. Check them first.

**Q11. B.** A `SessionStart` hook with the `compact` matcher runs after compaction, and its output goes back into context.

**Q12. B.** `claude -p` runs without UI. `--output-format json` with `--json-schema` gives a result you can parse. The data is in `structured_output`.

**Q13. A and C.**
- A is true. `CLAUDE.md` loads every time.
- C is true. Imports are expanded at launch.
- B is false. `CLAUDE.md` is guidance, not enforcement.
- D is false. Imports organize the file but do not reduce context.

---

## Set 2

**Q1. B.** `tool_use` means Claude wants a tool run. Your app runs it, returns `tool_result` blocks with matching IDs, and calls the API again.

**Q2. A.** `stop_reason: "max_tokens"` means the response hit the limit. `end_turn` is a normal finish.

**Q3. B.** Caching saves time and cost when the same large prefix is reused across requests.

**Q4. B.** Streaming sends text as it is generated.

**Q5. B.** Batch processing is for large, non-urgent jobs where cost is the priority.

**Q6. B.** Structured output with a schema gives reliable JSON. Parsing prose is fragile.

**Q7. B.** Least privilege means read-only tools and a permission mode that blocks edits.

**Q8. A.** The SDK puts the agent loop inside your own app, and your code receives the messages.

**Q9. C.** A prompt is a template the user selects, such as `/format`.

**Q10. A.** A tool is an action that Claude decides to call during the conversation.

**Q11. B.** A resource is read-only data your app fetches, often for `@` mentions.

**Q12. B.** Shared plugins or marketplace skills provide reusable procedures. Managed settings enforce mandatory rules. Project `CLAUDE.md` sets conventions.

**Q13. A and C.**
- A is true. The model controls tools.
- C is true. The user triggers prompts.
- B is false. Resources are read-only. Tools change data.
- D is false. Tool use is how Claude calls tools. MCP supplies them.
