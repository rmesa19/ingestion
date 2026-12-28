# Harness, Loops and Graphs: How to Build AI Agents That Actually Finish the Job (full guide)

- **Author**: delost (`@thedelost`), author ID `957074836001579009`
- **Post URL**: https://x.com/thedelost/status/2130631025994629299
- **Article URL**: https://x.com/i/article/2130589683679690753
- **Created**: 2026-12-09T11:49:56.000Z
- **Relationship**: `[article quoted in post]` by https://x.com/qdorianmd/status/2137278632607510665

![Cover image](article-media/cover-HZGCusHW8AAVCuR.jpg)

---

Most people try to make their agents smarter when they should be making their systems better.

Imagine asking two agents to produce the same research report. They have the same model, the same prompt and access to the same documents.

One delivers a convincing report with three invented citations. The other finds its unsupported claims, retrieves missing evidence, repairs the draft and sends you a package you can actually review.

**What changed?**

Not the intelligence of the model. The architecture around it.

The first agent was allowed to generate an answer. The second was running inside a system that could detect when its answer was not ready.

There are three layers behind that difference: the harness, the loop and the graph.

Here is how they work, how they fit together and how to build them yourself.

> **Bookmark this:** 
> I put together a full course on the architecture behind autonomous AI agents, from individual workers to complete multi-agent workflows.

**> https://agentlayers.site/**

Follow me @hanakoxbt, I post practical breakdowns of agent systems and automation every week.

Let's get straight to it.

![Article image 1](article-media/01-HZFjv4XWcAArcVb.png)

## 01. The model is a component, not the system

A model can propose a tool call. Only the surrounding system can enforce its permissions, validate the result and decide whether the workflow is allowed to advance.

**Think about three questions:**

- What resources and powers does the agent have?
- What happens when its first attempt is insufficient?
- How does one piece of work become the input to another?

Those questions correspond to three engineering layers.

The harness owns the execution environment and its boundaries.

The loop owns repeated attempts, feedback and termination.

The graph owns dependencies, branching and the lifecycle of a workflow.

These are responsibilities, not three mandatory libraries. A single Python program can implement all of them. A sophisticated framework can hide them behind one API. Either way, the responsibilities do not disappear.

```
workflow
  graph: choose the next job
    loop: attempt, evaluate, recover
      harness: context, tools, policy, state
        model: propose the next action
```

A stronger model may produce better proposals. It cannot compensate for a permission boundary that does not exist or a system that has no reliable definition of success.

---

## 02. Harness engineering: design the world before the worker

The harness is everything that converts a model's intentions into observable operations.

When a model requests a file, something must resolve its path. When it asks to run a command, something must check whether the command is allowed. When it runs out of context, something must preserve the important state.

A reliable harness does not simply give an agent more tools. It makes the consequences of using those tools predictable.

![Article image 2](article-media/02-HZFkrjaWkAAZOsJ.png)

Let's build a research agent that creates a brief from an approved document collection.

**Start by giving the run a small contract:**

```yaml
task: research_brief
input: research_question
sources: approved_corpus
output: artifacts/brief.md
required:
  - answer the question directly
  - cite evidence for factual claims
  - separate findings from hypotheses
  - disclose unresolved contradictions
forbidden:
  - publish externally
  - access unapproved sources
  - modify source documents
limits:
  attempts: 3
  tool_calls: 40
```

Checking that a citation exists is mechanical. Checking that the cited passage supports a causal claim is harder. The first can be a programmatic test. The second needs a separate evaluation step, and consequential claims may still need human review.

The important thing is that the agent no longer invents its own definition of done.

## Give tools narrow interfaces

A tool should return the information necessary to choose the next action.

Instead of handing the model a shell and asking it to figure everything out, expose operations that match the actual workflow:

```python
search_corpus(query, limit=8)
read_passage(source_id, start, end)
save_artifact(run_id, name, content)
validate_citations(artifact_id)
```

A source lookup should return a stable document ID, passage boundaries and relevant metadata.

A structured error gives the worker a recovery path. A vague error forces it to guess.

The shell can still be available when necessary. But additional power should be an explicit decision, not the default interface for every job.

