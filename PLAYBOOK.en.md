# HappyWan Playbook

A repeatable process for turning a prompt into a scene, reviewing the clip, and finding out how much the approved footage cost.

```text
Prompt → your own references → short test → review → final clip or revision
                                     ↓         ↑
                               price and evaluation sheet
```

## Start in the project folder

Use Python 3 and a modern browser. The kit and evaluation sheet work locally without an account. Generating a clip requires access to your chosen provider. See [PESQUISA.md](PESQUISA.md) for pricing.

```sh
git clone https://github.com/inematds/happywan.git
cd happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/kit/`. With the default Alibaba Singapore scenario at 720p, the calculator shows US$1.00 per attempt, US$3.00 for three attempts, and US$3.00 per approved scene.

## Four steps

1. **🧠 Choose a use case** from [exemplos/PROMPTS.md](exemplos/PROMPTS.md). Prepare media you have permission to use. Before generating, decide what needs to happen for you to approve the clip.
2. **⚙️ Estimate the cost** using the calculator in `kit/`. To edit 10 seconds of source footage into a 10-second output at 1080p, select Singapore Standard and confirm the price of US$4.00 per attempt. To compare credits, use the scenario for the platform you’re testing.
3. **🧠 Generate a sample** if you have access. Set the format and resolution, then test the part most likely to go wrong. To compare models, run the same prompt on the other model and record the result even if it fails. The provider’s page shows the actual price before you generate.
4. **🧠 Review and save the result.** Copy `exemplos/avaliacao.csv` to your job folder. Check the beginning, the critical moment, and the ending. For dialogue, watch with headphones. Keep the clip, prompt, timing, cost, and approval record in the same folder.

## Project structure and checks

- `guia/` contains the three pages and project images.
- `kit/` contains the interface, pricing table, and local calculation logic.
- `exemplos/` contains six prompts and the CSV evaluation sheet.
- `PESQUISA.md` covers the sources, comparisons, and limits of the evidence.
- Run `node tools/checar.mjs` to verify eight calculation scenarios.

Stop the local server with Ctrl+C. You can rerun the benchmark whenever the provider changes the version, price, or limits. Keep both evaluation sheets and date them.
