# Estado do projeto: checkpoint CP-0006 (anterior: CP-0005)

> Arquivo único: só o estado atual. Versões anteriores no git, pelas tags `CP-xxxx` (a partir do CP-0004).

## Checkpoint

- **Projeto:** ML Engineering Encyclopedia
- **Data / sessão:** 2026-12-01 / simplificação do repositório (DEC-0028 e DEC-0029)
- **Versão da especificação:** 2.0.0
- **Versão do índice:** 0.3 (candidata, NÃO aprovada); nós e IDs inalterados
- **Estado da numeração:** Candidata, NÃO congelada
- **Subárvore possuída:** todas (sessão única)
- **Status (contagem de nós):** ND=3688 | DV=0 | DS=0 | AU=0 | AP=0. Não há fichas
- **Contagens de controle:** nós=3688 | por nível: N1=34, N2=209, N3=858, N4=2092, N5=493, N6=2 | por tipo: CMT=44, CNC=2186, CSU=58, MTD=615, ORG=253, TCN=532 | relações=234 | referências ↪=55 | sobreposições=37 | itens do UR=182
- **Validador:** 0 críticos, 1 maior (`X-HIE5-CSU`), 8 menores (`V13-ALERTA`)
- **Decisões desta sessão:** DEC-0028 (estrutura enxuta; especificação 2.0.0) e DEC-0029 (encerra itens cujas listas não existem mais), aprovadas. DEC-0027 substituída pela DEC-0028
- **Aprovações:** nenhuma do índice nem de congelamento. DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025 permanecem propostas
- **Limitações da sessão:** sem consulta web; validação interna, não independente; o validador não comprova atomicidade nem completude semântica. Não há trecho-âncora (não há fichas)
- **Próxima ação:** o responsável ratifica ou rejeita as DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025

## Bloqueiam a aprovação do índice

1. Ratificar ou rejeitar as DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025. O índice já as aplica. Na DEC-0024, a lista dos nós fundidos não está disponível: avalia-se o resultado atual.
2. Decidir os nós 22.1.2.1 a 22.1.2.4 (NVLink/NVSwitch, Infinity Fabric/ICI, PCIe/CXL, Ethernet/InfiniBand): exigem `classe_tec`, maturidade, volatilidade e a fronteira conceito × tecnologia.
3. Aprovar uma DEC sobre a direção de APLICA-SE-EM antes de congelar as relações de CSU. A seção 7.2 usa conhecimento geral → contexto (22 relações de origem não-CSU); 12.3 item 5 e 7.4 passo 4 usam CSU → lar do conhecimento geral (25 relações de origem CSU).

## Pendências que não bloqueiam

| # | Pendência |
|---|---|
| OP-01 | Revisar os nomes "…: visão geral" (9.1.1.3.1, 9.1.1.3.2, 9.1.1.6.2) |
| OP-02 | 24 CSU folha sem destino claro de APLICA-SE-EM (tabela abaixo) |
| OP-03 | 11 CSU agrupadores sem relação própria: decidir se 12.3 item 5 se aplica a eles (lista abaixo) |
| OP-04 | Migrar os 11 nomes anteriores (`glossario.md`) para as fichas, quando existirem |
| OP-06 | 14 linhas ↪ repetem um par de `relacoes.md`: manter ou remover |
| OP-09 | 530 dos 532 TCN com `ver=NV`; em 16 deles, classe, maturidade e volatilidade foram herdadas do nó de origem. Verificar em fonte |
| DA-02 | 22.1.2.1 a 22.1.2.4 (ver bloqueio 2) |
| DA-06 | Revisão ampla das classificações herdadas (563 filhos) e auditoria dos 532 TCN |
| DA-08 | Direção de APLICA-SE-EM (ver bloqueio 3) |
| DA-09 | PDDL (34.2.1.2) e outros filhos CNC que citam tecnologia ou padrão: fronteira conceito × tecnologia (3.5) |
| DA-10 | 26.3.1.4 (escopo do nome) e 30.3.3 (reestruturar finanças quantitativas) |

Encerrados sem execução pela DEC-0029: DA-01, DA-03, DA-04, DA-05, DA-07, OP-05 e OP-08. Os demais números ausentes foram concluídos ou deixaram de se aplicar.

## Lacunas (LAC)

Abertas: 16 (7 Maior, 9 Menor).

