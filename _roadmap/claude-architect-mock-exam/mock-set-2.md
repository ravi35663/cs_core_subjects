# Mock Exam Set 2: Claude API, Agent SDK, MCP, tradeoffs

Topics: Messages API, tool use loop, `stop_reason`, streaming, prompt caching, batch, structured output, Agent SDK, MCP primitives, choosing the right tool.

Instructions:
- 13 questions. Q1 to Q12 have one correct answer. Q13 has two.
- Answer without notes. Write your choice for each question first.
- Check your answers with `answer-key.md` only after you finish.
- Time limit suggestion: 25 minutes.

---

**Q1.** A Messages API response has `stop_reason: "tool_use"`. What should your app do?

A. Show the text as the final answer and stop
B. Run each `tool_use` block, send the results back as `tool_result` blocks, and call the API again
C. Send the same request again without changes
D. Increase `max_tokens` and send the same request

---

**Q2.** The response text is cut off in the middle of a sentence. Which field tells you why?

A. `stop_reason` with the value `max_tokens`
B. `stop_reason` with the value `end_turn`
C. `stop_reason` with the value `tool_use`
D. `stop_sequence` with no value

---

**Q3.** When is prompt caching most useful?

A. A single short question that is never repeated
B. A long system prompt or document that is sent again and again across requests
C. Replacing the whole `messages` array on each request
D. Switching models for every request

---

**Q4.** You want the text to appear on screen while Claude is still generating it. Which feature do you use?

A. Batch processing
B. Streaming
C. Prompt caching
D. Structured output

---

**Q5.** You have 50,000 non-urgent classification requests. Cost matters more than speed, and results can arrive within a day. Which approach fits best?

A. Streaming
B. Batch processing
C. A live interactive loop with caching
D. The Agent SDK

---

**Q6.** A database insert needs JSON that matches a fixed schema. What is the most reliable approach?

A. Ask for "JSON only" in plain text and parse the reply with a regex
B. Use structured output with a schema
C. Put the schema in `CLAUDE.md`
D. Ask Claude to return a table and convert it

---

**Q7.** You build an Agent SDK app that should only analyze code and never edit it. What is the best setup?

A. Give all tools and state the rule in the prompt
B. Allow only read tools, and use a permission mode that does not allow edits
C. Use bypass permissions
D. Install a plugin that blocks edits

---

**Q8.** When should you use the Agent SDK instead of `claude -p` in a script?

A. When you need the agent logic inside your own application and want its messages streamed to your code
B. When you need a one-time command in the terminal
C. When you need a managed cloud schedule with no code
D. When you need to edit `CLAUDE.md`

---

**Q9.** A user types `/format` and picks a document. Which MCP primitive is this?

A. Tool
B. Resource
C. Prompt
D. Hook

---

**Q10.** During a conversation, Claude decides by itself to look up a record in an external system. Which MCP primitive is this?

A. Tool
B. Resource
C. Prompt
D. Subagent

---

**Q11.** Your app injects a document's text into the conversation when a user types `@report.pdf`, before Claude responds. Which MCP primitive is this?

A. Tool
B. Resource
C. Prompt
D. Skill

---

**Q12.** A company wants the same coding standards in 50 repositories and must enforce some rules. What is the best approach?

A. Copy `CLAUDE.md` into each repository by hand
B. Use a plugin or marketplace for shared skills, managed settings for mandatory rules, and project `CLAUDE.md` for conventions
C. Ask each developer to create personal skills
D. Put hooks only in each developer's home folder

---

**Q13. (Select TWO)** Which two statements about MCP are true?

A. Tools are controlled by the model, so Claude decides when to call them.
B. Resources are meant for actions that change data.
C. Prompts are triggered by the user through a menu, button, or command.
D. MCP and tool use are the same thing.

Choose two: ____ and ____