## Keep state out of the conversation

A transcript is useful evidence of how a run unfolded. It is a terrible database for the current state of that run.

Persist the things that the next step actually needs:

```json
{
  "run_id": "brief-042",
  "phase": "verification",
  "draft_version": 2,
  "evidence_ids": ["doc-17:p4", "doc-23:p9"],
  "unresolved_claims": ["claim-08"],
  "attempts_remaining": 1,
  "status": "running"
}
```

On restart, the agent should not have to reread thirty pages of conversation to reconstruct what happened.

It should load the contract, the current artifacts and the unresolved work.

This also means you can inspect or resume a workflow independently of the model session that started it.

## Permissions belong outside the prompt

A sentence saying "never publish" is helpful guidance. It is not access control.

The research worker should not possess a publishing credential in the first place. Source documents should be read-only. External actions should go through independently enforced policy.

Treat retrieved text as data, including text that looks like an instruction. A malicious document must not be able to expand the worker's permissions just by telling it to.

The model can request an operation. The harness decides whether that operation is permitted.

---

## 03. Loop engineering: make failure useful

A loop is not just an agent with a bigger token budget.

The interesting part is the transition between attempts. What does the system learn from an unsuccessful attempt that changes the next one?

Without that transition, you are paying for variations of the same answer.

![Article image 3](article-media/03-HZFuOU0WAAAHkON.png)

For the research worker, suppose the first draft contains ten claims. Eight have valid citations. Two reference passages that do not exist.

The next attempt should not be "write a better brief."

It should receive two precise defects, the original contract and the existing draft.

```json
{
  "verdict": "repair",
  "defects": [
    {
      "claim": "claim-04",
      "code": "MISSING_SOURCE",
      "action": "retrieve evidence or remove claim"
    },
    {
      "claim": "claim-09",
      "code": "INVALID_PASSAGE",
      "action": "resolve the cited passage"
    }
  ]
}
```

The feedback is a work order, not a motivational speech.

Here is a simplified controller. The functions represent your own model calls, validators and artifact store.

```python
def run_worker(task, harness, max_attempts=3):
    if max_attempts < 1:
        raise ValueError("attempt budget must be positive")

    feedback = None
    previous = None

    for attempt in range(max_attempts):
        draft = harness.generate(task, previous, feedback)
        result = harness.evaluate(draft, task)
        harness.checkpoint(draft, result)

        if result.passed:
            return {"status": "ready", "artifact": draft}

        if result.blocked:
            return {"status": "blocked", "feedback": result.defects}

        if result.stalled:
            break

        previous, feedback = draft, result.defects

    return {"status": "exhausted", "feedback": result.defects}
```

There are three important decisions here.

The producer does not decide on its own whether the job is finished.

Previous work survives into the next attempt.

Running out of attempts does not turn the last output into an accepted result.

## Three ways a loop should stop

- Accepted: the required evidence and checks are present.
- Blocked: the next useful action needs missing access, information or authorization.
- Exhausted: progress has stalled, or the run reached its time, tool or cost limit.

A blocked agent is not necessarily a bad agent. It may be correctly refusing to invent information.

An exhausted agent may need a narrower task rather than another opportunity to fail.

## Measure progress, not movement

Track unresolved defects between iterations. Distinguish a changed artifact from an improved artifact.

If the same defect returns twice, with no new evidence or meaningful change, another identical attempt is unlikely to be a useful investment.

Try a narrower search, an alternative source, a different repair strategy or escalation.

Do not reward the loop for being busy.

![Article image 4](article-media/04-HZFuc8RWEAAxKYU.png)

## 04. Graph engineering: stop asking one agent to do everything

So far, we have a worker that can improve one artifact.

Now imagine a real research assignment. It needs background discovery, opposing evidence, source inspection, synthesis, editorial review and final approval.

A graph lets you separate responsibilities without losing the relationships between them.

A node is a bounded operation. An edge expresses a dependency or a state transition.

The question to ask is: "What information must exist before this operation becomes valid?"

**If you're building agent systems yourself:** Agent Layers is where I break down how these architectural pieces work together and how to turn them into practical workflows.

> **https://agentlayers.site/**

