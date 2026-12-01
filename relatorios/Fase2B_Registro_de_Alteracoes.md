# Fase 2B — Registro de Alterações (Índice Mestre v0.2 → v0.3 candidata)

Execução de 2026-11-09. Base: `Indice_Mestre_v0.2.md` (SHA-256 54f902462a1d4950…). Resultado: `Indice_Mestre_v0.3.md` (SHA-256 d2358895b8ce367d…). Os originais v0.1 e v0.2 não foram modificados. A v0.3 é **candidata, não aprovada, numeração não congelada**.

## 1. Resumo numérico

| Categoria | Quantidade |
|---|---|
| Nós renomeados | 11 |
| Nós com tipo alterado | 5 |
| Nós ORG com descrição de escopo acrescentada | 9 |
| Linhas ↪ removidas (redundantes: ancestral-descendente) | 2 |
| Linhas ↪ reapontadas (alvo e motivo) | 1 |
| Linhas ↪ movidas de dono | 1 |
| Linhas ↪ novas | 1 |
| Códigos APL substituídos por VER | 3 |
| Linhas ↪ ao início | 56 |
| Linhas ↪ ao final | 55 |
| Relações removidas (duplicidade) | 2 |
| Relações re-ancoradas (1 linha → 2 linhas TCN) | 1 |
| Relações APLICA-SE-EM acrescentadas a CSU | 25 |
| Relações ao início | 210 |
| Relações ao final | 234 |
| Nós criados / removidos / renumerados | 0 / 0 / 0 |
| Decisões aprovadas (DEC-0019) | 1 |
| Lacunas resolvidas (LAC-0008) | 1 |
| Versão da especificação | 1.0.0 → 1.1.0 |

Contagens de nós inalteradas: 3688 nós; N1=34, N2=209, N3=858, N4=2092, N5=493, N6=2; TCN=532. Por tipo (v0.3): CMT=44, CNC=2186, CSU=58, MTD=615, ORG=253, TCN=532 (v0.2: CMT=44, CNC=2182, CSU=58, MTD=620, ORG=252, TCN=532; 2.3.2.3 passou a ORG, 4 MTD passaram a CNC).

## 2. Item 2.1: DEC-0019 e Especificação 1.1.0

- DEC-0019 **aprovada** pelo responsável (data informada por ele: 2026-11-10; a data do sistema nesta execução é 2026-11-09, divergência apenas registrada). Nenhuma outra DEC foi aprovada.
- Especificação Mestra **1.0.0 → 1.1.0 (MINOR)**: 4.10 (formato `- ↪ [→ ID-alvo] Nome-alvo · relação=REL · motivo=texto`; ID do nó-alvo, não ID próprio; `relação` mantido e obrigatório; sem ID próprio; convenção de posição), 4.8 (um marcador), A.3 (V15) e 18.4 (histórico). Arquivo `Especificacao_Mestra_v1.1.0.md` (SHA-256 21bb89612cbae738…).
- Justificativa do MINOR: o campo `relação` é acrescentado como obrigatório e o formato é formalizado de modo compatível; nenhum artefato usava o literal anterior. **PATCH 1.0.1** seria a alternativa de classificação; fica à decisão do responsável.
- `Registro_de_Decisoes_v0.3.md`: DEC-0019 "aprovada" + seção "Atualizações da Fase 2B" com impacto e migração (18.2). `Registro_de_Lacunas_Adiados_XR_v0.3.md`: LAC-0008 resolvida.
- Validador `validate_indice_v03.py`: `X-REF-FORMATO` agora só dispara por linha fora do formato aprovado ou por inconsistência entre 4.10 e o estado da DEC-0019 (lidos dos próprios arquivos). Nenhuma outra regra foi enfraquecida (ver relatório de validação).

## 3. Item 3.1: re-ancoragem de 5.4.1.5 (X-REL-RESTR)

| Antes | Depois |
|---|---|
| 5.4.1.5 Infraestrutura como código · IMPLEMENTADO-POR → 24.4.2.1 Terraform e OpenTofu (agora ORG) | 5.4.1.5 · IMPLEMENTADO-POR → 24.4.2.1.1 Terraform (TCN) |
| | 5.4.1.5 · IMPLEMENTADO-POR → 24.4.2.1.2 OpenTofu (TCN) |

