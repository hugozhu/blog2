# Pitfalls (reference)

- **Never auto-publish** — always wait for user confirmation before git push
- **`<!--more-->` placement** — immediately after the header banner image, never after the thesis sentence or a body infographic; the homepage excerpt is hook + banner only
- **SSH key** — blog2 needs `id_ed25519` for push (not `wiki_rsa`, not `id_rsa`)
- **Case studies must be real** — user rejects abstract/hypothetical examples
- **Depth over breadth** — user prefers deep exploration of 2-3 cases over shallow coverage of many
- **Post ID must be sequential** — check latest ID in year directory before creating new file
- **Illustrations MUST be landscape** — Gemini returns 2752×1536 (already landscape). Resize to target width for < 1MB PNG. If API returns square, center-crop with Pillow. Verify dimensions before inserting.
- **Never skip illustration generation** — every blog post needs a header illustration. Generate automatically after writing, before showing draft.
- **Always add `share_img` to front matter** — after generating illustration, add `share_img: "/img/{YEAR}/{slug}.png"` to front matter (after `date` field). This ensures correct preview image when sharing on x.com/Twitter and other social media.
- **Use subtitle as image alt text** — the markdown image link MUST use the article's subtitle as alt text: `[![{subtitle}](/img/{YEAR}/{slug}-thumb.jpg)](/img/{YEAR}/{slug}.png)`. Never use generic text like "描述性 alt text".
- **Prefer infographic/comparison style** — user rejects generic flowcharts for conceptual posts. Use comparison layout (Pattern A) for paradigm-shift / A-vs-B topics.
- **Conversation-as-draft: don't show the iteration journey** — when user iterates through designs then says 「发布」, the blog post uses only the final design.
- **User's own phrasing is gold** — when the user coins a memorable phrase (e.g., 「周报不是写出来的，是长出来的」), use it in the blog post opening or section headers.
- **Scope mismatch** — when writing about long-horizon Agent challenges, never use single-turn approval cases.

---

