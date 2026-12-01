# Relatório da Parte 2: Índice Mestre

Versão do índice 0.1 (Rascunho), 2026-11-06. **Todos os números abaixo foram calculados pelo validador sobre o Markdown produzido.**

## 1. Áreas principais
34 grandes áreas (nível 1).

## 2. Categorias por nível hierárquico
nível 1: 34, nível 2: 209, nível 3: 858, nível 4: 1970, nível 5: 51. Total: 3122 nós. Profundidade máxima: 5. **O nível 4 concentra 63,1% dos nós**; o nível 5 tem apenas 51.

## 3. Elementos por tipo
CMT=36, CNC=1814, CSU=47, MTD=457, ORG=244, TCN=524 (`ORG` organizador, `CNC` conceito, `MTD` método, `TCN` tecnologia, `CSU` aplicação, `CMT` competência). Domínio: AVA=577, BAS=425, EXP=10, FRO=35, INT=1831. Importância: CPL=1975, EME=41, ESP=157, FUN=705.

## 4. Principais domínios interdisciplinares
Relações entre áreas diferentes: 113 de 210. Pares de áreas mais ligados: 1.0 Matemática pura ↔ 10.0 Deep Learning (15); 2.0 Probabilidade ↔ 9.0 Machine Learning clássico (12); 11.0 Aprendizagem por reforço ↔ 12.0 IA generativa (6); 1.0 Matemática pura ↔ 9.0 Machine Learning clássico (5); 2.0 Probabilidade ↔ 19.0 Avaliação (4); 10.0 Deep Learning ↔ 12.0 IA generativa (4); 6.0 Bancos de dados ↔ 17.0 Recuperação de informação (4); 1.0 Matemática pura ↔ 29.0 Robótica (3). Nós com natureza `ITD` (interdisciplinar): 96; as áreas com mais: 30.0 (54), 33.0 (42).

## 5. Sobreposições registradas
37 sobreposições legítimas: S1=16, S2=16, S3=2, S4=3 (S1 contextos distintos, S2 perspectivas, S3 tecnologia multiuso, S4 níveis). Há também 56 linhas de referência (↪) e 210 relações; homônimos desambiguados no glossário.

## 6. Exclusões relevantes
4 itens excluídos (EXC-0001 a EXC-0004): blockchain como domínio (E1); catálogos exaustivos de produtos e versões (E4); itens de exame específicos de produto de um provedor (E1); desenvolvimento web front-end geral (E1, a reavaliar). Detalhe em `Registro_de_Exclusoes_e_UR`.

## 7. Lacunas e questões em aberto
18 lacunas abertas (7 Maior, 11 Menor). As mais importantes:
1. **Profundidade e granularidade** (ver 2 e AUD-0003): 122 folhas com lista entre parênteses, 1201 com vírgula ou conjunção no nome.
2. **Tecnologias não verificadas**: 522 de 524.
3. **Classificação** herdada por grupo; importância por perfil não registrada.
4. UR por área incompleto (cinco fontes independentes por área).
5. Ambiguidade da linha de referência `↪` em 4.10 e a criação do Registro de Relações (decisões propostas DEC-0019 e DEC-0021).

## 8. Fontes e datas de verificação
30 fontes registradas; 10 consultadas em 2026-11-06 (chamadas de artigos do NeurIPS 2026 e do ICML 2026, escopo da trilha de avaliação e dados, guias de certificação de nuvem, fontes de tecnologia); 20 citadas de memória, marcadas `[N]`. Duas tecnologias com data de verificação. Detalhe em `Registro_de_Fontes`.

## 9. Resultados das cinco auditorias (todas internas, nenhuma independente)
| Auditoria | Resultado |
|---|---|
| COMP completude | Aprovada com ressalvas: 99,5% do UR mapeado, 100% resolvido, mas critério (d) e UR por área não atendidos |
| DUP duplicidade | Aprovada para duplicidade lexical e de tecnologias; semântica não verificada |
| HIE hierarquia | Aprovada na integridade formal (0 achados); **reprovada na granularidade e profundidade** |
| TEC tecnologias | **Reprovada** para promoção a `AU` (99,6% sem verificação); aprovada quanto à organização |
| GLB global | **Não aprovada**: falta auditoria independente e teste de continuidade a frio |