Semântica preservada: a relação original apontava para as duas ferramentas do agrupador; cada uma é TCN e implementa a infraestrutura como código. Seguro e sem decisão adicional.

## 4. Item 3.2: linhas ↪ (formato DEC-0019)

Todas as 56 linhas já estavam no formato aprovado (`- ↪ [→ ID-alvo] Nome-alvo · relação=REL · motivo=texto`). Revisão: alvo existe e nome igual ao do índice (56/56); sem ↪ circulares; sem ↪ repetidas; dono = nó anterior com indentação −2. Alterações:

| # | Dono → alvo (antes) | Ação | Depois | Motivo da ação |
|---|---|---|---|---|
| 1 | 9.1 → 9.1.1.7 VER | **removida** | — | alvo é descendente do dono (X-REF-ANC): referência redundante |
| 2 | 10.3.3 → 10.3.3.8 VER | **removida** | — | alvo é descendente do dono (X-REF-ANC) |
| 3 | 21.4 → 21.4.1.9 VER, motivo "atenção e KV cache em 10.x" | **reapontada** | 21.4 → 10.3.3.5 Atenção agrupada (MQA, GQA, MLA) VER, motivo "MQA, GQA e MLA reduzem o KV cache; lar da atenção agrupada em 10.x" | alvo era descendente (X-REF-ANC) e o motivo citava a área 10 com alvo na área 21 (X-REF-MOTIVO); a intenção do motivo era apontar a atenção em 10.x |
| 4 | 26.1 → 26.1.3.5 VER | **movida de dono** | 26.3 Privacidade em ML → 26.1.3.5 VER | alvo era descendente do dono 26.1 (X-REF-ANC); o motivo original era privacidade, coerente com 26.3 |
| 5 | 10.1.3 → 1.2.3.3 APL | código | VER | APL não existe em A.1; a intenção "aplica" é a inversa derivada de APLICA-SE-EM, que não se lista; a relação direta já está no Registro (1.2.3.3 APLICA-SE-EM 10.1.3) |
| 6 | 10.2 → 1.3.4.1 APL | código | VER | idem (1.3.4.1 APLICA-SE-EM 10.2) |
| 7 | 17.5 → 11.5 APL | código | VER | idem (11.5 APLICA-SE-EM 17.5) |
| 8 | 2.3.2.3 → 2.6.1.4 VER | **nova** | 2.3.2.3 → 2.6.1.4 Cálculo de poder e tamanho de amostra, motivo "poder estatístico e cálculo de amostra têm lar em 2.x" | consequência da decisão de 2.3.2.3 (seção 7). Era uma das 24 conversões em referência (R) da Fase 1; as 23 restantes continuam adiadas |

Não alteradas, por decisão: 14 ↪ cujo par (dono, alvo) também figura no Registro de Relações (3 com a mesma relação: 9.3.3→1.2.6.3 PRE, 9.9→2.6.3.7 VER, 18.2→17.3 PRE). A ↪ é o ponteiro visível na árvore; a relação está no registro. Se o responsável entender isso como redundância, a remoção é mecânica (pendência operacional OP-06).

## 5. Item 3.3: códigos APL e duplicidades

- **APL (3):** ver linhas 5 a 7 acima. Substituição por VER, único código permitido que corresponde a "ponteiro para o lar do conhecimento geral" sem inverter a direção de uma relação listada.
- **X-REL-DUP (2 pares):**

| Par | Relações antes | Mantida | Removida | Razão |
|---|---|---|---|---|
| 18.3.1 → 18.3.2.1 | DEP, IMPLEMENTADO-POR | IMPLEMENTADO-POR | DEP | O protocolo MCP implementa o uso de ferramentas; DEP é mais fraca e subsumida |
| 27.3 → 19.2 | PRE, VER | PRE | VER | Métricas são pré-requisito de justiça e viés; VER é subsumida |

## 6. Item 3.4: CSU sem APLICA-SE-EM (58)

