# Playbook do HappyWan

Um processo repetível para transformar um pedido em cena, revisar o clipe e saber quanto custou o material aprovado.

```text
Pedido → referências próprias → teste curto → revisão → final ou correção
                                      ↓      ↑
                             preço e ficha de avaliação
```

## Comece na pasta do projeto

Use Python 3 e um navegador moderno. O kit e a ficha rodam localmente sem conta. Gerar um clipe exige acesso ao provedor escolhido, com os custos indicados em [PESQUISA.md](PESQUISA.md).

```sh
git clone https://github.com/inematds/happywan.git
cd happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Abra `http://127.0.0.1:8000/kit/`. A seleção inicial calcula US$ 1,00 por tentativa, US$ 3,00 no total de três tentativas e US$ 3,00 por cena aprovada, no cenário Alibaba Singapura a 720p.

## Quatro passos

1. **🧠 Escolha um caso** em [exemplos/PROMPTS.md](exemplos/PROMPTS.md). Prepare a mídia com autorização. Defina antes de gerar o que precisa acontecer para aprovar.
2. **⚙️ Calcule o orçamento** na pasta `kit/`. Se for editar 10 segundos de fonte em 10 segundos de saída a 1080p, selecione Standard Singapura e confirme US$ 4,00 por tentativa. Para comparar créditos, use o cenário da plataforma correta.
3. **🧠 Gere uma amostra**, se você tiver acesso. Fixe formato e resolução e teste o trecho de maior risco. Para comparar, rode o mesmo pedido no outro modelo e registre o resultado mesmo se der errado. A página do provedor mostra o preço efetivo antes de gerar.
4. **🧠 Revise e guarde o resultado.** Copie `exemplos/avaliacao.csv` para o seu job. Confira começo, momento decisivo e final. Para diálogo, assista com fones. Guarde o arquivo, prompt, tempos, custo e a aprovação na mesma pasta.

## Estrutura e verificações

- `guia/`: as três páginas e as imagens do projeto.
- `kit/`: interface, tabela de preços e cálculo local.
- `exemplos/`: seis prompts e ficha CSV.
- `PESQUISA.md`: fontes, comparações e limites da evidência.
- `tools/checar.mjs`: verifica oito cenários de cálculo com `node tools/checar.mjs`.

O servidor local pode ser encerrado com Ctrl+C. Cada execução do benchmark pode ser refeita quando o provedor mudar a versão, a tarifa ou os limites. Guarde as duas fichas com a data.