| ID | Severidade | Alvo | Descrição | Plano | Estado |
|---|---|---|---|---|---|
| LAC-0001 | Maior | — | O UR por área não atinge cinco fontes independentes verificadas em cada área (12.2); o UR usado é global, com quatro fontes verificadas nesta sessão e demais citadas de memória [N] | Executar AUD-COMP por área com UR próprio antes de qualquer ficha da área | aberta |
| LAC-0002 | Maior | — | A grande maioria dos nós TCN tem ver=NV; apenas os verificados nesta sessão têm data | Verificar nós ALT e MED no momento do desenvolvimento de cada ficha (6.5) | aberta |
| LAC-0003 | Maior | — | dom, imp e nat foram atribuídos por herança de grupo e revisados por amostragem; revisão nó a nó pendente | Revisar a classificação na ficha de cada nó e reclassificar com registro (4.5) | aberta |
| LAC-0004 | Maior | — | A importância por perfil (imp_perfil) não foi registrada no índice | Registrar exceções nas fichas (5.2, regra 3) | aberta |
| LAC-0005 | Menor | 10.7.2 TensorFlow | Maturidade Consolidada versus Legada a reavaliar em fonte oficial | Reavaliar em AUD-TEC | aberta |
| LAC-0006 | Menor | 24.5.2.3 Google Vertex AI | Relato secundário de renomeação de Vertex AI e de Azure AI Foundry em 2025–2026 não confirmado em fonte oficial | Verificar nomes oficiais e aliases em AUD-TEC | aberta |
| LAC-0007 | Menor | 27.6.1.1 Regulamento europeu de IA (EU AI Act) | Estado de vigência e cronograma do EU AI Act em 2026 não verificados | Verificar fonte oficial ao desenvolver a ficha | aberta |
| LAC-0008 | Menor | — | Ambiguidade da linha de referência (↪) em 4.10: o que é "ID da referência" | Resolvida pela DEC-0019 (aprovada) e pela Especificação v1.1.0 (4.10 e 4.8): o ID na referência é o ID do nó-alvo. | **resolvida** (Fase 2B) |
| LAC-0009 | Menor | — | O Registro de Relações não está previsto em 15.2; foi criado como complemento derivado de 7.2 e 7.9 | Resolvida pela DEC-0028: a especificação 15.2 indica `relacoes.md`. Não ratifica a DEC-0021 | **resolvida** |
| LAC-0010 | Maior | — | Nós de família tecnológica (agrupam produtos equivalentes) usados em categorias de baixa relevância decisória | Refinar ou dividir em fichas conforme 6.3 | aberta |
| LAC-0011 | Menor | 4.2.17 Mojo | Maturidade e licenciamento de linguagens e frameworks em rápida mudança (Mojo, Genesis, Muon) não verificados | Verificar em AUD-TEC | aberta |
| LAC-0012 | Menor | 24.5.1.1 Amazon Web Services | Possível substituição do exame MLA-C01 por MLA-C02 (relato secundário) | Verificar em fonte oficial se a certificação for usada como UR | aberta |
| LAC-0013 | Maior | — | Profundidade heterogênea entre áreas (ver AUD-HIE: contagens por área) | Revisar assimetrias antes da expansão | aberta |
| LAC-0014 | Menor | 4.1.2.7 Programação probabilística | Active inference e princípio de energia livre não representados | Avaliar inclusão em AUD-COMP de 9.x e 33.x | aberta |
| LAC-0015 | Menor | 5.0 Engenharia de software | Desenvolvimento web geral (front-end) excluído (EXC-0004); avaliar interfaces para produtos de IA | Reavaliar em AUD-COMP de 31.x | aberta |
| LAC-0016 | Maior | — | Profundidade e granularidade: poucas folhas de nível 4 foram subdivididas (profundidade máxima 5); muitas folhas ainda agregam vários subtópicos (listas entre parênteses e nomes compostos), o que contraria o critério de tópico atômico (3.3). Ver contagens no relatório | Subdividir até o tópico atômico, por área, em adições append-only (4.5) | aberta |
| LAC-0017 | Menor | — | Descrições de escopo ausentes nos nós ORG de nível 3 e na maioria das folhas | Completar na próxima passagem de AUD-HIE | aberta |
| LAC-0018 | Menor | — | Apenas uma tecnologia está classificada como Experimental; a maturidade Emergente versus Experimental precisa de revisão com fonte | Revisar em AUD-TEC | aberta |