Direção adotada: **CSU é a origem** e o destino é o lar do conhecimento geral (Especificação 12.3 item 5 e fluxo 7.4 passo 4; validador). Há um conflito de redação com 7.2 (APLICA-SE-EM entre conhecimentos gerais e contextos de aplicação existentes, onde a origem é o conhecimento geral): ver pendência DA-08. Foram acrescentadas **25 relações** para 23 CSU, só com destino claro; o restante tem justificativa abaixo.

| Origem (CSU) | Destino | Justificativa |
|---|---|---|
| 30.1.1.1 Imagens médicas e radiologia assistida por IA | 14.2 Tarefas de visão computacional | diagnóstico por imagem é visão computacional aplicada (reconhecimento, segmentação) |
| 30.1.1.2 PLN clínico e prontuários eletrônicos | 13.4 Tarefas de NLP | prontuários e notas clínicas são tarefas de PLN (extração, classificação) |
| 30.1.1.4 Saúde digital, dispositivos vestíveis e monitoramento | 16.5 Sensores e IoT | dispositivos vestíveis e monitoramento produzem dados de sensores e IoT |
| 30.1.1.6 Regulação de dispositivos médicos com IA (SaMD) | 27.6.1 Regulação | regulação de dispositivos médicos com IA é o contexto setorial da regulação geral de IA |
| 30.1.1.7 Privacidade e ética em dados de saúde | 26.3 Privacidade em ML | privacidade de dados de saúde aplica privacidade em ML (DP, memorização) |
| 30.1.1.7 Privacidade e ética em dados de saúde | 27.5.1 Ética aplicada à IA | ética em dados de saúde aplica a ética aplicada à IA |
| 30.1.2.1.2 Modelos de linguagem de proteínas | 13.3.2 Modelos de linguagem neurais | modelos de linguagem de proteínas são modelos de linguagem neurais sobre sequências |
| 30.1.2.4 Biologia sintética e desenho de proteínas | 12.1 Modelos generativos profundos | desenho de proteínas usa modelos generativos profundos |
| 30.2.2.1 Clima, previsão do tempo e geociências | 16.4 Dados geoespaciais | clima, tempo e geociências usam dados e ML geoespaciais |
| 30.2.2.3 Materiais e potenciais interatômicos aprendidos | 30.2.1 Aprendizado de máquina científico | potenciais interatômicos aprendidos são ML científico (30.2.1) |
| 30.2.2.4 Dinâmica de fluidos computacional com ML | 30.2.1 Aprendizado de máquina científico | CFD com ML usa PINNs, operadores neurais e substitutos (30.2.1) |
| 30.2.2.6 Manufatura e manutenção preditiva | 14.2.4 Inspeção visual e anomalias | inspeção de qualidade na manufatura é inspeção visual e detecção de anomalias |
| 30.2.2.6 Manufatura e manutenção preditiva | 16.5.2 Dados de eventos e telemetria | manutenção preditiva usa dados de eventos e telemetria |
| 30.2.2.7 Projeto de engenharia assistido por ML | 30.2.1.3 Modelos substitutos e emuladores | projeto assistido por ML usa modelos substitutos e emuladores |
| 30.3.2.1 Detecção de fraude | 9.6.3 Detecção de anomalias e novidades | detecção de fraude é detecção de anomalias |
| 30.3.2.2 Prevenção à lavagem de dinheiro | 9.6.3 Detecção de anomalias e novidades | detecção de transações suspeitas em PLD é detecção de anomalias |
| 30.3.3 Trading algorítmico e finanças quantitativas | 16.1 Séries temporais e previsão com ML | trading e finanças quantitativas aplicam previsão e modelagem temporal |
| 30.3.5 Econometria com ML | 9.9 Estimação causal com ML | econometria com ML aplica estimação causal com ML (DML, meta-aprendizes) |
| 30.3.6 Explicabilidade regulatória em finanças | 27.2 Interpretabilidade e explicabilidade | explicabilidade regulatória em finanças aplica interpretabilidade e explicabilidade |
| 30.4.3 Previsão de demanda e cadeia de suprimentos | 16.1 Séries temporais e previsão com ML | previsão de demanda é previsão de séries temporais |
| 30.4.4 Marketing, CRM e propensão | 9.9.4 Uplift modeling com ML | propensão e campanhas aplicam uplift modeling |
| 30.4.5 Atendimento ao cliente e contact centers | 18.5.1 Assistentes conversacionais e copilotos | atendimento ao cliente aplica assistentes conversacionais |
| 30.4.6 Agricultura de precisão | 16.4.2 ML geoespacial | agricultura de precisão aplica ML geoespacial (sensoriamento remoto) |
| 30.4.9 RH e recrutamento com atenção a justiça | 27.3 Justiça e viés | RH e recrutamento aplicam justiça e viés |
| 30.5.8 Arte, criatividade e IA criativa | 12.5 Geração de imagem, vídeo, áudio e 3D | IA criativa aplica geração de imagem, vídeo, áudio e 3D |

