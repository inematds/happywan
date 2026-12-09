from pathlib import Path
import json
from html import escape

root = Path(__file__).resolve().parents[1]
base_url = "https://inematds.github.io/happywan/guia/"
repo = "https://github.com/inematds/happywan"
links = ["https://renoise.ai/blog/happywan-benchmark", "https://aimlapi.com/blog/happy-wan-vs-seedance-2-5-vs-kling-4-0",
         "https://higgsfield.ai/blog/happy-wan-prompt-guide", "https://higgsfield.ai/happy-wan"]
sample = "https://cdn.prod.website-files.com/65b8f36fa600366bc7cf9a67/6b170b26c6188232e476bbc3_happy-wan-dinosaurs-silent.mp4"
style = """
:root{color-scheme:dark;--bg:#0c0c10;--card:#181822;--text:#f8f7fa;--mut:#c9c7d0;--line:#3b3948;--fill:#facc15;--accent:#facc15;--sky:#7dd3fc;--pro:#cbd5e1}
body.light{color-scheme:light;--bg:#fffaf2;--card:#fff;--text:#222021;--mut:#544e4c;--line:#ded6c9;--accent:#854d0e;--sky:#075985;--pro:#92400e}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:1.04rem/1.6 Inter,system-ui,sans-serif}h1,h2,h3{font-family:Sora,system-ui,sans-serif;line-height:1.12;letter-spacing:-.035em;margin:0}p{color:var(--mut);max-width:78ch}a{color:var(--accent);text-underline-offset:4px}button{font:inherit;cursor:pointer}img{display:block;width:100%;height:auto;border-radius:13px}header{border-bottom:1px solid var(--line)}.wrap{width:min(1130px,92vw);margin:auto}nav{display:flex;flex-wrap:wrap;gap:.8rem;align-items:center;font-size:.9rem;min-height:60px}nav a{text-decoration:none}nav .brand{font-weight:790;color:var(--sky)}nav .pro{color:var(--pro)}nav .languages{margin-left:auto;display:flex;gap:5px}nav .languages a{padding:0 .35em}nav [aria-current]{border:1px solid var(--line);border-radius:4px}#theme{background:var(--card);border:1px solid var(--line);border-radius:4px;color:var(--text);min-width:32px}button:focus-visible,a:focus-visible{outline:2px solid var(--sky);outline-offset:4px}
.hero{padding:44px 0 38px;display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(20px,4vw,50px);align-items:center}.hero h1{font-size:clamp(2.45rem,6vw,4.7rem);max-width:14ch}.eyebrow{color:var(--accent);font-weight:800;font-size:.88rem;letter-spacing:.10em}.scope{font-size:.93rem}.actions{display:flex;gap:12px;flex-wrap:wrap;align-items:center}.button{display:inline-flex;align-items:center;min-height:44px;background:var(--fill);border:0;color:#171302;font-weight:800;text-decoration:none;padding:.55em .8em;border-radius:8px}
section{padding:36px 0;border-top:1px solid var(--line)}h2{font-size:clamp(1.65rem,4vw,2.5rem)}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:16px 0}.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:17px}.card h3{font-size:1.15rem}
video{display:block;background:var(--bg);border-radius:10px;width:100%;aspect-ratio:16/9}figure{margin:20px 0 0;max-width:760px}.row{margin-bottom:13px;display:grid;grid-template-columns:minmax(105px,30%) 1fr 60px;align-items:center;gap:10px}.meter{height:16px;border-radius:5px;background:var(--line);overflow:hidden}.meter b{display:block;width:var(--w);height:100%;background:var(--fill)}figcaption{margin-top:10px;font-size:.92rem;color:var(--mut)}
blockquote{border-left:4px solid var(--fill);margin:14px 0;padding:16px;background:var(--card);max-width:76ch}footer{border-top:1px solid var(--line);padding:26px 0 42px}.grade{margin-top:24px}.links{display:flex;flex-wrap:wrap;gap:.85rem}.status{margin-left:8px;font-size:.9rem}
@media(max-width:720px){.hero{grid-template-columns:1fr;padding:26px 0 30px}.grid{grid-template-columns:1fr}.jump{display:none}nav .languages{margin-left:0}section{padding:28px 0}}
"""
script = """
const theme=document.querySelector('#theme');
const setTheme=on=>{document.body.classList.toggle('light',on);theme.setAttribute('aria-pressed',String(on));};
try{setTheme(localStorage.getItem('happywan-tema')==='light')}catch{}
theme.addEventListener('click',()=>{const on=!document.body.classList.contains('light');setTheme(on);try{localStorage.setItem('happywan-tema',on?'light':'dark')}catch{}});
document.querySelector('#copy').addEventListener('click',async()=>{const text=document.querySelector('blockquote');const status=document.querySelector('#status');try{await navigator.clipboard.writeText(text.textContent);status.textContent=status.dataset.ok}catch{const range=document.createRange();range.selectNodeContents(text);window.getSelection().removeAllRanges();window.getSelection().addRange(range);status.textContent=status.dataset.error}});
"""

