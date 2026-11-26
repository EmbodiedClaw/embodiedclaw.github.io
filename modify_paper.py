import re

with open("src/paper.mdx", "w") as f:
    f.write("""---
title: "EmbodiedClaw: Bridging Agents to Interactive Physical Environments"
authors:
  - name: Anonymous
    institution: Anonymous Institution
conference: ECCV 2026 Submission
links:
  - name: "Paper"
    url: "#"
    icon: ri:file-pdf-2-line
  - name: "Code"
    url: "#"
    icon: ri:github-line
theme: light
favicon: favicon.svg
description: "EmbodiedClaw: An autonomous embodied agent framework featuring privilege-free exploration, communicative interaction, and zero-shot sim-to-real deployment on dual-arm mobile robots."
thumbnail: screenshot-light.png
---

import Video from "./components/Video.astro";
import HighlightedSection from "./components/HighlightedSection.astro";
import SmallCaps from "./components/SmallCaps.astro";
import Figure from "./components/Figure.astro";
import Picture from "./components/Picture.astro";
import TwoColumns from "./components/TwoColumns.astro";
import Wide from "./components/Wide.astro";
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/starwind/tabs";

import logo from "./assets/eclaw-logo.jpg";
import simulatorDemo from "./assets/simulator_demo.mp4";
import realworldDemo from "./assets/realworld_demo.mp4";
import envDesign from "./assets/env_design.jpg";
import suppArch from "./assets/supp_arch.jpg";
import failureSankey from "./assets/failure_analysis_sankey.png";
import demoLayout from "./assets/demo_layout.png";
import trainScene from "./assets/train_scene_1.png";
import testScene from "./assets/test_scene.png";
import caseWalkaround from "./assets/case2_find_from_walkaround.png";
import caseExplore from "./assets/case6_success_explore.png";

<Wide>
  <Picture src={logo} alt="EmbodiedClaw logo" />
</Wide>

<HighlightedSection>

## Abstract

**EmbodiedClaw** is an autonomous embodied agent that shifts from passive instruction following to **active exploration** and **communicative interaction**. Trained via SFT + RL on Qwen3-VL-8B in a privilege-free simulation environment with a simulated user, EmbodiedClaw achieves **56.9% success** on interactive tasks — outperforming zero-shot commercial VLMs — and transfers **zero-shot** to a dual-arm mobile robot via a standardized Model Context Protocol.

</HighlightedSection>

<div class="my-12 px-4 py-12 bg-slate-50 border-y border-slate-100 dark:bg-slate-800/30 dark:border-slate-800 full-bleed">
<div class="mx-auto max-w-[64rem]">

<h2 class="text-center mb-8 mt-0">Demo Videos</h2>

<div class="grid md:grid-cols-2 gap-8 mt-4">
  <Figure>
    <Video slot="figure" src={simulatorDemo} />
    <Fragment slot="caption">**Simulator Demo.** The agent autonomously explores indoor environments without privilege.</Fragment>
  </Figure>
  <Figure>
    <Video slot="figure" src={realworldDemo} />
    <Fragment slot="caption">**Real-World Deployment.** Zero-shot sim-to-real deployment on an Ark LIFT2 dual-arm robot.</Fragment>
  </Figure>
</div>

</div>
</div>

## Motivation

Existing embodied agent environments suffer from two critical limitations:

1. **Oversimplified exploration via oracle APIs.** Many environments equip agents with unrealistic tools that access privileged data — these do not exist in the physical world.
2. **Perfect instructions without dynamic interaction.** Current benchmarks assume open-loop tasks with complete user knowledge. In practice, users often possess incomplete information, requiring active interaction.

**EmbodiedClaw** addresses both with a privilege-free, closed-loop framework enabling direct sim-to-real transfer.

<Wide>
  <div class="py-12 my-12 border-t border-slate-100 dark:border-slate-800">
    <h2 class="text-center mb-10">Environment Design</h2>
    <Figure>
      <Picture slot="figure" src={envDesign} alt="Closed-loop embodied environment design" />
      <Fragment slot="caption">**EmbodiedClaw environment overview.** Left: privilege-free exploration and visual grounding. Right: dynamic intent alignment.</Fragment>
    </Figure>
  </div>
</Wide>

Built on the **GRUtopia** platform with high-fidelity rendering and rigid-body physics:

### 1. Privilege-Free Exploration Toolchain

| Tool | Function | Description |
| :--- | :--- | :--- |
| `nav_to` | Inter-Receptacle Navigation | Move between furniture/receptacle nodes |
| `walk_around` | Intra-Receptacle Scanning | Multi-viewpoint scan using open-vocabulary 2D perception |
| `detect` | Object Detection | Isolate objects of specified categories in ego-centric view |
| `gaze_at` | Target Approach & Alignment | Advance toward target, centering it in field of view |

Detected objects are back-projected from 2D masks into 3D space and highlighted via **Set-of-Mark**, enabling the agent to distinguish identical objects by visual IDs.

### 2. Simulated User for Dynamic Intent Alignment

Powered by Gemini 3-flash, the simulated user provides deliberately ambiguous initial instructions and progressively clarifies objectives based on real-time queries.

<div class="my-12 px-4 py-12 bg-slate-50 dark:bg-slate-800/30 border-y border-slate-100 dark:border-slate-800 full-bleed">
<div class="mx-auto max-w-[50rem]">

<h2 class="text-center mb-8 mt-0">MCP Server Architecture</h2>

<Figure>
  <Picture slot="figure" src={suppArch} alt="MCP Server routing architecture" />
  <Fragment slot="caption">**MCP routing architecture.** Unified tool calls are dispatched to simulation or physical real robot backends.</Fragment>
</Figure>

- **Unified Interface:** Standardized tool calls regardless of deployment.
- **Intelligent Router:** Decouples dialogue requests from physical actions.
- **Seamless Sim-to-Real:** The physical robot plugs in as an alternative backend with zero code change.

</div>
</div>

## Agent Training

The EmbodiedClaw agent (**Qwen3-VL-8B**) is trained in two stages:

<TwoColumns>
  <Fragment slot="left">

  <h3 class="mt-0">Stage 1: SFT</h3>

  Behavior cloning on expert demonstrations aligns the VLM with the tool-calling interface. A **self-summarization** mechanism maintains compressed history $h_t = (\Sigma_t, \\text{task}_t)$, preventing context explosion and temporal hallucinations.

  </Fragment>
  <Fragment slot="right">

  <h3 class="mt-0">Stage 2: RL (GSPO)</h3>

  **Group Sequence Policy Optimization** with environment-grounded rewards:
  - **State-differential rewards** from World Graph changes
  - **Social reward** for resolving ambiguity via `ask`
  - **Timing & error penalties** for efficiency

  </Fragment>
</TwoColumns>

<Wide>
  <div class="py-12 my-12 border-t border-slate-100 dark:border-slate-800">
    <h2 class="text-center mb-8">EmbodiedClaw-Bench</h2>

    <p class="text-center mb-10 max-w-2xl mx-auto">Evaluating active exploration and communicative interaction across <b>241 task instances</b> in four families:</p>

    <div class="grid md:grid-cols-2 gap-8 items-center">
      <div class="overflow-x-auto">

| Task Family | Tasks | Description |
| :--- | :---: | :--- |
| **FDP** | 72 | Furniture disambiguation |
| **FODP**| 56 | Full-category distractors |
| **FDO** | 48 | Articulation manipulation |
| **SUL** | 65 | Instruction ambiguity |

      </div>
      <div class="overflow-x-auto">

| Model | FDP | FODP | FDO | SUL |
| :--- | :---: | :---: | :---: | :---: |
| gemini-3-pro | **81.9** | 39.3 | 50.0 | 53.8 |
| gpt-5 | 68.1 | 30.4 | 47.9 | 52.3 |
| Qwen3-235B | 22.2 | 14.3 | 14.6 | 18.5 |
| **EClaw-8B** | **58.3** | **33.9** | **41.7** | **56.9** |

      </div>
    </div>

    <div class="mt-8 p-6 bg-indigo-50 border border-indigo-100 rounded-xl dark:bg-indigo-900/20 dark:border-indigo-800/40 max-w-4xl mx-auto">
      <ul class="mb-0 mt-0">
        <li><b>Tool alignment is essential:</b> Zero-shot Qwen3 fails completely; SFT brings competitive performance.</li>
        <li><b>Behavior cloning overfits:</b> Extended SFT improves standard tasks but degrades distractor-rich scenarios.</li>
        <li><b>RL restores generalization:</b> GSPO recovers exploration capabilities lost during supervised training.</li>
        <li><b>Social reward drives interaction:</b> 56.9% on SUL — learning <i>when</i> to pause and query the user.</li>
      </ul>
    </div>
  </div>
</Wide>


<div class="my-12 px-4 py-16 bg-slate-50 dark:bg-slate-800/30 border-y border-slate-100 dark:border-slate-800 full-bleed">
<div class="mx-auto max-w-[64rem]">

<h2 class="text-center mb-12 mt-0">High-Fidelity Environments & Results</h2>

<div class="grid lg:grid-cols-2 gap-12">
  <Figure>
    <Tabs slot="figure" defaultValue="train">
      <TabsList>
        <TabsTrigger value="train">Training</TabsTrigger>
        <TabsTrigger value="test">Test</TabsTrigger>
        <TabsTrigger value="demo">Layout</TabsTrigger>
      </TabsList>
      <TabsContent value="train">
        <Picture src={trainScene} alt="Top-down view of a training scene" />
      </TabsContent>
      <TabsContent value="test">
        <Picture src={testScene} alt="Top-down view of the evaluation scene" />
      </TabsContent>
      <TabsContent value="demo">
        <Picture src={demoLayout} alt="Close-up of high-fidelity rendered objects" />
      </TabsContent>
    </Tabs>
    <Fragment slot="caption">GRUtopia environments: **7 training scenes** and a **held-out test scene**.</Fragment>
  </Figure>

  <Figure>
    <Tabs slot="figure" defaultValue="case1">
      <TabsList>
        <TabsTrigger value="case1">Active Exploration</TabsTrigger>
        <TabsTrigger value="case2">Long-Horizon</TabsTrigger>
      </TabsList>
      <TabsContent value="case1">
        <Picture src={caseWalkaround} alt="Agent uses walk_around to discover and pick objects" />
      </TabsContent>
      <TabsContent value="case2">
        <Picture src={caseExplore} alt="12-step long-horizon task across multiple rooms" />
      </TabsContent>
    </Tabs>
    <Fragment slot="caption">**Right:** 12-step task spanning multiple rooms. **Left:** scan and pick.</Fragment>
  </Figure>
</div>

<div class="mt-16 max-w-4xl mx-auto">
  <h3 class="text-center mb-6">Failure Mode Analysis</h3>
  <Figure>
    <Picture slot="figure" src={failureSankey} alt="Sankey diagram of failure modes" />
    <Fragment slot="caption">**Failure taxonomy:** similar furniture confusion (25%), key action missing (17%), lost action memory (9%).</Fragment>
  </Figure>
</div>

</div>
</div>

<div class="full-bleed bg-slate-900 text-slate-300 py-16 px-4 !mt-0 !mb-0">
<div class="mx-auto max-w-[64rem]">

<div class="grid md:grid-cols-2 gap-12 items-center">
<div class="prose-h2:text-slate-100 prose-strong:text-slate-200">
<h2 class="text-white mb-6 border-b border-slate-700 pb-4 mt-0">Real-World System</h2>

Deployed on the **Ark LIFT2** dual-arm mobile manipulator:

- **Hardware:** Omnidirectional chassis, adjustable dual-arm torso, 3× RealSense cameras, LiDAR, onboard RTX 4070 Ti.
- **High-level:** VLM on cloud server outputs JSON tool calls.
- **Low-level:** Fine-tuned VLA ($\\pi_{0.5}$) on onboard GPU translates RGB-D into motor trajectories.
- **MCP dispatch:** Navigation → Odin; manipulation → VLA; communication → speech interface.
</div>
<div>
<h2 class="text-white mb-6 border-b border-slate-700 pb-4 mt-0">BibTeX Citation</h2>

```bibtex
@inproceedings{embodiedclaw2026,
  title={EmbodiedClaw: Bridging Agents to Interactive Physical Environments},
  author={Anonymous},
  booktitle={ECCV},
  year={2026}
}
```
</div>
</div>
</div>
</div>
""")
