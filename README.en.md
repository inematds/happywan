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