## Adiados (ADI) e referências cruzadas pendentes (XR)

Nenhum ADI. Nenhum XR.

## Auditorias com ações abertas (12.1)

Todas feitas em 2026-11-06 sobre o índice 0.1, pela própria sessão autora (**não independentes**). Os números valem para aquela versão; os relatórios completos estão no git (tag `CP-0005`). Nenhum nó foi promovido a `AU`.

| ID | Modalidade e escopo | Método | Achados e resultado | Ações abertas |
|---|---|---|---|---|
| AUD-0001 | COMP, global | UR global (30 fontes, 10 consultadas), 182 itens mapeados, 6 cenários, cobertura por perfil | 181 itens mapeados e 1 excluído; 3 lacunas de mapeamento corrigidas. **Aprovada com ressalvas** | UR por área (LAC-0001); critério (d) de 12.2 |
| AUD-0002 | DUP, global | Comparação lexical de nomes, siglas e tecnologias | Duplicidades corrigidas; 37 SOB. **Aprovada** só para duplicidade lexical e de tecnologias | Duplicidade semântica não verificada |
| AUD-0003 | HIE, 100% dos nós | Validador sobre o Markdown (V1–V14, largura, ancestral-descendente) | Forma sem violações; **reprovada** em granularidade e profundidade | LAC-0013, LAC-0016, LAC-0017, LAC-0003 |
| AUD-0004 | TEC, nós `TCN` | Conferência de campos; verificação em fonte de amostra mínima | Organização aprovada; **reprovada** para `AU` | LAC-0002 (OP-09) |
| AUD-0005 | GLB, global | Reexecução das anteriores, lacunas entre áreas, princípios | **Não aprovada** | Auditoria independente e teste de continuidade a frio |

## Referência: alertas e divergências aceitas

- **`V13-ALERTA` (8):** 9.1.1.3.1, 9.1.1.3.2, 9.1.1.6.2, 1.7.2.1, 33.7.2, 5.7.1, 10.2.1.3 e 16.0. A palavra da lista N10 aparece como qualificador dentro de um nome específico; não são defeitos (os 3 primeiros têm revisão de nome em OP-01).
- **Pai e filhos de tipos diferentes, mantidos:** 1.1.5.2, 2.6.3.4, 2.6.3.6, 3.6.1.2, 9.5.1.3, 9.8.5.2, 11.1.2, 13.2.1.2, 13.2.2.2, 14.1.1.5, 17.5.2.2, 20.5.1.6.4, 21.3.1.2, 21.4.1.4, 21.4.1.5, 27.2.2.3, 29.1.2.1, 29.2.2, 30.2.1.2, 34.4.1.1. O pai `CNC` define a família ou o problema e os filhos `MTD` são os procedimentos.
- **Renomeados com o tipo mantido:** 1.8.4.3 e 15.3.1.

## CSU sem APLICA-SE-EM (35 de 58)

Direção adotada até a decisão de DA-08: CSU é a origem. É o achado `X-HIE5-CSU`.

**Agrupadores (11)**, cobertos pelos filhos:

30.1.1 Saúde e medicina, 30.1.2 Biologia e química, 30.1.2.1 Predição de estruturas e modelos de linguagem de proteínas, 30.1.2.3 Descoberta de fármacos e química computacional, 30.2.2 Domínios físicos e de engenharia, 30.2.2.2 Física de partículas, astronomia e cosmologia, 30.3 Aplicações financeiras, 30.3.2 Detecção de fraude e lavagem de dinheiro, 30.4 Aplicações empresariais, 30.5 Aplicações sociais, 30.5.3 Educação, tutoria inteligente e learning analytics

**Folhas sem destino claro (24)**, sem relação para não inventar destino:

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

## Retomada

1. Ler `CLAUDE.md`, `especificacao.md`, `indice.md` (por trechos) e este arquivo.
2. Rodar `python3 validar.py` e conferir as contagens de controle.
3. Executar a próxima ação. Não executar itens adiados, não congelar IDs nem iniciar a Parte 3 sem autorização.
4. Aprovação: `APROVO <ID ou escopo>` (16.4); índice: `APROVO O ÍNDICE vX.Y.Z` (4.4).
