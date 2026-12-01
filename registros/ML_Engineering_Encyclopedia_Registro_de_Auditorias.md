# Registro de Auditorias

Índice v0.1 (Rascunho) · 2026-11-06. **Todas as auditorias abaixo são validações internas, executadas pela mesma sessão que construiu o índice. Nenhuma é independente** (12.1, regra A3). Elas podem fundamentar uma promoção a `AU` apenas depois de uma segunda passagem independente; como todos os nós estão `ND` (não há fichas), nenhum nó foi promovido.

O validador (`validate.py`) lê o **Markdown produzido**, e não a fonte de geração, e aplica as regras V1 a V14 do Anexo A.3 mais a detecção de duplicidade. Os números abaixo vêm dele.

---

## AUD-0001 · Completude disciplinar (COMP)

**Objetivo.** Verificar se o índice cobre o universo de conhecimento de ML Engineering sem lacunas relevantes (12.2), em escopo global.

**Método.**
1. Universo de Referência (UR) global com 30 fontes, das quais 10 foram consultadas nesta sessão (chamadas de artigos de conferências, guias de certificação) e 20 citadas de memória e marcadas `[N]` no Registro de Fontes.
2. 182 itens do UR mapeados a nós por rótulo (mapeamento em `Registro_de_Exclusoes_e_UR`). O validador conferiu que todo ID citado existe.
3. Seis cenários-problema de ponta a ponta, rastreados a nós (78 conhecimentos citados).
4. Cobertura por perfil de referência (9 perfis do prompt, mais áreas transversais).
5. Presença de tecnologias, fronteira e aplicações por área.

**Resultados medidos.**

| Medida | Valor |
|---|---|
| Itens do UR | 182 |
| Mapeados a nós | 181 (99,5%) |
| Excluídos com justificativa (EXC) | 1 |
| Sem nó | 0 |
| Cenários ponta a ponta com conhecimento ausente | 0 de 6 |
| Áreas não citadas por nenhum perfil | 0 |
| Áreas sem nenhuma tecnologia (`TCN`) | 4 (30.0, 31.0, 32.0, 33.0): esperado para áreas de aplicação, negócios, competências e interdisciplinaridade |
| Áreas com ao menos um nó de fronteira (`dom=FRO`) | 8 de 34 |

**Problemas identificados (e corrigidos nesta versão).**
- Primeira passagem do mapeamento: **3 itens sem nó** (computação gráfica em CS2023 e em Szeliski; interação humano-computador em CS2023). Corrigido com a criação de 14.x (computação gráfica e renderização) e 31.x (IHC). A mesma passagem motivou a área 34.0 (IA simbólica, busca e planejamento) e ajustes menores (frameworks de API, planilhas, simulação baseada em agentes).
- Primeira geração do índice: vários erros de rótulo entre as fontes e os dados auxiliares, todos corrigidos antes desta versão.

**Problemas não resolvidos.** 7 lacunas `Maior` e 11 `Menor` abertas (ver `Registro_de_Lacunas_Adiados_XR`), em especial: (a) o UR **por área** não atinge cinco fontes independentes verificadas; (b) classificações herdadas por grupo; (c) profundidade e granularidade (ver AUD-0003).

**Ressalvas de método.** O mapeamento do UR foi feito pelo mesmo autor que construiu o índice e em granularidade de categoria (nós de nível 2 e 3), então ele tende a confirmar a cobertura. Itens de livros e currículos foram citados de memória.

**Resultado: APROVADA COM RESSALVAS (interna).** Atendidos: cobertura do UR ≥ 95% (itens mapeados ou excluídos: 100%) e rastreabilidade dos seis cenários. **Não atendido**: o critério (d) de 12.2 (zero lacunas `Maior` sem `ADI` ou `DEC`), e o UR por área. Esta auditoria **não habilita** `AU` para nenhuma área.

---

## AUD-0002 · Duplicidade (DUP)

**Objetivo.** Garantir um único lar canônico por conhecimento e sobreposições registradas (12.3).

