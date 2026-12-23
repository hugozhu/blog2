# Image generation reference (providers, prompts, style)

## Provider: Gemini (default — `gemini-image` plugin)

Active provider: `gemini-image` → `gemini-3.1-flash-image` via self-hosted proxy at `192.168.1.1:4000`.

### Size Constraints — Critical

Gemini only accepts specific sizes. Smaller dimensions return 400 errors:

| aspect_ratio | Size | Status |
|:---|:---|:---|
| landscape | `1280x896` | ✅ Works |
| square | `1024x1024` | ✅ Works |
| portrait | `1024x1536` | ✅ Works |
| landscape | `1280x720` | ❌ 400 error |
| portrait | `720x1280` | ❌ 400 error |

**NOTE: Gemini API currently returns 2752×1536 for `landscape` aspect ratio** (≈1.79:1, already landscape). NO center-crop needed — just resize to target width with Pillow.

If the API behavior changes again (e.g., returns square 2048×2048), fall back to center-crop with `scripts/crop-to-ratio.py` or manual Pillow crop.

If 400 errors persist, verify `_SIZES` dict in `~/.hermes/plugins/image_gen/gemini-image/__init__.py`.

### Chinese Prompts — Fully Supported

Gemini handles Chinese prompts natively. **For Chinese-context blog illustrations, use Chinese prompts** — better results with Chinese text rendering and cultural context.

## Provider: Wan2.7 (fallback — `wan2.7-image-pro`)

If switched to Wan2.7, apply these rules before retrying on errors:

1. **Aspect ratio**: only `square` is reliable. `landscape` and `portrait` often return 400 errors. Always start with `square`.
2. **No CJK characters in prompts** — translate to English first.
 - ❌ `「A cute young foal (小马), soft brown coat...」`
 - ✅ `「A cute small pony, brown coat, white forehead marking...」`
3. **Keep prompts short** — 1-2 concise sentences with key visual elements. Long paragraphs fail.
4. **Avoid parenthetical explanations** — `(neural network pattern)` confuses the API.

### Wan2.7 Retry Strategy

When a prompt fails, simplify in this order (do NOT retry the same prompt 3+ times):
1. Remove non-English text → retry
2. Shorten to ≤2 sentences → retry
3. Switch to `square` aspect ratio → retry
4. Remove abstract/technical qualifiers → retry

## Provider Selection

Active provider is set via `image_gen.provider` in `config.yaml`. Switch with:
```bash
hermes config set image_gen.provider gemini-image   # or wan27
hermes config set image_gen.model gemini-3.1-flash-image  # or wan2.7-image-pro
```
Requires `/restart` to reload plugin. **Default**: `gemini-image`.


## Prompt Engineering for Gemini

- **Long, detailed prompts work** — unlike Wan2.7's 1-2 sentence limit, Gemini handles multi-sentence narrative prompts well
- **CJK characters are fine** — no need to translate
- **Structural descriptions work** — 「从左到右」, 「三个区域」, 「流水线」 are understood
- **Claude-style keywords**: 极简扁平化, 奶油色背景, 赤陶橙色, 暖棕色, 温暖克制, 干净, 无阴影
- **Flowchart keywords**: 圆角矩形节点, 箭头连接, 分组标签, 虚线反馈回路

## Blog Illustration Style Preferences

**User prefers Claude-style warm flat design** for blog illustrations. Key characteristics:

- **Color palette**: 奶油色背景（cream #FAF7F2）、赤陶橙色（terracotta #CC785C）、暖棕色文字（#5C4A3A）
- **Style**: 极简扁平化、温暖克制、无阴影无 3D、像 Claude/Anthropic 官网插画
- **Text**: 用中文标注关键节点名称和分组标签，中文必须清晰可读
- **Negative constraints**: 不要卡通人物、不要深色背景、不要赛博朋克、不要 3D 效果、不要阴影

### Two main layout patterns

**Pattern A: Infographic / Comparison diagram** (preferred for conceptual posts)

对比式信息图，左右分栏或上下分层，视觉隐喻清晰。适合「A vs B」「旧范式 vs 新范式」类文章。

```
极简扁平化信息图插图，奶油色背景（#FAF7F2）。中文文字，清晰可读。
暖色调色板：赤陶橙色（#CC785C）、暖棕色（#5C4A3A）。

顶部居中标题：「[标题中文]」，深棕色粗体。

画面分为左右两半，中间用虚线分隔。
左半标注「[概念A]」：[描述左侧视觉元素]
右半标注「[概念B]」：[描述右侧视觉元素]

底部：[总结性视觉元素，如箭头、公式、阶梯]

风格：扁平矢量信息图，干净几何图形，大量留白，专业编辑风格。
```

**Pattern B: Flowchart / Pipeline** (for technical process posts)

流水线式流程图，从左到右叙事。适合技术实现、工作流类文章。

```
极简扁平化技术流程图插图，Claude 风格配色：奶油色背景、赤陶橙色节点、暖棕色文字。
画面中央是一条从左到右的水平流水线，[N]个圆角矩形节点用箭头连接：
第一个节点写「① [名称]」下方小字「[功能]」
第二个节点写「② [名称]」下方小字「[功能]」
...
节点下方有浅色分组标签：「[分组1]」「[分组2]」「[分组3]」。
整体风格极简、温暖、克制，扁平化设计，无阴影无3D，像 Claude 官网插画。不要卡通人物，不要深色背景。
```

For narrative/story illustrations, use a three-zone layout with the same warm color palette instead of dark/tech style.

**CRITICAL: Blog illustrations MUST be landscape 16:9, never square.** Gemini API always returns 2048×2048 regardless of size parameter — always center-crop with Pillow after generating. Verify dimensions before inserting. User has explicitly corrected this multiple times.

## Sending Images via Messaging

When sending generated images to DingTalk or other platforms:

```
send_message(target="dingtalk", message="Caption text MEDIA:/path/to/image.png")
```

Use the `MEDIA:` prefix with the local file path. The platform delivers it as a native media attachment.



Large images (photographs, diagrams, sketchnotes) should use the **thumbnail + click-to-enlarge** pattern. Never embed full-size images directly.

For AI-generated images (Wan2.7, Gemini, etc.), see the **Auto-Illustration** section above for provider quirks, prompt patterns, and post-processing pipeline.

### Thumbnail Generation

1. **Save original** to `static/img/{YEAR}/{filename}.png` (keep original format)
2. **Generate JPG thumbnail** at 800px width, quality 85 (see code in Step [4])
3. **Naming convention**: `{filename}-thumb.jpg` (always JPG)

### Markdown Insertion

```markdown
[![Alt text](/img/{YEAR}/{filename}-thumb.jpg)](/img/{YEAR}/{filename}.png)
```

- Alt text should be descriptive
- Click opens original PNG in new tab
- Place image after opening paragraph(s), immediately before `<!--more-->` (separator goes right after the banner)

### Why JPG over PNG for thumbnails

| Format | Typical Size (800px) | Notes |
|--------|---------------------|-------|
| PNG | ~175KB | Lossless, overkill for thumbnails |
| JPG q=85 | ~111KB | Good quality, used as default |
| JPG q=65 | ~71KB | Smaller, acceptable for simple diagrams |

---

