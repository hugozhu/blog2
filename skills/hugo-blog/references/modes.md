# HOW TO USE — modes & patterns (reference)

## Mode A: One-shot generation

Input example: `写一篇：为什么大多数 AI Agent 落地失败？`

1. Planner determines type (usually hybrid)
2. Enforce scenario-driven opening
3. Generate full structured blog
4. Auto-generate illustration
5. Evaluate score
6. If not good enough → rewrite
7. Show draft → user confirms → publish

## Mode W: 公众号 / 朋友圈发布（MANDATORY when user mentions 公众号/朋友圈/WeChat）

当用户说「发公众号」「发朋友圈」「写一篇要转发的」或类似意图时，**必须**先加载 `references/wechat-audience.md`，然后：

1. **主动建议选题方向**——基于受众画像（36-45 岁管理者）和爆款公式（身份焦虑 × 反直觉判断 × 真实故事 × 可转发金句），给出 2-3 个选题方向
2. **主动建议公众号标题**——用「管理者语言」而非「开发者语言」，标题里不出现「最佳实践」「Harness」「Coding Agent」等开发者术语
3. **博客标题和公众号标题分开**——博客标题给开发者（SEO），公众号标题给管理者（传播）
4. **发布节奏建议**——每 3 篇技术文插 1 篇价值观/判断力文（价值观文 = 朋友圈流量放大器）
5. 正文写作流程不变（Planner → Style → Generator → Illustration → Evaluator → Publisher）

### 公众号标题规则

- 标题里优先出现：人、故事、反直觉判断、身份词（老板/管理者/团队）
- 标题里避免：最佳实践、Harness、Coding Agent、CI/CD、SDK、CLI
- 标题模式参考：
  - 「一个不会 ___ 的人，用 AI 做了 ___」
  - 「为什么 AI ___，都不太灵」
  - 「AI 最大的价值不是 ___」
  - 「你的下一个 ___，不需要 ___」
  - 「AI 不会让你更聪明，但会让你 ___」

## Mode B: Iterative section-by-section

When the user wants to discuss and refine each section:

1. Write Part 1 (opening + first major section) → user reviews
2. Write Part 2 based on user feedback → integrate into same file via `patch`
3. Fix section numbering cascade (一→二→三, 1.1→2.1, etc.)
4. Update ending (remove 「下一篇」 references if consolidated into single post)
5. Final review → user confirms → publish

Key pitfalls:
- When inserting a new section at the beginning, ALL subsequent section numbers must be updated
- Use `patch` mode with `replace` for each numbering change — do NOT rewrite the whole file
- If the original draft referenced 「下一篇」, update the ending to be self-contained

## Mode C: Conversation-as-Draft

User has a real-time design conversation, iterates through approaches, then says 「发布」.

1. User starts with a general question or problem
2. Through conversation, designs are iterated
3. User narrows scope and specifies exact shape through follow-up questions
4. User provides a specific real case study (e.g., War Room Scrum)
5. User says 「发布」— synthesize the conversation into a blog post
6. Auto-generate illustration (see Step [4])
7. Run typography fix, show draft to user for review

### Key rules
- **Use the FINAL converged design**, not the iteration journey. The reader doesn't need the rejected alternatives.
- **The conversation IS the case study research.** Extract real details (formats, metrics, prompts) from the conversation, not invented examples.
- **The specific case the user gives is the thread-through case.**
- **Prompts and templates discussed in conversation are blog content.**

### What to include from the conversation
- Final architecture/workflow diagrams (ASCII if discussed)
- Specific prompt templates that were iterated on
- Real data formats and field structures
- Comparison tables (traditional vs AI-native, before vs after)
- The user's own framing (「周报不是写出来的，是长出来的」)

### What NOT to include
- Rejected alternatives from earlier in the conversation
- The meta-conversation about how the design evolved
- Intermediate designs that were superseded

## Mode D: User-Provided Outline Expansion

When the user provides a **complete outline** with ASCII diagrams, tables, section structure, and key phrases already done:

1. **Preserve ALL user content verbatim** — ASCII art, tables, key phrases, section titles, quotes. Do NOT rewrite or 「improve」 the user's structural elements.
2. **Expand prose around the skeleton** — add connecting paragraphs, narrative flow, and context. Each section gets 1-3 paragraphs of prose.
3. **Add at most 1-2 new sections** — if the outline needs a conclusion or 「how to get started」 section, add it minimally.
4. **Use the user's own phrasing as section hooks** — memorable phrases from the outline become opening lines or section headers.
5. Auto-generate illustration (see Step [4])
6. Run typography fix

### Key rules
- **Do NOT replace user's ASCII diagrams with mermaid or prose** — the user chose ASCII deliberately.
- **Do NOT add web research** — the outline IS the research.
- **Do NOT restructure sections** — the order and hierarchy are intentional.
- **The agent's value-add is prose quality and narrative flow**, not content direction.

## Mode E: Research-Driven Outline-First

For posts where the user provides a topic + angle (not a conversation to synthesize):

1. **Outline first** — produce a structured outline with key arguments, a table/framework, and ask the user to confirm direction
2. **User refinement** — user may ask to add specific angles (e.g., 「结合 Claude Code 实际案例」)
3. **Web research** — 3-6 web searches + extracts to find real case studies, data, authoritative sources
4. **Full draft** — write to `content/post/{YEAR}/{ID}-{slug}.md` with all research integrated
5. Auto-generate illustration (see Step [4])
6. Run typography fix and show draft to user for review
7. User says 「发布」 — commit and push

### Key differences from Conversation-as-Draft
- No prior conversation to mine — content comes from web research + domain knowledge
- Outline confirmation prevents wasted effort on wrong direction
- Real case studies from web research replace conversation-derived examples
- Blog post 239 (Harness Engineering) is a canonical example of this workflow

## Writing patterns that work well

- **Metaphor-driven explanation**: Use concrete animal/object metaphors for abstract concepts (e.g., 🐰兔子/🐢乌龟 for System 1/System 2)
- **Interactive hook**: Include a classic test or puzzle that lets the reader experience the concept firsthand
- **Accessible conceptual sections**: When explaining theory/frameworks, keep it 「浅显易懂」
- **Single complete post preferred**: Even if the topic is large, consolidate into one post with clear sections rather than splitting

---

