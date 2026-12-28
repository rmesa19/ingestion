# Opus 5.6: How to Build a 3D Motion Factory (Full Course)

- **Author**: Alex (`@de1lymoon`), author ID `962314221211062273`
- **Post URL**: https://x.com/de1lymoon/status/2135367377093050517
- **Article URL**: https://x.com/i/article/2131342090516766720
- **Created**: 2026-12-22T13:30:30.000Z
- **Relationship**: `[article quoted in post]` by https://x.com/de1lymoon/status/2137302400721379668

![Cover image](article-media/cover-HaJX4z7WUAA3ryR.jpg)

---

Opus 5.6 came out on December 21, 2026, and Anthropic says its biggest gains are in vision and spatial work, 3D models included ([launch post](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)).

- This course is my full **3D pipeline retuned **for it: 7 lessons, every prompt included, from an empty Blender file to a rendered shot.

You need **three **things to follow along: a Claude plan with Opus 5.6, Blender, and a GPU that can run Cycles.

> I work on an RTX 4070 with 12 GB. Every prompt has braces. Fill them in and paste.

One warning before we start. Opus 5.6 is a language model that writes code. Anthropic says it plainly: it makes images and video by writing software. So the whole course is about one skill: telling it what to build, then making it look at its own result.

## What changed for 3D

Opus 5.6 sees space better than Opus 5.5, and the launch numbers show how much. The price stayed at **$4** input and **$20** output per million tokens.

|  Test | Opus 5.5  |  Opus 5.6 |
| --- | --- | --- |
|  BenchCAD 2.1, with tools | 65.3%  |  91.4% |
|  Jigsaw puzzle solved by mouse, 5 runs |  0 finished |  5 finished, 13 to 17 min each |
| Circuit board that works as a motor, 5 attempts  |  0 passed all checks | 3 passed all checks  |
| Known issues found in construction drawings  | 19%  |  36% |

**Posts from launch day:**

> the launch thread. Anthropic calls out vision and spatial awareness as the main jump over Opus 5.5:

> **Embedded post 1 of 11**: Claude (@claudeai) — https://x.com/claudeai/status/2135097185549070631
> Created: 2026-12-21T19:36:51.000Z
>
> Introducing Claude Opus 5.6 and Claude Sonnet 5.6, two much more intelligent models for coding, analysis, and design, with strong safeguards in high-risk areas. https://t.co/tNNnjtIR6m

> one continuous zoom from a redwood forest down to atoms with a live scale bar, built with code

> **Embedded post 2 of 11**: Claude (@claudeai) — https://x.com/claudeai/status/2135097194029949001
> Created: 2026-12-21T19:36:53.000Z
>
> Opus 5.6 is much better than Opus 5.5 at building simulations and visualizations.
>
> Here, it used code to build one continuous zoom from a redwood forest down to the atoms, with a scale bar showing the zoom level. https://t.co/YEJS7F7eEh

> a racing sim that Opus 5.6 one-shot entirely in code.

> **Embedded post 3 of 11**: Alex Albert (@alexalbert__) — https://x.com/alexalbert__/status/2135115179168072052
> Created: 2026-12-21T20:48:21.000Z
>
> Racing sim Opus 5.6 one shot entirely in code is looking pretty good https://t.co/f0BGJHRsRW

## {The studio stack}

The studio is four tools: **Opus 5.6** as director and builder, Blender with an MCP server as the workshop, Tripo for characters, and Claude 3D Builds for props.