**Agrupadores (11)** sem relação própria: CSU cujo conteúdo é dado pelos filhos CSU; a relação fica nos filhos (onde há destino claro). Permanecem como achado `X-HIE5-CSU` (a regra não foi alterada).

30.1.1 Saúde e medicina, 30.1.2 Biologia e química, 30.1.2.1 Predição de estruturas e modelos de linguagem de proteínas, 30.1.2.3 Descoberta de fármacos e química computacional, 30.2.2 Domínios físicos e de engenharia, 30.2.2.2 Física de partículas, astronomia e cosmologia, 30.3 Aplicações financeiras, 30.3.2 Detecção de fraude e lavagem de dinheiro, 30.4 Aplicações empresariais, 30.5 Aplicações sociais, 30.5.3 Educação, tutoria inteligente e learning analytics

**Folhas sem destino claro (24)**: nenhuma relação criada, para não inventar destino. Pendência OP-02.

| CSU | Por que não foi criada relação |
|---|---|
| 30.1.1.3 Diagnóstico e prognóstico com ML clínico | combina classificação, sobrevivência e calibração; sem lar único do conhecimento geral |
| 30.1.1.5 Epidemiologia e saúde pública com ML | mistura inferência causal, séries temporais e estatística espacial (2.6.3, 16.1, 2.5.7); sem lar único |
| 30.1.2.1.1 Predição de estruturas de proteínas | depende de arquiteturas específicas (atenção, geometria equivariante); lar geral não unívoco no índice |
| 30.1.2.2 Genômica e biologia de sistemas com ML | sem lar de dados de sequência genômica no índice; destino não unívoco |
| 30.1.2.3.1 Descoberta de fármacos | combina grafos moleculares, modelos generativos e otimização; sem lar único |
| 30.1.2.3.2 Química computacional | sobrepõe 30.2.2.3 (materiais e potenciais); destino a decidir junto com possível SOB |
| 30.2.2.2.1 Física de partículas | sem lar geral de ML em física de partículas no índice |
| 30.2.2.2.2 Astronomia | sem lar geral de ML em astronomia no índice |
| 30.2.2.2.3 Cosmologia | sem lar geral de ML em cosmologia no índice |
| 30.2.2.5 Energia, redes elétricas e renováveis | combina previsão (16.1), otimização (1.3) e RL (11.x); sem lar único |
| 30.3.1 Crédito e scoring | classificação supervisionada + justiça + explicabilidade; sem lar único |
| 30.3.4 Gestão de risco e seguros | combina valores extremos (2.5.10), sobrevivência (2.5.6) e modelagem atuarial; sem lar único |
| 30.4.1 Precificação e receita | bandits (11.5) e causalidade (9.9) são plausíveis; escolha não unívoca |
| 30.4.2 Logística e roteirização | otimização combinatória e roteirização; lar do conhecimento geral não identificado sem investigação |
| 30.4.7 Telecomunicações e redes | sem lar geral claro para telecomunicações e redes |
| 30.4.8 Jogos e entretenimento | ambíguo entre IA de jogos (11.9) e geração ou recomendação |
| 30.5.1 Ciência social computacional | sem lar único (13.x, 16.2.2, 2.6) |
| 30.5.2 Humanidades digitais | sem lar único (13.x, 17.x) |
| 30.5.3.1 Tutoria inteligente | ambíguo entre agentes e LLMs (18.x) e modelagem do estudante |
| 30.5.3.2 Learning analytics | ambíguo entre psicometria (2.5.9) e séries temporais (16.1) |
| 30.5.4 Direito e legal tech | ambíguo entre RAG (18.2) e PLN (13.4) |
| 30.5.5 Governo digital e políticas públicas | sem destino único |
| 30.5.6 Clima e sustentabilidade (ESG) | sobrepõe 30.2.2.1; destino ambíguo |
| 30.5.7 Jornalismo e mídia | ambíguo (13.4, 12.x, 17.x) |

