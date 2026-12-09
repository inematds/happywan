# A Melhor IA de Vídeo — HappyWan

Pesquisa INEMA, 9 de dezembro de 2026. A manchete abre uma pergunta prática. Em dezembro, HappyWan foi o primeiro no painel do Higgsfield. Num ensaio da Renoise, foi o segundo no geral e o primeiro com vídeo de entrada. Seu melhor argumento hoje é a combinação de duração, referências e edição. Nenhuma dessas amostras estabelece um vencedor universal.

## Produto e acesso

| Questão | O que a documentação diz |
| --- | --- |
| Nome e família | HappyWan é a quarta geração da família Wan da Alibaba. “Wan 4” circulou antes do lançamento. O nome comercial é HappyWan. A associação do nome de estreia Black Falcon ao produto não identifica a edição exata avaliada. |
| Standard e Prime | Alibaba lista `happywan` e `happywan-prime`. Prime é a oferta de resposta mais rápida e custa mais nas referências consultadas. Não há evidência aqui para chamar Prime de mais fiel. |
| Geração nova | De 2 a 45 s, 24 fps segundo Model Studio. 480p, 720p e 1080p no Model Studio e Higgsfield. O conjunto de proporções depende da interface e do modo. |
| Áudio | Acompanhe fala, ambiente e música. Áudio pode ser desligado. No Model Studio, mudar essa opção não muda a tarifa do HappyWan. Revise sincronia, pronúncia e ruído antes de usar. |
| Quadros | Foto inicial, final ou ambas. Use para prender posição e enquadramento nas pontas. O caminho entre elas ainda precisa de revisão. |
| Referências | Até 50 imagens, 10 vídeos e 10 áudios. No Higgsfield, os vídeos e áudios de referência têm limites de duração cumulativa publicados. Comece com poucas referências coerentes. |
| Edição | Edit altera um vídeo, mantendo sua duração nos provedores que documentam essa operação. Preserve explicitamente câmera, timing e elementos intocados. |
| Extensão | Extend continua uma gravação. É outra geração com uma junção a conferir. O limite de 45 s se refere à duração configurável de uma geração nesses modos, e não à garantia de um filme acabado. |
| Acesso | Higgsfield tem interface web. A Alibaba Cloud publica regiões e endpoints próprios. A fal tem interface pública e endpoints separados por ação. O aviso de lançamento da fal indicava 720p, enquanto suas páginas atuais de modelo anunciam 1080p. Confira o endpoint específico. |