**Connect Blender first** - the community server is [mcp-for-blender](https://raw.githubusercontent.com/ahujasid/mcp-for-blender/HEAD/README.md), the renamed blender-mcp. In Claude Code it is one line:

```
claude mcp add blender uvx mcp-for-blender

```

Then open Blender, press N in the 3D viewport, find the BlenderMCP tab and start the server.

The split between tools is the most important decision in the whole pipeline. Opus builds from code: **walls, props, terrain, light, cameras**. Faces and bodies built from code come out as boxes and blobs, so characters go through an image-to-3D model and Opus cleans them after.

## Lesson 1: the studio brief

- The first message sets the rules for the whole session, so it goes in once and in full.

Anthropic’s own advice for this model is the same: give it the full problem and a way to check its work, and you can hand it bigger jobs.

```
You are the technical director of my 3D studio. We work in Blender {version} through MCP.

Project: {one line: what the final shot shows}
Look: realistic. Reference images are attached.
Units: meters. Character height: {1.7} m.
Render: Cycles on GPU ({your card}), {1920x1080}, under {2} minutes per frame.

Rules for every stage:
1. Before you build, describe each reference: shapes, proportions, materials, light direction.
2. Write a build plan in stages and wait for my OK.
3. After each stage, render a still from 3 angles and look at it. List what differs from the reference, then fix it.
4. Name every object and collection. No default names.
5. Save the file after each stage as {name}_v{n}.blend.
6. If you skip or shrink a step, tell me which one and why.
```

Rule 6 has a reason. The system card notes that the model sometimes narrows or declines safe work without saying so. A required report on skipped steps makes that visible.

> Anthropic’s guide “Getting the most out of Opus 5.6”. It runs the same prompts on 5.5 and 5.6 side by side.

> **Embedded post 4 of 11**: ClaudeDevs (@ClaudeDevs) — https://x.com/ClaudeDevs/status/2135116570699657491
> Created: 2026-12-21T20:53:53.000Z
>
> You can hand Opus 5.6 bigger jobs once you give it the full problem and a way to check its own work.
>
> We wrote a guide that runs the same prompts on Opus 5.5 and 5.6 side by side, with what we learned about getting the most out of it.
>
> https://t.co/9F1I1HM9NF

> When the brief is accepted, the first real task goes in the same shape: the goal, the reference, then how to check the result

```
Build a {10}-second shot at {30} fps from the attached reference video.
Take from the reference: framing, pacing, light direction, background color.
Do not copy: the subject. Use {my character file} instead.

Work in 3 passes: blockout with primitives, detailed model, materials and light.
After each pass render frames 1, {150} and {300} and compare them to the
same moments in the reference. Fix the biggest mismatch before the next pass.

Deliver: the editable .blend, an MP4, and a list of what still differs from the reference.
```

## Lesson 2: concept to mesh

A character starts as one concept image, becomes a turnaround sheet, and only then becomes a mesh. A model made from a single front view usually has a good face and a melted back.

- Step 1. Generate the concept in any image model. Then ask for the sheet:

```
Make a turnaround sheet of this character: front, left side, back.
Same pose in all three: arms 30 degrees from the body, feet apart.
Flat neutral light, plain grey background, no shadows on the floor.
Keep every detail the same across views: {list 4-6 details: scarf, backpack, belt...}.
```

- Step 2. Send the three views to Tripo as a multiview generation.
- Step 3. Import the result into Blender and hand it to Opus for intake:

```
I imported {name}.glb. Do not change anything yet.
Report: triangle count, number of separate meshes, non-manifold edges,
loose geometry, scale in meters, origin position, texture resolution.
Then render front, side, back and a close-up of the face.
Compare the renders to the attached turnaround sheet and list every mismatch.
```

> the same astronaut reference and the same Blender workflow on two models. He points at detail, shape and textures. Pre-release run

> **Embedded post 5 of 11**: Edgex (@SahilExec) — https://x.com/SahilExec/status/2126661127535050983
> Created: 2026-11-28T12:54:58.000Z
>
> Opus 5.6 is looking seriously impressive.
>
> Same astronaut reference, same Blender workflow, but the difference in actual 3D reconstruction is massive.
>
> The level of detail, shape preservation and textures Opus achieved here is on another level.
>
> This is a huge leap for Al-powered 3D creation.👀 https://t.co/qYEAydzzeY

> a T-rex from one reference, Opus against Astra, with his full Blender MCP prompt in the thread. Pre-release run, model as stated by the author.

> **Embedded post 6 of 11**: coder (@0xCodder) — https://x.com/0xCodder/status/2127024932995391777
> Created: 2026-11-29T13:00:36.000Z
>
> got early access to opus 5.6 before anyone else
>
> threw it against astra 6.2 on a t-rex
>
> top held the shape and the animation
> bottom turned into plastic
>
> same reference. blender doesn’t lie
>
> which one do you think is 5.6?

## Lesson 3: cleanup in Blender

A generated mesh needs four fixes before it can be lit: scale, origin, topology and separation into parts. Opus does all four with Blender Python, and each fix ends with a check.

```
Clean {name} in this order. After each step print the numbers and render one still.

1. Scale to {1.7} m height. Apply all transforms. Put the origin at the feet, object at world zero.
2. Merge vertices by distance. Remove loose geometry. Recalculate normals outside.
3. Report non-manifold edges before and after. Fix what you can and list what is left.
4. Reduce to {60,000} triangles. Keep the face and hands at higher density than the body.
5. Split into parts I will animate or re-material: {body, backpack, scarf, props}.
6. Keep the original mesh in a hidden collection named SOURCE.

Stop if the silhouette changes. Show me before and after side by side.
```

> assets generated through an MCP, rebuilt by Opus 5.6 as 3D models in Blender, assembled in Unreal. Their numbers: 6,580 objects, 779 NPCs, 8 hours, 171 million tokens.

> **Embedded post 7 of 11**: Higgsfield AI 🧩 (@higgsfield_ai) — https://x.com/higgsfield_ai/status/2135126951614689371
> Created: 2026-12-21T21:35:08.000Z
>
> Claude Opus 5.6 + Higgsfield MCP + Blender + Unreal Engine = AAA-level open-world game
>
> > Connected Higgsfield MCP to Claude to generate characters, vehicles and environmental assets
> > Had Opus 5.6 reconstruct the assets as detailed 3D models in Blender
> > Assembled the full game in Unreal Engine with 6,580 objects, 779 NPCs and custom vehicle physics
>
> 8 hours of work and 171 million tokens from initial concept to final build.

## Lesson 4: materials and light

Realism in a render comes from three things: uneven surfaces, soft edges and motivated light. A clean mesh with one flat color and one lamp looks like plastic on any model.

> Materials first:

```
Build PBR materials for {name} with Principled BSDF. For each part:
- base color from the texture, with a slight noise-driven color variation
- roughness from a map or a procedural mix, never one flat value
- a normal or bump layer for small surface detail: {fabric weave, scratches, pores}
- edge wear where parts touch or rub: {straps, corners, soles}
Add a bevel modifier of {2} mm on every hard edge.
Render each material on a test sphere and on the model. Show both.
```

> Then light and camera:

```
Set up the shot.
Light: one HDRI for fill at low strength, one key area light at 45 degrees,
one rim light behind the subject. Name the real source each light stands for.
Camera: {85} mm, f/{2.8}, focus on the eyes, subject on a third.
Color: AgX view transform, medium-high contrast look.
Ground: a surface with its own roughness variation so the contact shadow reads.
Render at {128} samples with denoise. Look at the image and tell me
what still looks like CG: list 5 things, most visible first.
```

## Lesson 5: the render, look, fix loop

The loop is the core of the studio: render a cheap frame, score it against the reference, fix the weakest part, repeat. Opus 5.6 reads images well enough to run this without you in the chair.

```
Run a review loop on the current shot. Max {5} rounds.

Each round:
1. Render at 25% resolution, {64} samples.
2. Put the render next to the reference. Score 1-10 on:
   silhouette, proportions, materials, light, composition.
3. Pick the lowest score. Write one sentence on what is wrong and one on the fix.
4. Apply only that fix. Save as {name}_r{round}.blend.

Stop when every score is 8 or higher, or after the last round.
At the end give me a table: round, lowest score, fix applied, new score.
Do not raise a score unless the render changed.
```

> a DeLorean built in Blender with Python only. The model renders a snapshot after every stage, checks it and fixes what is off. The right half of his video is those snapshots. Pre-release run, 21 minutes.

> **Embedded post 8 of 11**: noclipepe (@noclipepe) — https://x.com/noclipepe/status/2126381294569292123
> Created: 2026-11-27T18:23:01.000Z
>
> Opus 5.6 vs GPT-6.2 Astra built a DeLorean in Blender
>
> No 3D assets. Nobody touched Blender. Just Python
>
> Opus 5.6: 21 min, routing
> GPT-6.2 Astra: 11 min, $1.08
>
> How it works:
> · the model writes a Python script, Blender runs it in the background
> · after every stage it renders a snapshot, checks it and fixes what's off
> · the right side of the video is exactly those snapshots
>
> Free template + prompt in the reply

## Lesson 6: animation

Camera moves and prop motion come from code, and character body motion comes from mocap. I tried code-keyed walk cycles on a hero character and they looked stiff, so my characters get a Mixamo clip and Opus does the rest.

The prompt after you add the clip:

```
I added a Mixamo clip {clip name} to {name}. Do this:
1. Check the rig: bone count, missing weights, parts that do not follow the body.
2. Fix foot sliding: the planted foot must not move on the ground plane.
3. Loop the clip so the last frame matches the first. Bake to {30} fps.
4. Add secondary motion to {scarf, backpack straps} with a simple lag, 2-4 frames.
5. Render a 2-second preview from the side and from the front. Tell me where it breaks.
```

## Lesson 7: props with Claude 3D Builds

Claude 3D Builds is the new artifact type for solid objects, and it covers the props in your scene. It takes a description, a photo, a sketch or a CAD file and returns a 3D model you can refine. It is in beta on Pro, Max and Ultra.

```
Use 3D Builds. Design {a brass camping kettle} for a character who is {1.7} m tall.
Size: {18} cm tall, {14} cm wide. Wall thickness {1.5} mm.
Parts: body, lid with knob, folding handle, spout.
The handle must fold flat against the body without touching the spout.
Show me the model, then list the 3 dimensions I am most likely to want to change.
```

Then export. 3D Builds gives you STL or 3MF for printing and STEP for CAD. For Blender take the STL, import it and send it through the Lesson 4 material prompt.

> quotes the @ClaudeDevs beta announcement. His take, in Japanese: it does the modeling and the validation itself, then explains how to build the thing with animation.

> **Embedded post 9 of 11**: Gota (@gota_bara) — https://x.com/gota_bara/status/2135114351392731250
> Created: 2026-12-21T20:45:04.000Z
>
> Claude 3D Builds、かなり面白いな！
>
> 3Dモデリングやその検証を勝手にやってくれて、なおかつ完成したシミュレーション、作り方までアニメーションつきで懇切丁寧に教えてくれる！
>
> 限りなく物理世界のハードウェア設計の障壁を下げてくれていて、あとは手を動かすかどうか！ https://t.co/YKO00X0mtC https://t.co/MEB8Qkdsga

> reindeer built in 3D with Opus 5.6, each one a step further into a run, so a spinning platform shows one reindeer running. 170,000 hairs each, all in code. His feed also shows the “Try it” feature of 3D Builds.

> **Embedded post 10 of 11**: aneri (@0xaneri) — https://x.com/0xaneri/status/2135157560034595317
> Created: 2026-12-21T23:36:46.000Z
>
> The coolest feature in Claude 3D Builds is "Try it." 
>
> It puts your design in a real environment with the exact objects needed to test for it.
>
> For my laptop stand, it docked my three devices and ran a nudge test to make sure nothing would tip over.
>
> For my chess book, I can play a game and see the special Trojan horse knights I designed on the board.
>
> For a plant I'm designing where every leaf is a coaster, it added a mug so I can simulate placement. 
>
> For a sweater ornament, it showed how it would hang on a Christmas tree. 
>
> So good.

## {Effort levels and cost}

Run the studio on Medium or High. From Low to Max the score moves only 6 points on the Artificial Analysis index

and from High to Max the cost per task goes up more than 5x

|  Effort |  Intelligence Index v5.1 | Cost per task  |
| --- | --- | --- |
|  Low |  59 |   |
|  Medium (default) |  59 |   |
| High   |  61 | $2.12  |
|  xhigh |  62 |  $3.35 |
|  Max |  65 |  $11.37 |

## {What still goes wrong}

Opus 5.6 has five weak spots in 3D work, and each one has a fix in this course.

1. Faces and bodies from code. They still come out blocky. Fix: Lesson 2, image-to-3D first.
2. Quiet shortcuts. The system card says the model sometimes narrows a task without telling you. Fix: rule 6 in the brief.
3. Self-grading. It will call a render good if you let it. Fix: scores against a reference, one fix per round.
4. Character motion from code. Stiff. Fix: mocap for bodies, code for cameras and props.
5. Taste. One early tester wrote that textures got better while taste did not. Fix: you pick the references and you approve the plan.

> a Blender output test on the routed pre-release model. He found it weaker than Fable 5.2 when pushed hard.

> **Embedded post 11 of 11**: Chris (@ChrisGPT) — https://x.com/ChrisGPT/status/2126074296279699733
> Created: 2026-11-26T22:03:07.000Z
>
> Opus 5.6 (next) / Sonnet (next) blender output test. The reason I think this could be a Sonnet model is because it shares the same personality, and the quality of outputs is not as good as Fable 5.2 when I really push it. 
>
> I am being routed to a separate model and the results from this few-shot are still pretty good. 
>
> Even with the same prompts as other creators the routed version is coming up with subpar results. If this was a sonnet model id be quite happy with the quality.

## - 10 more prompts for daily work - 

These ten cover the jobs that come up in every project after the lessons are done. Each one ends with a check, same as the rest of the course.

> Prompt 1. Reference breakdown before any build:

```
Look at the attached reference. Do not build yet.
List: main shapes as primitives, proportions as ratios, materials per part,
light sources with direction and color, camera height and focal length guess.
Then name the 3 hardest parts to build and how you would do each.
```

> Prompt 2. Environment from code:

```
Build the set around {name}: {a workshop corner, 4 x 4 m}.
Floor, two walls, {workbench, shelf, lamp, 12 small props}. Real-world sizes in meters.
Scatter the small props with random rotation and no intersections.
Render a top view and the camera view. List every object that floats or clips.
```

> Prompt 3. Detail pass on one hero prop:

```
Take {prop} and add a second level of detail: screws, seams, labels, dents, a worn edge.
Keep the silhouette. Stay under {20,000} triangles.
Render a close-up before and after at the same angle.
```

> Prompt 4. UV and texture check:

```
Check UVs on every mesh in the scene. Report: overlapping islands, stretched areas,
texel density per object, textures above {2K} on objects smaller than {10} cm on screen.
Fix overlaps. Show a checker-map render so I can see stretching.
```

Prompt 5. Three light moods on one sheet:

```
Keep the scene and camera. Build 3 light setups as separate view layers:
{overcast noon}, {golden hour}, {night with one practical lamp}.
Render each at 25% and put them side by side in one image.
Tell me which one reads the character best and why.
```

Prompt 6. Turntable for a post:

```
Make a {6}-second turntable of {name} at {30} fps: 360 degrees, constant speed,
first and last frame identical so it loops. Neutral studio light, grey backdrop with a soft floor shadow.
Render frames 1, {45}, {90}, {135} and check that nothing pops or flickers.
```

Prompt 7. Fix a bad render:

```
This render is wrong: {fireflies / black patches / pink textures / noise in shadows}.
Find the cause before you change anything. Check: light paths, clamp values,
missing texture files, normals, overlapping faces, emission strength.
Tell me the cause, apply one fix, render again and compare.
```

Prompt 8. Cut render time:

```
One frame takes {4} minutes on {your card}. Get it under {90} seconds with no visible loss.
Try in this order: adaptive sampling, denoise, light bounces, texture sizes, instancing.
After each change render the same frame and report time and what changed in the image.
Roll back any change I would notice at 100% zoom.
```

Prompt 9. Export for a game engine:

```
Export {name} for {Unity / Unreal}: FBX with mesh, armature and all clips, scale 1, transforms applied.
Bake materials to {2K} base color, normal and roughness maps.
Import the file back into an empty scene and print triangle count, bone count,
height in meters and the clip list. Flag anything that differs from the source.
```

Prompt 10. Handoff note for the next session:

```
Write STUDIO_LOG.md next to the .blend. Include: what is done, file versions and what each holds,
render settings, every correction I gave you today as a rule,
what is unfinished and the next 3 steps.
At the start of the next session read this file before anything else.
```

## One person, one GPU, one studio

A shot like this used to take a modeler, a lighting artist and an animator. Now it takes one person with a clear brief and a model that can look at its own render.

The hard part of 3D used to be the software. With Opus 5.6 the hard part is taste: what the shot is, which references you pick, and when you say no to a render that scores 6.

So start small. One character, one prop, one 6-second shot. Run the seven lessons in order and write every correction into your log. By the third shot the brief is yours and the studio works the way you like.

Anthropic gives up to 2x usage on paid plans until January 3. You will not get a cheaper window to build your first shot. Post it and tag me, I want to see what your studio makes.