**Método.** (1) Nomes normalizados (sem acento, sem parênteses) comparados entre todos os 3122 nós; (2) siglas e termos entre parênteses (apenas siglas e nomes próprios, para reduzir ruído) comparados; (3) similaridade de tokens (Jaccard ≥ 0,75) entre nós que não são organizadores; (4) tecnologias duplicadas; (5) pares suspeitos cobertos por `SOB`, por uma relação registrada ou por glossário de homônimos.

**Problemas identificados na primeira execução.** 1 defeito `Crítico` (tecnologia duplicada: HELM de avaliação e Helm do Kubernetes, mesmo nome normalizado), 39 `Maior` e 119 `Menor` no total do validador. Das duplicidades reais, havia nomes idênticos entre áreas (*redução de variância*, em três nós; *estratégias de implantação*; *sistemas de arquivos paralelos*; *codecs neurais de áudio*; *gerenciamento de memória*; grupos genéricos de nome *Ferramentas*) e repetições de formatos de baixa precisão e de t-SNE entre áreas.

**Correções realizadas.** Nomes com qualificador (N9) nos homônimos; remoção do nó duplicado e substituição por linha de referência `↪` para o lar (5 casos); registro de homônimos no glossário (MPC, SAM, Helm/HELM, entre outros); 37 sobreposições legítimas registradas, por critério: S1=16, S2=16, S3=2, S4=3.

**Execução final.** Nomes idênticos não justificados: 0; pares muito semelhantes sem justificativa: 0; tecnologias duplicadas: 0.

**Problemas não resolvidos / limites.** O método é lexical. Ele **não detecta** duplicidade semântica com nomes diferentes. Há conceitos que aparecem como parte de listas em nomes compostos (ver AUD-0003, folhas-família); a duplicidade nesses casos só se evidencia quando as folhas forem subdivididas.

**Resultado: APROVADA (interna) para duplicidade lexical e de tecnologias; semântica não verificada.**

---

## AUD-0003 · Consistência hierárquica (HIE)

**Objetivo.** Garantir integridade formal de IDs, hierarquia, classificações, relações e contadores (12.3).

**Método.** Validador sobre o Markdown, 100% dos nós: V1 a V14 (IDs, unicidade, pai, retirados, contadores, tipos, campos, lar, relações, ciclos, tecnologias, nomes, status), mais largura dos nós e relações entre ancestral e descendente.

**Resultados medidos (execução final).**

| Medida | Valor |
|---|---|
| Nós (IDs) | 3122 |
| Nós por nível | N1=34, N2=209, N3=858, N4=1970, N5=51 |
| Achados do validador (todas as severidades) | 0 |
| Ciclos em `PRE` | 0 |
| Relações registradas | 210 (referências `↪`: 56) |
| Nós com mais de 20 filhos | 0 |
| Profundidade máxima | nível 5 (nós de nível 5: 51) |
| Tamanho das áreas (nós) | mínimo 32, mediana 81, máximo 311 |
| Descrições de escopo | nível 1: 34/34; nível 2: 142/142; nível 3 (ORG): 0/68 |

**Problemas identificados e corrigidos.**
- Execução inicial do validador: 1 `Crítico`, 39 `Maior` e 119 `Menor`. Entre os `Menor`, 71 nós organizadores com **filho único** (violação da heurística de largura de 3.3): 73 nós foram fundidos ao filho (a fusão em cascata gerou novos casos; lista em registro de construção). 38 relações entre ancestral e descendente foram removidas por redundância.
- Classificação: a primeira estatística mostrou **zero nós `FRO`**, **zero nós `MTD`**, folhas de aplicação e de competência tipadas como conceito, e `FUN` em cerca de metade dos nós. Corrigidos: tópicos de fronteira reclassificados (35 nós `FRO`), tipos de método atribuídos (457 `MTD`, 47 `CSU`, 36 `CMT`) e `FUN` calibrado por regra (722 nós rebaixados; hoje 705 de 2878, 24,5%).