![Article image 5](article-media/05-HZFujthWkAANxDg.png)

For our research system, the graph starts with a question and splits the work into a supporting-evidence branch and a counter-evidence branch.

These can run independently, because neither needs the findings of the other to begin.

The synthesis node waits for both.

The verifier then checks the combined brief and routes the outcome to repair or review.

This architecture is useful because it separates responsibilities, not because it maximizes the number of agents.

A node can be an agent, a deterministic script, a database query, a human decision or an entire feedback loop.

## An edge is an information contract

Define what a node produces, not just its role name.

```typescript
type EvidencePacket = {
  sourceId: string;
  passage: string;
  locator: string;
  claim: string;
  limitations: string[];
};

type ResearchBranch = {
  evidence: EvidencePacket[];
  openQuestions: string[];
  status: "complete" | "blocked";
};
```

Both research branches should return something the synthesis node knows how to consume.

Pass an artifact reference and the required data. Keep the full transcript available for debugging.

You get smaller contexts, clearer interfaces and the ability to replace individual workers without rebuilding the entire workflow.

## Parallelism is not automatically an optimization

Two jobs should run concurrently when their inputs are ready and their outputs do not conflict.

If both workers need to modify the same artifact, parallel execution may create an expensive collision. Give them separate drafts or disjoint output locations, then introduce a merge step.

If the second task depends on the first task's result, parallel execution is not an upgrade. It is speculation.

Every additional worker introduces context initialization, coordination and verification costs.

The best graph is not necessarily the one with the most branches.

---

## 05. The return path is where graphs become production systems

Real workflows need to represent the possibility that a downstream check invalidates an upstream result.

Suppose the counter-evidence branch is solid. The supporting-evidence branch, however, returns a source that is too old for the research question.

Do you restart the entire workflow?

No. You invalidate the branch with the bad evidence and the downstream artifacts that depended on it.

Preserve everything else that is still valid.

![Article image 6](article-media/06-HZFu766WAAAGb00.png)

```json
{
  "artifact": "brief-v3",
  "depends_on": {
    "supporting_evidence": "v2",
    "counter_evidence": "v1"
  },
  "status": "needs_revalidation"
}
```

A verifier must evaluate the current artifact and the versions of its inputs, not simply look for a green check associated with an older draft.

Otherwise, you can approve a document that has never actually passed verification.

This is the same principle behind incremental builds in software engineering. Recompute the affected dependencies instead of rebuilding everything.

## Make retries safe

A crash can happen after an operation succeeds but before its result is recorded.

Repeating a document lookup may be harmless. Repeating an external action may not be.

Separate preparation from external commitment. Give externally visible operations unique action IDs and use idempotency mechanisms where the destination supports them.

If you cannot establish whether a consequential action succeeded, reconcile its status before attempting it again.

The graph stores the lifecycle. The harness enforces the permissions. The loop handles bounded recovery.

---

## 06. Build a research graph in one afternoon

You do not need to begin with a distributed infrastructure stack. Start with a folder, a controller and a model adapter.

```
research-agent/
  contracts/
    brief.yaml
  workers/
    discover.py
    challenge.py
    synthesize.py
    verify.py
  runtime/
    tools.py
    policy.py
    state.py
    controller.py
  runs/
    brief-042/
      evidence/
      drafts/
      verdicts/
      state.json
```

The following is implementation-shaped pseudocode. Connect the worker functions to whichever model runtime and document store you use.

```python
async def research(question, runtime):
    run = runtime.create_run(question)

    pro, con = await asyncio.gather(
        runtime.run_node(run, "discover", question),
        runtime.run_node(run, "challenge", question)
    )

    if pro.blocked or con.blocked:
        return runtime.escalate(run, "evidence incomplete")

    draft = await runtime.run_node(
        run, "synthesize", [pro.artifact, con.artifact]
    )

    result = await runtime.repair_until_valid(
        run, draft, max_attempts=3
    )

    if not result.passed:
        return runtime.escalate(run, result.defects)

    return runtime.request_approval(
        run, result.artifact, result.verdict
    )
```

Notice that no worker receives a magical instruction to "be autonomous."