## 10. Checkpoints
CP-0001 (reconstruído, Parte 1) e CP-0002 (final da Parte 2). Numeração **não congelada**. Nenhuma ficha existe.

## 11. Próximo passo recomendado
1. Revisar o índice, em especial as áreas de maior e menor tamanho e a classificação.
2. Decidir sobre uma passagem de **aprofundamento** (nível 5 e seguintes, até o tópico atômico) antes do congelamento. É a principal fraqueza do índice atual.
3. Ratificar ou corrigir as decisões propostas (`DEC-0013` em diante).
4. Pedir uma **auditoria independente** em sessão nova, com o teste de continuidade a frio.
5. Só então promover para candidata `1.0-rc.1` e aprovar com `APROVO O ÍNDICE vX.Y.Z`. A Parte 3 depende de autorização explícita.

## Distribuição por área
| Área | Nome | Nós | Nível 2 | Tecnologias | Fronteira |
|---|---|---|---|---|---|
| 1.0 | Matemática pura e aplicada | 311 | 9 | 18 | 0 |
| 2.0 | Probabilidade, estatística e teoria da informação | 224 | 7 | 4 | 0 |
| 3.0 | Fundamentos de ciência da computação | 124 | 7 | 4 | 4 |
| 4.0 | Programação e linguagens | 98 | 5 | 44 | 0 |
| 5.0 | Engenharia de software | 107 | 7 | 26 | 0 |
| 6.0 | Bancos de dados e sistemas de informação | 103 | 5 | 42 | 0 |
| 7.0 | Engenharia de dados | 105 | 6 | 33 | 0 |
| 8.0 | Análise, visualização e processamento de dados | 49 | 3 | 16 | 0 |
| 9.0 | Machine Learning clássico e teoria da aprendizagem | 210 | 10 | 21 | 6 |
| 10.0 | Deep Learning | 162 | 7 | 14 | 7 |
| 11.0 | Aprendizagem por reforço e decisão sequencial | 74 | 12 | 6 | 0 |
| 12.0 | IA generativa e modelos fundacionais | 114 | 6 | 11 | 1 |
| 13.0 | Processamento de linguagem natural | 62 | 6 | 5 | 0 |
| 14.0 | Visão computacional | 79 | 6 | 15 | 0 |
| 15.0 | Áudio, fala e processamento de sinais | 32 | 4 | 6 | 0 |
| 16.0 | Séries temporais, grafos, dados tabulares e demais modalidades | 62 | 5 | 15 | 0 |
| 17.0 | Recuperação de informação, busca, recomendação e ranking | 77 | 7 | 5 | 2 |
| 18.0 | Sistemas baseados em LLMs: prompting, RAG, agentes e ferramentas | 89 | 6 | 22 | 0 |
| 19.0 | Avaliação, experimentação e medição de sistemas de ML | 83 | 7 | 13 | 0 |
| 20.0 | MLOps, LLMOps e operação de sistemas de ML | 93 | 8 | 30 | 0 |
| 21.0 | Treinamento em escala e engenharia de inferência | 111 | 5 | 40 | 0 |
| 22.0 | Hardware, aceleradores e computação de alto desempenho | 64 | 5 | 22 | 0 |
| 23.0 | Sistemas distribuídos, concorrência e computação paralela | 56 | 5 | 8 | 0 |
| 24.0 | Cloud computing, infraestrutura, contêineres e orquestração | 96 | 8 | 43 | 0 |
| 25.0 | Arquitetura de software e de sistemas de IA | 50 | 6 | 5 | 0 |
| 26.0 | Segurança e privacidade em IA | 99 | 5 | 17 | 0 |
| 27.0 | IA confiável, responsável e governança | 93 | 6 | 12 | 9 |
| 28.0 | Pesquisa científica e metodologia | 36 | 4 | 7 | 0 |
| 29.0 | Robótica, IA incorporada e sistemas autônomos | 43 | 4 | 11 | 1 |
| 30.0 | IA aplicada a domínios científicos e industriais | 57 | 5 | 0 | 0 |
| 31.0 | Negócios, produto e economia de IA | 33 | 4 | 0 | 0 |
| 32.0 | Competências profissionais e humanas | 38 | 6 | 0 | 0 |
| 33.0 | Fundamentos interdisciplinares | 43 | 7 | 0 | 0 |
| 34.0 | IA simbólica, busca e planejamento | 45 | 6 | 9 | 5 |