**Problemas não resolvidos.**
1. **Profundidade e granularidade.** Só 51 nós (1,6%) estão no nível 5 e nenhum além disso. A profundidade máxima por área vai do nível 3 ao nível 5. Das 2452 folhas, 122 têm lista explícita entre parênteses e 1201 têm vírgula ou conjunção no nome; muitas são candidatas a subdivisão até o tópico atômico (3.3). Isto contraria o pedido de decomposição desigual por complexidade: **o índice ainda não reflete a profundidade natural de cada área.**
2. **Assimetria de tamanho.** Áreas maiores: 1.0 (311); 2.0 (224); 9.0 (210). Menores: 28.0 (36); 31.0 (33); 15.0 (32). Parte da diferença é natural, mas ela não foi justificada área por área.
3. Descrições ausentes nos nós organizadores de nível 3 e em quase todas as folhas.
4. A classificação (`dom`, `imp`, `nat`) é herdada por grupo, com revisão apenas por amostragem.

**Resultado: APROVADA (interna) quanto à integridade formal (zero violações V1 a V14); REPROVADA nos critérios de qualidade de granularidade e profundidade** (registrado como `LAC` `Maior`). O documento serve de base à revisão, não de índice final.

---

## AUD-0004 · Tecnologias (TEC)

**Objetivo.** Avaliar representação, classificação e organização das tecnologias, e a vigência das informações (12.4).

**Método.** Validador conferiu o Registro de Tecnologias contra os nós `TCN`; classes (`classe_tec`), maturidade e volatilidade foram atribuídas por grupo; verificação em fonte feita para uma amostra mínima.

**Resultados medidos.**

| Medida | Valor |
|---|---|
| Nós `TCN` | 524 (16,8% do índice) |
| Maturidade | CON=406, EME=106, EXP=1, LEG=11 |
| Volatilidade | ALT=151, BAI=59, MED=314 |
| Classes tecnológicas usadas | 18 de 18 |
| Com data de verificação (`ver` com data) | 2 |
| Sem verificação (`ver=NV`) | 522 (99,6%) |
| Tecnologias `ALT` e `MED` sem verificação | 463 de 465 |
| Tecnologias duplicadas | 0 |

**Problemas identificados.** Duplicação de nós de tecnologia entre áreas (pandas, NumPy, Matplotlib, Polars, DuckDB, Snowflake, Kubeflow Pipelines, Ray Serve, entre outras): removidas, restando um lar por tecnologia. Nós de família (vários produtos num só nome) existem em categorias de baixa relevância decisória.

**Problemas não resolvidos.** **99,6% das tecnologias não foram verificadas em fonte.** A maturidade e a volatilidade são julgamentos por grupo. Há dúvidas registradas: TensorFlow (Consolidada ou Legada), renomeações de serviços de nuvem relatadas por fonte secundária, estado do exame de certificação AWS, e o estado regulatório citado (marcados `[N]`).

**Resultado: REPROVADA nos critérios de 12.4 para promoção a `AU`** (critério (a): 100% das tecnologias `ALT` e `MED` dentro da janela de validade; critério (c): zero campos `NV`). Isto é coerente com o estado `ND` dos nós. Aprovada apenas quanto à **organização** (um lar por tecnologia, classes válidas, V12 sem violações). A verificação deve ocorrer no desenvolvimento de cada ficha (6.5).

---

## AUD-0005 · Global (GLB)

**Objetivo.** Verificar a coerência do conjunto e a aderência à especificação (12.5).

**Método.** Reexecução das quatro auditorias; verificação de lacunas entre áreas; consulta aos 12 princípios; **leitura a frio**: o validador reconstrói a estrutura apenas do Markdown publicado.

**Resultados.** Quatro auditorias anteriores: AUD-0001 com ressalvas, AUD-0002 aprovada (lexical), AUD-0003 aprovada na forma e reprovada na granularidade, AUD-0004 reprovada para `AU`. Inconsistências de classificação do mesmo conceito entre áreas: nenhuma detectada, pois os nomes idênticos foram eliminados (mas conceitos com nomes distintos não foram comparados). Relações entre áreas: 113 das 210 relações ligam áreas diferentes. Aderência aos princípios: 1 e 2 apenas em parte (ver AUD-0003, item 1); 3 a 12 sem desvio identificado.

**Teste de continuidade a frio: NÃO EXECUTADO em sessão independente.** O que foi feito é mais fraco: um programa separado, sem acesso à fonte de geração, leu os arquivos Markdown e reproduziu a estrutura, os contadores e as relações sem erro.

**Resultado: NÃO APROVADA como auditoria global formal.** Pendentes: auditoria independente e teste de continuidade a frio.