Resultado: CSU sem APLICA-SE-EM: 58 → 35 (11 agrupadores + 24 folhas).

## 7. Item 3.5: 27 pais com divergência de tipo

Critério: corrigir só erro claro; manter a divergência quando o pai é família/problema (CNC) e os filhos são os procedimentos (MTD). Resultado: **5 tipos alterados, 2 renomeações com tipo mantido, 20 mantidos.**

| Pai | Decisão | Antes | Depois | Justificativa |
|---|---|---|---|---|
| 1.1.5.2 | mantido | Decomposições tensoriais (CP, Tucker, Tensor Train) · CNC | Decomposições tensoriais (CP, Tucker, Tensor Train) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. CP, Tucker e Tensor Train são decomposições com procedimento próprio. |
| 1.8.4.3 | renomeado, tipo mantido | Controle ótimo (LQR e princípio de Pontryagin) · CNC | Controle ótimo · CNC | CNC mantido: o pai é o conceito de controle ótimo; LQR é MTD e o princípio de Pontryagin é CNC (teorema). Nome sem lista; o nome anterior vai para aliases. |
| 2.3.2.3 | MTD → ORG e renomeado | Valor-p, poder e tamanho de efeito · MTD | Valor-p e tamanho de efeito · ORG | o pai MTD só agrupava dois CNC e listava "poder" sem filho (lar do poder: 2.6.1.4). Passa a ORG, sem classificação própria; ↪ VER 2.6.1.4 para o poder. |
| 2.6.3.4 | mantido | Estimadores por matching, ponderação e duplamente robustos · CNC | Estimadores por matching, ponderação e duplamente robustos · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 2.6.3.6 | mantido | Diferenças em diferenças, descontinuidade e controle sintético · CNC | Diferenças em diferenças, descontinuidade e controle sintético · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 3.6.1.2 | mantido | Algoritmos quânticos (Shor, Grover) · CNC | Algoritmos quânticos (Shor, Grover) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 9.5.1.3 | mantido | Inferência exata (eliminação de variáveis, junction tree) · CNC | Inferência exata (eliminação de variáveis, junction tree) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 9.8.3.4 | tipo alterado | Mudança de covariáveis e de rótulos · MTD | Mudança de covariáveis e de rótulos · CNC | covariate shift e label shift são fenômenos (conceitos); filhos já CNC. Pai MTD → CNC. |
| 9.8.5.2 | mantido | Regularização (EWC) e replay · CNC | Regularização (EWC) e replay · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 10.1.2.1 | tipo alterado | Erro quadrático e entropia cruzada · MTD | Erro quadrático e entropia cruzada · CNC | funções de perda (erro quadrático, entropia cruzada) são objetos matemáticos (conceitos); filhos já CNC. Pai MTD → CNC. |
| 10.3.5.5 | tipo alterado | Sobresuavização e oversquashing · MTD | Sobresuavização e oversquashing · CNC | sobresuavização e oversquashing são fenômenos (conceitos); filhos já CNC. Pai MTD → CNC. |
| 11.1.2 | mantido | Iteração de valor e de política · CNC | Iteração de valor e de política · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 13.2.1.2 | mantido | BPE, WordPiece e Unigram · CNC | BPE, WordPiece e Unigram · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 13.2.2.2 | mantido | word2vec, GloVe e fastText · CNC | word2vec, GloVe e fastText · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 14.1.1.5 | mantido | Features clássicas (SIFT, HOG, ORB) · CNC | Features clássicas (SIFT, HOG, ORB) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 15.3.1 | renomeado, tipo mantido | Reconhecimento automático de fala (ASR: CTC, RNN-T, atenção) · CNC | Reconhecimento automático de fala (ASR) · CNC | CNC mantido: o pai é o problema/tarefa ASR; os filhos MTD são as abordagens (CTC, RNN-T, atenção). O nome já não repete a lista dos filhos; o nome anterior vai para aliases. |
| 17.5.2.2 | mantido | Modelos de interação de features (DLRM, DCN, DeepFM) · CNC | Modelos de interação de features (DLRM, DCN, DeepFM) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 20.5.1.6.4 | mantido | Detecção de drift (KS, PSI, MMD) · CNC | Detecção de drift (KS, PSI, MMD) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 21.3.1.2 | mantido | Fusão de operadores e tiling · CNC | Fusão de operadores e tiling · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 21.4.1.4 | mantido | Estratégias de decodificação (guloso, beam, amostragem, nucleus) · CNC | Estratégias de decodificação (guloso, beam, amostragem, nucleus) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 21.4.1.5 | mantido | Cache de prefixo e prefill em blocos · CNC | Cache de prefixo e prefill em blocos · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 27.2.2.3 | mantido | Intervenção em ativações (patching, steering) · CNC | Intervenção em ativações (patching, steering) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 29.1.2.1 | mantido | Planejamento baseado em amostragem (RRT, PRM) · CNC | Planejamento baseado em amostragem (RRT, PRM) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 29.2.2 | mantido | Políticas de difusão e transformers de ação · CNC | Políticas de difusão e transformers de ação · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 30.2.1.2 | mantido | Operadores neurais (FNO, DeepONet) · CNC | Operadores neurais (FNO, DeepONet) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |
| 34.2.1 | tipo alterado | Formulações STRIPS e PDDL · MTD | Formulações STRIPS e PDDL · CNC | STRIPS é formalismo e PDDL é linguagem de especificação: conceitos de representação; filhos já CNC. Pai MTD → CNC. Fronteira conceito/tecnologia (3.5): PDDL poderia ser TCN (classe PAD); decisão adiada (ver pendências). |
| 34.4.1.1 | mantido | Solvers SAT (DPLL, CDCL) · CNC | Solvers SAT (DPLL, CDCL) · CNC | CNC que define a família/problema; filhos MTD são os algoritmos específicos (família → procedimentos). Divergência legítima. |

