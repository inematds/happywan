# HappyWan — vídeo com IA gastando pouco

[![HappyWan — vídeo com IA gastando pouco](guia/assets/banner.jpg)](https://inematds.github.io/happywan/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**Você quer fazer vídeo com IA sem pagar por tentativas que vão para o lixo.** Este kit gratuito traz quatro coisas:

- **os clipes**: vídeos do HappyWan publicados com o pedido, e o que olhar em cada um;
- **seis pedidos prontos**: objeto, produto, troca de fundo, continuação e diálogo, cada um com o que conferir para aprovar;
- **a calculadora**: quanto custa cada tentativa e a cena que você aproveita;
- **a ficha de avaliação**: uma planilha para anotar notas, custo e o que foi aprovado.

O kit não gera vídeo nem pede chave. A geração acontece no site que você escolher, com os créditos de lá. O HappyWan é o gerador e editor de vídeo da Alibaba (quarta geração da família Wan): faz de 2 a 45 segundos numa geração, com som.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/happywan/guia/**

- [Guia](https://inematds.github.io/happywan/guia/) e [calculadora](https://inematds.github.io/happywan/kit/)
- [Pesquisa com fontes e preços](PESQUISA.md)
- [Playbook](PLAYBOOK.md), [seis prompts](exemplos/PROMPTS.md) e [ficha de avaliação](exemplos/avaliacao.csv)

## Trilha

1. Veja as amostras com texto, imagem e vídeo de entrada.
2. Escolha um dos seis prompts e defina o que precisa ficar certo.
3. Estime a primeira rodada, incluindo referências de vídeo quando cobradas.
4. Compare as primeiras saídas sob as mesmas condições e calcule o custo por cena útil.

## Quanto custa

O guia e o kit são grátis. Quem cobra é o site que você escolher para gerar o vídeo, e cada tentativa conta, até a que não serve. Em 09/12/2026, a lista da Alibaba (Singapura, Standard) era US$ 0,10 por segundo em 720p. Confira o preço no site oficial.

- **🧠 IA:** Opcional: o Claude Code ou o Codex lê o kit e ajuda a adaptar os pedidos. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** A calculadora traz cinco cenários de referência e roda no navegador. Ela e a ficha de avaliação não pedem conta nem chave e não gastam IA.
- **🔌 Serviço externo:** O kit não chama nenhuma API. O site gerador cobra pela geração: a tabela do kit usa dólares para Alibaba e fal, e créditos para Higgsfield.

## O que vem no kit

Este kit serve para você planejar vídeos com o HappyWan, estimar o gasto antes de gerar e saber quanto custou cada cena que aproveitou. Para isso, você recebe:

**As peças principais**

- **[Calculadora de custo por cena](kit/index.html)**: calcula o custo por cena pelas durações que você digita; na Alibaba e na fal, soma os segundos de entrada aos gerados.
- **[Tabela de preços da calculadora](kit/precos.mjs)**: guarda cinco cenários de referência, por segundo e resolução; os dois do Higgsfield só valem sem vídeo de entrada.
- **[Seis pedidos prontos](exemplos/PROMPTS.md)**: traz textos para copiar: objeto, produto, plano longo, troca de fundo, continuação e diálogo, com o que conferir.
- **[Ficha de avaliação](exemplos/avaliacao.csv)**: abre como planilha em branco, com colunas para notas de 0 a 2, custo, espera e aprovação de cada tentativa.

**O que vem junto**

- **[Roteiro de comparação](exemplos/PROMPTS.md)**: explica em cinco passos como testar o mesmo pedido em modelos diferentes e comparar o custo do que passou.
- **[Pesquisa com fontes e preços](PESQUISA.md)**: reúne recursos, placares, preços e dicas de quando escolher cada modelo, com os links das fontes.
- **[Clipes para assistir](PESQUISA.md)**: aponta vídeos já publicados em outros sites e diz o que observar neles, como cortes, objetos e vozes.
- **[Playbook em três idiomas](PLAYBOOK.md)**: ensina a abrir o kit no computador, com Python 3, e a ir do pedido à cena revisada em quatro passos.
- **[Teste das contas](tools/checar.mjs)**: confere oito casos de cálculo da calculadora e avisa se algum falhar; precisa do Node, que roda o teste.

## Instalação técnica

```sh
git clone https://github.com/inematds/happywan.git
cd happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Abra `http://127.0.0.1:8000/kit/`. Para verificar os oito cenários de orçamento, rode `node tools/checar.mjs`.

## O processo, do início ao fim

1. 🧠 **Você** escolhe uma receita em `exemplos/PROMPTS.md`.
2. ⚙️ **A calculadora** em `/kit/` estima o custo da resolução, da duração e das tentativas.
3. 🧠 **Você** gera um teste curto no provedor, se desejar, e compara as saídas com as referências públicas.
4. 🧠 **Você** anota os resultados em `exemplos/avaliacao.csv` e revisa a continuidade antes da montagem final.

O kit não gera vídeo nem exige uma chave. Os clipes apontam para demonstrações e testes publicados pelos respectivos provedores.

## Self-learning

Teste a ação difícil antes de aumentar o tempo do clipe.

## Lessons

Compare custo por cena aprovada e registre a fonte, o modo e a data do preço.
