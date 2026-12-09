# The Best AI for Video - HappyWan

[![The Best AI for Video - HappyWan](guia/assets/banner-en.jpg)](https://inematds.github.io/happywan/guia/en/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## What it is

A free kit for trying HappyWan, Alibaba’s video generator and editor. Watch published comparison clips with their prompts and learn how to review the AI’s output. Use the calculator to find out how much you spend per usable scene.

- [Guide](https://inematds.github.io/happywan/guia/en/) and [calculator in Portuguese](https://inematds.github.io/happywan/kit/)
- [Research with sources and pricing](PESQUISA.md)
- [Playbook](PLAYBOOK.en.md), [six prompts](exemplos/PROMPTS.md), and [evaluation sheet](exemplos/avaliacao.csv)

## Learning path

1. Watch the samples made with text, image, and video inputs.
2. Choose one of the six prompts and decide what must come out right.
3. Estimate the cost of the first round, including video references when the provider charges for them.
4. Compare the first outputs under the same conditions and calculate the cost per usable scene.

## Local setup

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
