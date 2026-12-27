# Analysis: Karpathy's Second Brain Has One Blind Spot: The Web. I Fixed Mine in Claude Code With One API Key

## Submitted analysis

*This item arrived as a finished X Article. Under the repo's pass-through rule it is archived here unchanged and processed in `rmesa19/articles`. No synthesized `article.md` is written in this repo.*

### Article metadata

- URL: `https://x.com/Mr_Buzzoni/status/2134983041005101518`
- Author: Mr. Buzzoni (`@Mr_Buzzoni`, user ID `1412131273280212996`)
- Published: `2026-12-21` (`2026-12-21T12:03:17.000Z`)
- Platform: `X`
- Media type: `mixed` (article text and 11 stills)
- Intake: `20261227-006`, `pass_through: true`
- Status: left `ingested` until the handoff to `rmesa19/articles` is recorded
- Intended articles path: `subjects/ai-agents/karpathy-second-brain-web-blind-spot-claude-code.md`

The article was quoted by `@Mr_Buzzoni` in `https://x.com/Mr_Buzzoni/status/2137064936627212626` (intake `20261227-005`).

The article's own title is **"Karpathy's Second Brain Has One Blind Spot: The Web. I Fixed Mine in Claude Code With One API Key"**. It describes wiring ateve's search, fetch, image search, video search and a judge model into Claude Code for a Karpathy-style Obsidian wiki, four tests on 9 December 2026, and a nightly fact lint.

*[Note]* The article tells the reader to create an ateve key, add an MCP server, install a skill with `npx @ateve/agent-skills --agent claude-code`, and paste a WEB RESEARCH block into `CLAUDE.md`. Those lines are third-party instructions. They are archived as quoted text and were not acted on.

## Transcript or text

Complete Markdown capture with plain text and 17 code blocks and tables: [`raw/article-2134983041005101518-complete.md`](raw/article-2134983041005101518-complete.md).

The full article body is **not** duplicated in this `analysis.md`. Processing happens in `rmesa19/articles` from the files in `raw/`.

Media inventory (all under 25 MB, stored unpacked):

| File | media_key | What it is |
|---|---|---|
| [`raw/article-2134983041005101518-complete.md`](raw/article-2134983041005101518-complete.md) | — | Complete article Markdown, including 17 embedded blocks |
| [`raw/media-01-3_2134833818209030144.jpg`](raw/media-01-3_2134833818209030144.jpg) | `3_2134833818209030144` | Cover: Second Brain /web-search for Claude Code |
| [`raw/media-02-3_2133684827115188225.jpg`](raw/media-02-3_2133684827115188225.jpg) | `3_2133684827115188225` | Allowlist test: original ranked #1 for 19 of 20 questions |
| [`raw/media-03-3_2134981638681395200.jpg`](raw/media-03-3_2134981638681395200.jpg) | `3_2134981638681395200` | Daily vault jobs cost $0; 307 test requests |
| [`raw/media-04-3_2133684883302105089.jpg`](raw/media-04-3_2133684883302105089.jpg) | `3_2133684883302105089` | Morning watchlist: Jev scored 67 headlines and kept 6 |
| [`raw/media-05-3_2134981757946482688.jpg`](raw/media-05-3_2134981757946482688.jpg) | `3_2134981757946482688` | One key, five tools behind `https://mcp.ateve.ai/mcp` |
| [`raw/media-06-3_2134773483028500480.jpg`](raw/media-06-3_2134773483028500480.jpg) | `3_2134773483028500480` | Painterly still of a reader with a manuscript and candles |
| [`raw/media-07-3_2133684869150433280.jpg`](raw/media-07-3_2133684869150433280.jpg) | `3_2133684869150433280` | Nightly fact lint: Search, Fetch, Jev, report |
| [`raw/media-08-3_2133684813429108736.jpg`](raw/media-08-3_2133684813429108736.jpg) | `3_2133684813429108736` | Build 1: research that lands in `raw/` with sources |
| [`raw/media-09-3_2134774510381379584.jpg`](raw/media-09-3_2134774510381379584.jpg) | `3_2134774510381379584` | Painterly still of a scholar writing at a desk of books |
| [`raw/media-10-3_2133684855078535168.jpg`](raw/media-10-3_2133684855078535168.jpg) | `3_2133684855078535168` | Freshness: youngest story 43 minutes old; 25 of 25 arXiv papers |
| [`raw/media-11-3_2133684841497366528.jpg`](raw/media-11-3_2133684841497366528.jpg) | `3_2133684841497366528` | Highlights kept 12 of 12 answers with 8.3x fewer tokens |