Fontes: [Alibaba Cloud — HappyWan](https://www.alibabacloud.com/help/en/model-studio/happywan), [referência técnica](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference), [guia de geração e edição Alibaba](https://www.alibabacloud.com/help/en/model-studio/video-generate-edit-model/), [Higgsfield — configurações](https://higgsfield.ai/blog/happy-wan-on-higgsfield), [lançamento fal](https://www.prnewswire.com/news-releases/fal-launches-alibabas-happywan-ai-video-model-302959545.html), [fal — página atual de texto para vídeo](https://fal.ai/models/alibaba/happy-wan/text-to-video).

## Qualidade e velocidade

| Evidência | Resultado | Como ler |
| --- | --- | --- |
| Higgsfield Arena, retrato de 08/12 reproduzido pelo DataCamp | HappyWan 1º, 1.193 pontos e 66,9% de vitórias. Seedance 2.5 1.133, Seedance 2.0 1.029, MAGI-2 1.026, Wan 3.0 952, Kling 4.0 871, MiniMax H3 796. | Votos de painel do próprio provedor, julgando pares sem identificar os modelos aos votantes. A população de pedidos importa. |
| Renoise Arena, retrato de 05/12 divulgado em 08/12 | MAGI-2 1.117, HappyWan 1.108, Seedance 2.5 1.077, Kling 4.0 1.014. HappyWan com vídeo de entrada 75,6%; imagem 62,3%; só texto 46,3%. | Outro provedor, outros pedidos e critérios. Percentuais são recortes de uma arena, não taxas de sucesso do seu projeto. |
| AI/ML API, dois prompts, primeiro resultado por modelo | HappyWan custou US$ 1,00 nos dois, Kling 4.0 US$ 1,57 e Seedance 2.5 US$ 2,09. Seedance teve a menor janela relatada nesses casos. | Seis clipes de 10 s em 720p 16:9. Janela do teste inclui fila. Áudio ativado no HappyWan e Seedance; Kling no ajuste padrão. |
| Artificial Analysis | A checagem de 08/12 pelo DataCamp não encontrou HappyWan na tabela de texto para vídeo. | Ausência naquele recorte não mede qualidade. O placar não é intercambiável com o do Higgsfield. |

Fontes: [DataCamp — leitura e captura da arena](https://www.datacamp.com/blog/happy-wan), [Renoise — benchmark e vídeos](https://renoise.ai/blog/happywan-benchmark), [AI/ML API — protocolo e saídas](https://aimlapi.com/blog/happy-wan-vs-seedance-2-5-vs-kling-4-0).

## Quanto custa

Valores de lista ou ensaio datados. Créditos pertencem à plataforma. Impostos, planos, conversão de moeda, tentativas descartadas e material de entrada podem alterar o total. Nenhuma chamada de geração foi faturada por este projeto.

| Canal | Regra e cenário verificável |
| --- | --- |
| Alibaba Model Studio, Singapura, Standard | US$ 0,05 / 0,10 / 0,20 por segundo a 480p / 720p / 1080p. Entrada de vídeo e saída cobram à tarifa da resolução de saída. 45 s a 720p, só saída, US$ 4,50. 10 s de entrada + 10 s de edição a 1080p, US$ 4,00. |
| Alibaba Model Studio, Tóquio/Frankfurt/Virgínia, Standard | Valores de lista publicados de US$ 0,041256 / 0,082513 / 0,165025 por segundo. Não transferir essa tarifa para uma operação em Singapura. |
| Alibaba Model Studio, Singapura, Prime | US$ 0,14/s a 720p, com cobrança pela entrada de vídeo quando aplicável. |
| fal, Standard | Página de geração lista US$ 0,05 / 0,10 / 0,20 por segundo, por resolução. Edição soma saída, vídeo de origem e vídeos de referência. Oferta inaugural anunciada de 50% em endpoints elegíveis até 14/12 às 00:00 UTC. A comparação usa lista, sem desconto. |
| Higgsfield, Standard | 1,75 / 3,5 / 6,75 créditos por segundo em 480p / 720p / 1080p, base 16:9 com áudio e sem referências. 10 s em 720p = 35 créditos. 45 s em 1080p = 303,75 créditos. |
| Higgsfield, Prime | 10 s em 720p = 47,5 créditos pela taxa publicada de 4,75 por segundo. Em opções diferentes confirme no botão de geração. |
| Renoise, lista própria em 1080p | HappyWan 50 créditos/s de saída, Seedance 2.5 72 e MAGI-2 11. O vídeo de entrada de HappyWan é tarifado à parte nessa plataforma. |
| AI/ML API, teste de 10 s em 720p | US$ 1,00 HappyWan, US$ 1,57 Kling 4.0, US$ 2,09 Seedance 2.5. A diferença vale para aquela plataforma, aqueles prompts e aquela data. |
| Wan 3.0 via AI/ML API | Em um pedido curto de relógio e fogos, a 720p, Wan 3.0 saiu por US$ 0,21 e HappyWan por US$ 0,30 para 3 s. O áudio estava ativado só no Wan 3.0. |
| Veo 3.1 via Runway Dev, com áudio | Lista US$ 0,15/s no Fast e US$ 0,40/s no padrão. 8 s custam US$ 1,20 e US$ 3,20. Comparação de tarifas entre plataformas, não de equivalência de resolução, amplitude de modos ou limite de duração. |

Fontes: [lista Standard da Alibaba](https://www.alibabacloud.com/help/en/model-studio/happywan), [Prime](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/happywan-prime), [tarifa fal T2V](https://fal.ai/models/alibaba/happy-wan/text-to-video), [tarifa fal Edit](https://fal.ai/models/alibaba/happy-wan/edit-video), [guias Higgsfield](https://higgsfield.ai/blog/happy-wan-prompt-guide), [teste AI/ML API](https://aimlapi.com/blog/happy-wan-vs-seedance-2-5-vs-kling-4-0), [Veo no Runway Dev](https://dev.runwayml.com/learn/veo-3-1-api).

## Veja as saídas e saiba o que observar

1. **Troca de produto.** A Renoise publica o vídeo de origem e as versões que trocam um perfume por um copo térmico. Pare no ponto em que a tampa se move. Compare a peça que se desprende, o contato com o dedo e a ação que deveria continuar. [Renoise, primeiro comparativo](https://renoise.ai/blog/happywan-benchmark)
2. **Chuva e impacto de asteroide.** O AI/ML API publica as primeiras saídas com os mesmos pedidos. Na chuva, olhe a ordem das ações. Nos três planos do impacto, procure os cortes perto de 3 e 6 s e veja se a lagoa e a árvore continuam reconhecíveis. O HappyWan cortou por volta de 3,04 e 6,08 s segundo o ensaio. As amostras de comparação estão mudas. [Saídas lado a lado](https://aimlapi.com/blog/happy-wan-vs-seedance-2-5-vs-kling-4-0)
3. **Produto, diálogo, anúncio e vários planos.** O Higgsfield publica exemplos acompanhados dos prompts. No diálogo, escute troca de vozes, sincronia e música não pedida. [Exemplos guiados](https://higgsfield.ai/blog/happy-wan-prompt-guide)
4. **Geração, edição e extensão.** A página do produto reúne uma demonstração para cada modo. Os exemplos da vitrine ajudam a conhecer o mecanismo, mas não informam taxa média de aprovação. [Demonstrações oficiais](https://higgsfield.ai/happy-wan)

5. **Sete tomadas numa geração de 45 s.** A demonstração do Higgsfield usa Prime em 1080p, com quatro referências e custo publicado de 416,25 créditos. A referência prende figurino, mochila, objeto e cenário. Confira se o cenário e o objeto continuam os mesmos na troca de tomadas. [Exemplo de 45 s e prompt na fonte](https://higgsfield.ai/blog/happy-wan-prompt-guide#multi-shot-scene-and-references-mode)
6. **Outra amostra de 45 s e latência observada.** A varg publica uma cena contínua e informa uma medição de 119 s no Prime e 390 s no Standard para uma saída de 10 s a 720p, com espera incluída. É uma observação do lançamento, com fila e plataforma específicas. A interface descrita pela varg não expunha todos os modos da Alibaba. [Casos e medições da varg](https://varg.ai/how-to/skills/happy-wan)

## Quando escolher qual

- **Comece pelo HappyWan** quando precisar de um plano de 15 a 45 s, edição guiada por um vídeo ou continuidade a partir de referências.
- **Compare Seedance 2.5 ou MAGI-2** quando o pedido só tem texto. Teste a ação que não pode falhar e o custo por trecho aprovado.
- **Teste Kling 4.0** quando seu fluxo já usa imagens de referência e você pode comparar geometria e movimento com o mesmo material.
- **Teste Veo 3.1** se a cena curta e o som forem relevantes para seu trabalho. Compare vozes, ruídos e tempo de espera com o mesmo pedido.
- **Reaproveite a imagem inicial aprovada** antes de aumentar resolução ou duração. Para mãos, objetos pequenos e movimento simultâneo, simplifique a ação primeiro.
- **Considere privacidade, autorização de imagem e voz, termos e retenção do provedor** antes de enviar material de terceiros.
