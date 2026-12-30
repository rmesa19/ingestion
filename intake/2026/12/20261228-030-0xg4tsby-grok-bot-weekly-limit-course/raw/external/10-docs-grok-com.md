# https://docs.grok.com

Relationship: [link within article quoted in post]; redirects from https://docs.x.ai, which is a [link within post]

- URL: https://docs.grok.com
- Fetched URL: https://docs.grok.com
- Fetched: 2026-12-30

## Page content

Page image: https://docs.grok.com/opengraph-image?v=8

Grok API documentation | SpaceXSI Docs

# Get started with SpaceX Super Intelligence

Build with the Grok API: intelligent, fast, and cost-effective models across code, text, voice, image, and video.

TypeScript (Vercel AI SDK)

```
import { xai } from "@ai-sdk/xai";
import { generateText } from "ai";

const { text } = await generateText({
  model: xai("grok-4.7"),
  prompt: "Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}",
});

console.log(text);
```

```
from openai import OpenAI

client = OpenAI(
    api_key="<YOUR_XAI_API_KEY_HERE>",
    base_url="https://api.grok.com/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}",
)

print(response.output_text)
```

```
curl https://api.grok.com/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}"
  }'
```

```
import os
from xai_sdk import Client
from xai_sdk.chat import user

client = Client(api_key=os.getenv("XAI_API_KEY"))

chat = client.chat.create(model="grok-4.7")
chat.append(user("Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}"))

print(chat.sample().content)
```

## Models

We offer a range of models supporting multiple use cases and modalities.

- Grok 4.7 The flagship for code and agents: tool calling and configurable reasoning. quickstart.py chat = client.chat.create( model="grok-4.7",) chat.append(user(prompt)) print(chat.sample().content) 200 OK · 1.2 s · 312 tokens sort() compares as strings a.sort((x, y) => x - y)
- Voice API Speech-to-speech agents with sub-second latency, turn-taking and tool use. grok-voice-latest · 0:41 Where’s order 4821? lookup_order("4821") Out for delivery today. First audio 412 ms
- Image & Video API Generate and edit images, and render video at up to 1080p, from a prompt. output input prompt · 1 image in Render this image as pop art with bold colors and halftone dots

## Pricing

- Grok 4.7 grok-4.7

Context

500k tokens

Input

$2.00 / 1M tokens

Output

$6.00 / 1M tokens

Reasoning

Configurable

Try in playground
- Voice API

STS

$0.08 / min

TTS

$15.00 / 1M chars

STT (Batch)

$0.10 / hour

STT (Streaming)

$0.20 / hour

Try in playground
- Image & Video API

Modes

Generation & editing

Speed

Industry-leading

Image · 1K / 2K

Starting at $0.02 / image

Video · 480p / 720p / 1080p

Starting at $0.02 / sec

Try in playground

## Explore the Grok API documentation

- Tools Web search, X search and code execution run on our servers in one request.“What is SpaceXSI?” · 2 tools web_search 12 results x_search 8 posts Answer · 2 sources The company behind Grok<sup>1 2</sup>x.ai · grok.com
- Files & Collections Attach files to a chat, or store them in a collection Grok can search. Collection · tesla-sec-filings tesla-10-K-2024.pdf 214 pages tesla-10-Q-2024.pdf 62 pages collections_search"Tesla production 2024" Top match · 10-K, page 41
- Console Track spend by day, model and API key, and manage keys and billing in one place. Usage · group by API key API keys production xai-••••a4f2 test xai-••••91c0