**Aliases (N12):** o índice não tem campo de alias; os nomes anteriores ficam registrados aqui (histórico do nó) e devem migrar para os aliases das fichas e o Glossário quando existirem (OP-04). Tabela de renomeações:

| ID | Nome anterior (alias) | Nome novo |
|---|---|---|
| 1.8.4.3 | Controle ótimo (LQR e princípio de Pontryagin) | Controle ótimo |
| 2.3.2.3 | Valor-p, poder e tamanho de efeito | Valor-p e tamanho de efeito |
| 15.3.1 | Reconhecimento automático de fala (ASR: CTC, RNN-T, atenção) | Reconhecimento automático de fala (ASR) |
| 21.5.2.2 | cuBLAS e cuSOLVER | Bibliotecas NVIDIA de álgebra linear em GPU |
| 21.5.2.5 | NVIDIA Nsight Systems e Compute | Ferramentas NVIDIA de perfilamento de GPU |
| 22.1.3.5 | AWS Trainium e Inferentia | Aceleradores de IA da AWS |
| 24.4.2.1 | Terraform e OpenTofu | Provisionamento declarativo de infraestrutura |
| 24.6.4 | Jaeger e Tempo | Backends de rastreamento distribuído |
| 25.1.3.5 | Uvicorn e Gunicorn | Servidores de aplicação ASGI e WSGI para Python |
| 29.4.9 | NVIDIA Isaac Sim e Isaac Lab | Plataforma NVIDIA Isaac de simulação robótica |
| 34.4.2.2 | CaDiCaL e MiniSat | Implementações de solvers SAT |

Observações: (a) 34.2.1 passa a CNC; PDDL poderia ser TCN (classe PAD) pela fronteira de 3.5; **não** foi criado TCN (exigiria classe, maturidade e volatilidade não verificadas): pendência DA-09. (b) 2.3.2.3 virou ORG porque seu papel era só agrupar dois CNC; atributos derivados (5.5) passam a depender dos filhos. (c) Relações com os 7 nós de tipo alterado: nenhuma é restringida por tipo (verificado por `X-REL-RESTR`). Relação 15.3.1 PRE 15.1 apenas teve o nome da origem atualizado.