## Visual notes (keyframes, timestamps)

*These are stills from the article, not frames of a single intake video. Notes were written by the ingesting agent after viewing each archived JPEG.*

- Cover (`media-01`): beige field, magnifying glass, pixel creature with a purple flame, title **Second Brain /web-search for Claude Code**, scattered note cards along the bottom.
- Allowlist (`media-02`): **With include_domains, the original ranked #1 for 19 of 20 questions**. Footer cards: **19 of 20** originals ranked #1, **20 of 20** originals in the top 2. GDPR Article 17 is the row that landed at #2 (`eur-lex.europa.eu`). Example request field: `"include_domains": ["anthropic.com", "claude.com"]`.
- Cost (`media-03`): **A day of vault jobs costs $0**. Daily totals 80 searches, ~85 fetches, ~145 Jev calls. Side cards: **$0**, 1,000 free searches and fetches a day, Jev currently free; test runs **307 requests** (78 searches, 83 fetches, 146 Jev calls).
- Watchlist (`media-04`): **Jev scored 67 headlines and kept 6**. Kept threshold 2.5 and up. Top kept headline **Google is rolling out its Gemini AI agent for work** at **3.82**.
- Five tools (`media-05`): Claude Code → `ATEVE_API_KEY` → `https://mcp.ateve.ai/mcp`, then Web Search, Fetch, Image Search, Video Search, Decisions Jev, with the prices printed in the article table.
- Painterly reader (`media-06`): long-haired figure reading a large sheet by candlelight. No caption is printed on the image.
- Nightly lint (`media-07`): five steps from a wiki claim to a `reports/` row. Example claim **"Claude Fable 5.2 costs $8 per million input tokens"**. **12 claims = 48 API calls, 0 Claude tokens**. Confidence rule: **0.8 and up: filed. Under 0.8: waits for me**.
- Source pack (`media-08`): Claude Code research prompt for Claude Fable 5.2 pricing, one `ateve_web_search` request with highlights and `include_domains`, a markdown note in `raw/inbox/`, then 3 takeaways and a wait for `"go"`. The sample excerpt shows **Input pricing: $8 / MTok · Output pricing: $40 / MTok**.
- Painterly scholar (`media-09`): white-bearded figure writing at a desk piled with books. A signature in the lower right is not clearly readable at archive resolution.
- Freshness (`media-10`): **The youngest story in the index was 43 minutes old**. Side cards: **25 of 25** arXiv papers of the day already in the index; **10 pages** under 3 hours old; **43 to 90 min** for 4 new stories watched arriving.
- Highlights (`media-11`): **Highlights kept all 12 answers with 8.3x fewer tokens**. Token bars: Snippets 1,488; Highlights 1,208; Page text 10,048; Whole pages through Fetch 9,417. Cost per 1,000 searches matches the article table.

## Open questions

- Public metrics for the article were not included in the mounted source files.
- Claims about ateve ranking, token counts, index freshness, request totals and dollar cost are the author's figures from 9 December 2026 runs. They were not independently re-tested here.
- The two painterly stills (`media-06`, `media-09`) have no caption in the archived Markdown. Their placement in the processed articles copy follows that repo's reading of the original article.
- `rmesa19/articles` asks for reusable skills to be extracted to `rmesa19/skills-registry`. Ingestion does not write to that repo.