for lang in ("pt", "en", "es"):
    directory = root/"guia"
    data_file = directory/f"{lang}.json"
    if not data_file.exists():
        continue
    data = json.loads(data_file.read_text())
    label = {key:escape(value) for key,value in data.items() if isinstance(value,str)}
    current = directory if lang=="pt" else directory/lang
    current.mkdir(exist_ok=True)
    parents = "" if lang=="pt" else "../"
    assets = parents+"assets/"
    cost = parents+"../kit/"
    suffix = "" if lang=="pt" else f"-{lang}"
    playbook = "PLAYBOOK.md" if lang=="pt" else f"PLAYBOOK.{lang}.md"
    current_url = base_url if lang=="pt" else base_url+lang+"/"
    languages = "".join(f'<a href="{parents or "./"}{"" if l=="pt" else l+"/"}" hreflang="{l}"'+(' aria-current="page"' if l==lang else "")+f'>{l.upper()}</a>' for l in ("pt","en","es"))
    comparisons = "".join(f'<div class="row"><span>{escape(name)}</span><span class="meter" aria-hidden="true"><b style="--w:{float(width)}%"></b></span><strong>{escape(amount)}</strong></div>' for name,amount,width in data["bars"])
    demos = "".join(f'<article class="card"><h3>{escape(title)}</h3><p>{escape(desc)}</p><a href="{url}">{label["watch"]}</a></article>' for (title,desc),url in zip(data["demos"],links,strict=True))
    steps = "".join(f'<article class="card"><h3>{escape(title)}</h3><p>{escape(desc)}</p></article>' for title,desc in data["steps"])
    current.joinpath("index.html").write_text(f"""<!doctype html>
<html lang="{lang if lang!="pt" else "pt-BR"}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{label["title"]} · INEMA.CLUB</title><meta name="description" content="{label["deck"]}">
<meta property="og:image" content="{base_url}assets/banner{suffix}.jpg">
<link rel="canonical" href="{current_url}"><link rel="alternate" hreflang="pt-BR" href="{base_url}"><link rel="alternate" hreflang="en" href="{base_url}en/"><link rel="alternate" hreflang="es" href="{base_url}es/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Sora:wght@700;800&display=swap" rel="stylesheet"><style>{style}</style></head><body>
<header><nav class="wrap"><a href="#top">HappyWan</a><a href="https://inema.club" class="brand">INEMA.CLUB</a><a href="https://inema.pro" class="pro">PRO</a><a class="jump" href="#demos">{label["demo"]}</a><a class="jump" href="#custos">{label["cta"]}</a><div class="languages">{languages}</div><button id="theme" aria-label="{label["theme"]}" aria-pressed="false">◐</button><a href="{repo}">GitHub</a></nav></header>
<main class="wrap" id="top">
<div class="hero"><div><p class="eyebrow">{label["eyebrow"]}</p><h1>{label["title"]}</h1><p>{label["deck"]}</p><p class="scope">{label["scope"]}</p><div class="actions"><a class="button" href="#demos">{label["demo"]}</a><a href="{cost}">{label["cta"]}</a></div></div><img src="{assets}banner{suffix}.jpg" alt="{label["art"]}" width="1400" height="788"></div>
<section id="resumo"><h2>{label["about"]}</h2><p>{label["summary"]}</p><a href="{repo}/blob/main/PESQUISA.md">{label["read"]}</a><img class="grade" src="{assets}banner-grade{suffix}.jpg" alt="{label["grade_art"]}" width="1400" height="490" loading="lazy"></section>
<section id="teste"><h2>{label["bench"]}</h2><figure>{comparisons}<figcaption>{label["bench_note"]} <a href="{links[0]}">{label["source"]}</a></figcaption></figure></section>
<section id="custos"><h2>{label["price"]}</h2><p>{label["price2"]}</p><p>{label["price3"]}</p><div class="actions"><a class="button" href="{cost}">{label["cta"]}</a><a href="{links[1]}">{label["cost_source"]}</a></div></section>
<section id="demos"><h2>{label["demos_title"]}</h2><figure>
<video controls playsinline preload="none" aria-label="HappyWan · AI/ML API"><source src="{sample}" type="video/mp4"></video>
<figcaption>HappyWan · 720p · 10 s · AI/ML API. {label["sample_note"]} <a href="{links[1]}">{label["sample_links"]}</a></figcaption></figure>
<div class="grid">{demos}</div></section>
<section id="comecar"><h2>{label["start"]}</h2><p>{label["free_note"]}</p><div class="grid">{steps}</div><blockquote>{label["prompt"]}</blockquote><button class="button" id="copy">{label["copy"]}</button><span class="status" id="status" role="status" data-ok="{label["copied"]}" data-error="{label["manual_copy"]}"></span></section>
</main><footer><div class="wrap links"><a href="https://inema.club">INEMA.CLUB</a><a href="{repo}">GitHub</a><a href="{repo}/blob/main/{playbook}">{label["playbook"]}</a><a href="{repo}/blob/main/exemplos/PROMPTS.md">{label["prompts"]}</a></div></footer><script>{script}</script></body></html>
""")