## 8. Item 3.6: 8 agrupadores ORG que substituíram TCN

Critério: nome descreve a categoria comum (não uma lista de produtos); escopo de ORG; não parece tecnologia individual; descrição inserida. IDs e filhos preservados. Os filhos TCN não foram alterados.

| ID | Nome anterior (alias) | Nome novo | Descrição de escopo |
|---|---|---|---|
| 21.5.2.2 | cuBLAS e cuSOLVER | Bibliotecas NVIDIA de álgebra linear em GPU | Bibliotecas da NVIDIA para álgebra linear densa e solvers em GPU; cada biblioteca é um nó TCN. |
| 21.5.2.5 | NVIDIA Nsight Systems e Compute | Ferramentas NVIDIA de perfilamento de GPU | Ferramentas da NVIDIA para perfilamento em nível de sistema e de kernel; cada ferramenta é um nó TCN. |
| 22.1.3.5 | AWS Trainium e Inferentia | Aceleradores de IA da AWS | Aceleradores projetados pela AWS para treino e inferência; cada família é um nó TCN. |
| 24.4.2.1 | Terraform e OpenTofu | Provisionamento declarativo de infraestrutura | Ferramentas de provisionamento declarativo de infraestrutura como código, com ecossistema de provedores e módulos; cada ferramenta é um nó TCN. |
| 24.6.4 | Jaeger e Tempo | Backends de rastreamento distribuído | Sistemas de armazenamento e consulta de traces distribuídos; cada sistema é um nó TCN. |
| 25.1.3.5 | Uvicorn e Gunicorn | Servidores de aplicação ASGI e WSGI para Python | Servidores que executam aplicações web Python sobre as interfaces ASGI e WSGI; cada servidor é um nó TCN. |
| 29.4.9 | NVIDIA Isaac Sim e Isaac Lab | Plataforma NVIDIA Isaac de simulação robótica | Simulador e arcabouço de aprendizado para robótica da plataforma NVIDIA Isaac; cada componente é um nó TCN. |
| 34.4.2.2 | CaDiCaL e MiniSat | Implementações de solvers SAT | Implementações de solvers SAT baseados em CDCL; a teoria está em 34.4.1.1; cada solver é um nó TCN. |

Cuidados: "Implementações de solvers SAT" evita colidir com 34.4.1.1 "Solvers SAT (DPLL, CDCL)" (conceito, 3.5); nenhum nome novo repete nome existente (N9/N11, verificado em tempo de geração); o nome de 29.4.9 mantém "NVIDIA Isaac" por ser a denominação da plataforma que reúne Isaac Sim e Isaac Lab.

## 9. Artefatos

| Artefato | Situação |
|---|---|
| Especificacao_Mestra_v1.1.0 | novo (emenda DEC-0019) |
| Registro_de_Decisoes_v0.3 | novo |
| Registro_de_Lacunas_Adiados_XR_v0.3 | novo (LAC-0008) |
| Indice_Mestre_v0.3 | novo |
| Registro_de_Progresso_v0.3 | novo (16 linhas de nome/tipo) |
| Registro_de_Relacoes_v0.3 | novo |
| Visoes_Derivadas_v0.3 | novo (regenerada; conteúdo das listas idêntico ao v0.2) |
| Registro_de_Tecnologias | **não alterado**: o v0.2 continua válido (mesmos 532 TCN, nomes e campos); verificado |
| Glossario, Registro_de_Sobreposicoes, IDs_Retirados, Fontes, Exclusoes_e_UR, Auditorias | não alterados (verificado: nenhum cita nome ou tipo alterado) |
| Fase2B_* , Checkpoint_CP-0004, Historico_de_Checkpoints_v0.3, validate_indice_v03.py, consistencia_v03.py, validacao/ | novos |

## 10. O que NÃO foi alterado

Nenhum ID criado, removido, renumerado ou reutilizado; nenhuma subdivisão, fusão, reposicionamento, SOB, classificação (dom/imp/nat) ou tecnologia alterada; as 112 subdivisões de confiança média, 22.1.2.1 a 22.1.2.4 e as demais itens do §4 do prompt seguem adiados (ver `Fase2B_Relatorio_de_Pendencias.md`).
