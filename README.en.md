# HappyWan — AI video on a budget

[![HappyWan — AI video on a budget](guia/assets/banner-en.jpg)](https://inematds.github.io/happywan/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**You want to make AI video without paying for attempts that end up in the trash.** This free kit brings four things:

- **the clips**: published HappyWan videos with their prompts, and what to look for in each one;
- **six ready-made prompts**: object, product, background swap, continuation and dialogue, each with what to check before approving;
- **the calculator**: how much each attempt costs, and the scene you actually keep;
- **the review sheet**: a spreadsheet to record scores, cost and what was approved.

The kit does not generate video and needs no key. Generation happens on the site you choose, with that site's credits. HappyWan is Alibaba's video generator and editor (fourth generation of the Wan family): it makes 2 to 45 seconds in one generation, with sound.

## 📖 User guide

Full guide (landing + step by step): **https://inematds.github.io/happywan/guia/en/**

- [Guide](https://inematds.github.io/happywan/guia/en/) and [calculator in Portuguese](https://inematds.github.io/happywan/kit/)
- [Research with sources and pricing](PESQUISA.md)
- [Playbook](PLAYBOOK.en.md), [six prompts](exemplos/PROMPTS.md), and [evaluation sheet](exemplos/avaliacao.csv)

## Learning path

1. Watch the samples made with text, image, and video inputs.
2. Choose one of the six prompts and decide what must come out right.
3. Estimate the cost of the first round, including video references when the provider charges for them.
4. Compare the first outputs under the same conditions and calculate the cost per usable scene.

## How much it costs

The guide and the kit are free. The site you choose to generate your video is what charges you, and every attempt counts, even one you can't use. On Dec 9, 2026, Alibaba's list price (Singapore, Standard) was $0.10 per second at 720p. Check the price on the official site.

- **🧠 AI:** Optional: Claude Code or Codex reads the kit and helps you adapt the prompts. This uses your plan's limit.
- **⚙️ Software, no AI:** The calculator includes five reference scenarios and runs in your browser. It and the scorecard need no account or access key and use no AI.
- **🔌 External service:** The kit doesn't call any API. The generation site charges for generation: the kit's table uses dollars for Alibaba and fal, and credits for Higgsfield.

## What’s in the kit

This kit helps you plan videos with HappyWan, estimate what you'll spend before you generate, and find out what each scene you kept cost. Here’s what you get:

**The main pieces**

- **[Cost-per-scene calculator](kit/index.html)**: works out the cost per scene from the durations you enter; for Alibaba and fal, it adds the seconds of input video you enter to the seconds of generated video.
- **[Calculator price table](kit/precos.mjs)**: holds five reference scenarios, by second and resolution; the two Higgsfield ones only apply without input video.
- **[Six ready-to-copy prompts (in Portuguese)](exemplos/PROMPTS.md)**: gives you text to copy for objects, products, long takes, background swaps, scene extensions, and dialogue, with what to check.
- **[Scorecard](exemplos/avaliacao.csv)**: opens as a blank spreadsheet, with columns for scores from 0 to 2, cost, wait time, and approval for each attempt.

**What else is included**

- **[Comparison guide (in Portuguese)](exemplos/PROMPTS.md)**: explains in five steps how to test the same prompt on different models and compare the cost of the clips you keep.
- **[Research with sources and prices (in Portuguese)](PESQUISA.md)**: brings together features, leaderboards, prices, and tips on when to choose each model, with links to the sources.
- **[Clips to watch (in Portuguese)](PESQUISA.md)**: points you to videos already published on other sites and tells you what to look for in them, such as cuts, objects, and voices.
- **[Playbook in three languages](PLAYBOOK.en.md)**: shows you how to open the kit on your computer, with Python 3, and go from prompt to reviewed scene in four steps.
- **[Math test](tools/checar.mjs)**: checks eight calculation cases from the calculator and warns you if any of them fail; it requires Node, which runs the test.

## Technical setup

```sh
git clone https://github.com/inematds/happywan.git
cd happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/kit/`. To check the eight budgeting scenarios, run `node tools/checar.mjs`.

## The process from start to finish

1. 🧠 **You** choose a recipe from `exemplos/PROMPTS.md`.
2. ⚙️ **The calculator** at `/kit/` estimates the cost based on resolution, duration, and number of attempts.
3. 🧠 **You** can generate a short test clip with the provider and compare the outputs with the public references.
4. 🧠 **You** record the results in `exemplos/avaliacao.csv` and check continuity before the final edit.

The kit runs without an API key. You generate video through the provider. The clip links take you to demos and tests published by the respective providers.

## Self-learning

Test the difficult action before making the clip longer.

## Lessons

Compare the cost per approved scene and record the source, mode, and date of the price.