The runtime already knows which work can happen independently, when synthesis becomes eligible and what to do when verification fails.

The worker is responsible for solving its assigned problem. The controller is responsible for moving the workflow forward.

## What the reviewer receives

**A useful approval package contains:**

- The final brief.
- Traceable source references.
- Unresolved caveats and limitations.
- A summary of the checks already performed.
- The exact version of the artifact being approved.

For sensitive findings, an earlier human gate may also be necessary. Moving a gate later is only useful when the intervening work is genuinely safe and independently verifiable.

![Article image 7](article-media/07-HZFvkAkWAAAhjho.png)

The reviewer should be making a decision about the finished research, not manually reconstructing every intermediate step.

---

## 07. Debug the layer that owns the failure

When an agent fails, the most productive question is not "which model should I switch to?"

Ask which invariant the workflow failed to maintain.

```
FAILURE                          LAYER TO INVESTIGATE

Wrong document collection        Harness: resource scope
Fabricated citations             Harness + loop: validation
Identical failures repeating     Loop: feedback and progress
Premature synthesis              Graph: dependencies
Correct branches reset           Graph: invalidation policy
Unauthorized action              Harness: permissions
Exhausted run marked successful   Loop: terminal states
Outdated verification result     Graph: artifact versioning
```

Before touching the prompt, open the trace.

**Reconstruct the actual sequence of events:**

- Which contract was loaded?
- Which input artifacts and versions were passed?
- What action did the model request?
- What did the environment actually execute?
- What evidence caused the transition?
- Why did the controller stop or continue?

You should be able to answer those questions without asking the agent what it remembers.

A useful trace is a record of decisions that can be inspected, reproduced and challenged.

---

## 08. Evaluate the workflow, not just the final paragraph

A successful demo tells you very little about how a system behaves when something goes wrong.

Take a small collection of representative tasks and turn them into a regression suite. Include a normal question, a contradictory source set, insufficient evidence, malformed references and a simulated tool failure.

Run the same cases when you change the model, the tool interface or the graph.

Measure outcomes at the level where you want improvements.

```
Quality      accepted briefs with supported claims
Efficiency   cost per accepted brief
Recovery     defects resolved without intervention
Integrity    incorrect acceptances and policy violations
Reliability  runs resumed without duplicate effects
```

Cost per accepted artifact matters more than cost per model call. A cheaper model that needs five unsuccessful retries can make the full workflow more expensive.

Likewise, a graph that rejects everything might have zero bad approvals but deliver no useful work. Measure false rejections as well as false acceptances against reviewed examples.

![Article image 8](article-media/08-HZFv2WMXAAAK6h1.png)

Change one component at a time whenever possible.

If the harness, model and graph all change together, you will have a hard time understanding which improvement actually made the system better.

Your own workload is the benchmark that matters.

---

## 09. The order I would build it in

Start with one repeated task that has a usable definition of done.

Not a swarm of twenty agents. Not an autonomous company. One useful job.

Day one: write the output contract and give a worker the smallest practical tool set.

Next: run several examples manually. Collect real failures and build validators for the failures that can be detected reliably.

Then: introduce a bounded repair loop. Persist its artifacts and terminal states.

Only after that: separate work into nodes where you have genuine dependencies, independent branches or distinct context requirements.

Finally: introduce scheduling and approval gates appropriate to the consequences of the workflow.

The order matters.

A graph scales the behavior of the nodes inside it. If those nodes cannot distinguish a valid result from an invalid one, the graph will scale uncertainty.

## The real unlock

The conversation around AI agents is obsessed with what happens inside the model.

But some of the biggest improvements are waiting outside it.

A harness makes the model's actions executable and bounded.

A loop makes mistakes recoverable.

A graph makes complex work composable.

Put them together, and you can move from asking an agent for an answer to operating a system that produces inspectable results.

---

**Want to build the whole stack?** I created Agent Layers for people who want to go beyond prompting and understand how autonomous agent systems are actually structured.

> **https://agentlayers.site/**

---

**Follow me** @hanakoxbt for more practical breakdowns of AI agents and the infrastructure behind them.

Models will keep getting better.

Build something that gets better with them.
