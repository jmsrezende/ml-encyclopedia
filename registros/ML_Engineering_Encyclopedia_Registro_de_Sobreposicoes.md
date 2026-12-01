# Registro de Sobreposições Legítimas

| ID | Nós | Critério | Justificativa |
|---|---|---|---|
| SOB-0001 | 10.1.2 Funções de perda ↔ 10.4.3 Embeddings e aprendizado de métricas | S2 | Perdas contrastivas e triplet como função objetivo (10.x) versus aprendizado de métricas e geometria de embeddings (10.x) |
| SOB-0002 | 10.3.6 Mistura de especialistas (MoE) ↔ 21.1.1.4 Paralelismo de especialistas (MoE) | S2 | Arquitetura MoE (10.x) versus paralelismo de especialistas no treino distribuído (21.x) |
| SOB-0003 | 11.4 Gradiente de política e atores-críticos ↔ 12.3.2.4 Otimização de política em LLMs (PPO, REINFORCE e variantes) | S1 | Algoritmos de gradiente de política em RL (11.x) versus otimização de política em LLMs com restrições próprias (12.x) |
| SOB-0004 | 1.3.4 Otimização estocástica e em larga escala ↔ 10.2 Treinamento de redes profundas | S1 | Teoria de SGD e métodos adaptativos (1.x) versus sua aplicação, hiperparâmetros e dinâmica em redes profundas (10.x): conteúdo materialmente distinto |
| SOB-0005 | 2.6.3 Inferência causal ↔ 9.9 Estimação causal com ML | S1 | Identificação causal (2.x) versus estimadores baseados em ML (9.x): restrições e modos de falha distintos |
| SOB-0006 | 2.6.1 Planejamento de experimentos (DoE) ↔ 19.4 Experimentação online | S1 | Delineamento de experimentos (2.x) versus experimentação online de produto (19.x): interferência, métricas e plataformas específicas |
| SOB-0007 | 2.5.5 Séries temporais: abordagem estatística ↔ 16.1 Séries temporais e previsão com ML | S2 | Perspectiva estatística (inferência) versus aprendizado de máquina (previsão e escala) sobre séries temporais |
| SOB-0008 | 1.5.4 Teoria dos grafos ↔ 10.3.5 Redes neurais em grafos | S1 | Teoria dos grafos (1.x) versus redes neurais em grafos (10.x) |
| SOB-0009 | 10.3.5 Redes neurais em grafos ↔ 16.2 Aprendizado em grafos e redes | S1 | Arquiteturas de GNN (10.x) versus tarefas e escalabilidade em grafos (16.x) |
| SOB-0010 | 1.5.4 Teoria dos grafos ↔ 16.2.2 Ciência de redes | S1 | Matemática de grafos versus ciência de redes aplicada |
| SOB-0011 | 6.3.4 Bancos vetoriais e extensões vetoriais ↔ 17.3 Índices e algoritmos de ANN | S3 | Bancos vetoriais (6.x) como produtos versus algoritmos de ANN (17.x) |
| SOB-0012 | 17.3 Índices e algoritmos de ANN ↔ 18.2 Geração aumentada por recuperação (RAG) | S1 | Busca vetorial (17.x) versus arquitetura de RAG (18.x) |
| SOB-0013 | 20.4 Serving e implantação de modelos ↔ 21.4 Inferência de LLMs | S1 | Serving geral de modelos (20.x) versus mecânica e motores de inferência de LLMs (21.x) |
| SOB-0014 | 21.1 Treinamento distribuído ↔ 23.1 Fundamentos de sistemas distribuídos | S1 | Treino distribuído de modelos (21.x) versus fundamentos de sistemas distribuídos (23.x) |
| SOB-0015 | 1.4.1.4 Formatos numéricos de baixa precisão (FP16, BF16, FP8, FP4, INT8, microscaling) ↔ 22.1.1.4 Suporte a esparsidade e a formatos de baixa precisão em hardware | S2 | Propriedades numéricas de formatos de baixa precisão (1.x) versus suporte em hardware (22.x) |
| SOB-0016 | 1.4.1.4 Formatos numéricos de baixa precisão (FP16, BF16, FP8, FP4, INT8, microscaling) ↔ 21.2.1 Quantização | S1 | Formatos numéricos (1.x) versus técnicas de quantização de modelos (21.x) |
| SOB-0017 | 21.2 Compressão e otimização de modelos ↔ 12.3.2 Alinhamento por preferências | S4 | Destilação geral (21.x) versus destilação de LLMs no pós-treino (12.x) |
| SOB-0018 | 26.3 Privacidade em ML ↔ 7.6.2 Dados para modelos de fundação | S2 | Privacidade em ML (26.x) versus governança e anonimização de dados (7.x) |
| SOB-0019 | 26.2 Segurança de LLMs e agentes ↔ 18.4 Agentes baseados em LLMs | S2 | Segurança de LLMs e agentes (26.x) versus controle e limites de agentes como engenharia (18.x) |
| SOB-0020 | 11.8.4 RL baseado em preferências e modelos de recompensa ↔ 12.3.2 Alinhamento por preferências | S1 | Modelos de recompensa e RL por preferências (11.x) versus alinhamento de LLMs por preferências (12.x) |
| SOB-0021 | 19.3 Avaliação de LLMs e sistemas generativos ↔ 20.6 LLMOps | S2 | Avaliação de LLMs (19.x) versus avaliação contínua e observabilidade em produção (20.x) |
| SOB-0022 | 5.6.1.2 Reprodutibilidade de código e ambientes ↔ 19.1 Fundamentos de avaliação | S2 | Reprodutibilidade de código e ambientes (5.x) versus rigor e reprodutibilidade experimental (19.x) |
| SOB-0023 | 20.7 Custo e eficiência ↔ 22.3.6 Pegada energética e de carbono de datacenters | S2 | Custos e eficiência operacional (20.x) versus infraestrutura física e energia (22.x) |
| SOB-0024 | 27.5.2.4 Impacto ambiental de IA (Green AI) ↔ 22.3.6 Pegada energética e de carbono de datacenters | S2 | Impacto ambiental de IA como tema ético (27.x) versus infraestrutura de datacenter (22.x) |
| SOB-0025 | 7.5.3.1 Feast ↔ 7.4.4.7 DVC | S3 | Plataformas de features e de versionamento de dados (7.x) utilizadas em MLOps (20.x) |
| SOB-0026 | 1.9 Teoria dos jogos e teoria da decisão ↔ 11.8.4 RL baseado em preferências e modelos de recompensa | S1 | Teoria dos jogos (1.x) versus RL multiagente e preferências (11.x) |
| SOB-0027 | 1.8.4 Teoria de controle ↔ 29.1.2 Planejamento de movimento e navegação | S2 | Teoria de controle (1.x) versus planejamento de movimento em robótica (29.x) |
| SOB-0028 | 1.8.4.6 Estimação de estado (filtro de Kalman) ↔ 2.5.5 Séries temporais: abordagem estatística | S2 | Filtro de Kalman em controle (1.x) versus espaço de estados em séries temporais (2.x) |
| SOB-0029 | 2.5.9.1 Teoria de resposta ao item (IRT) ↔ 19.3 Avaliação de LLMs e sistemas generativos | S2 | IRT como modelo estatístico (2.x) versus uso em avaliação de benchmarks (19.x) |
| SOB-0030 | 9.5.5 Quantificação de incerteza em ML ↔ 2.3.6 Predição conformal e inferência livre de distribuição | S1 | Quantificação de incerteza em ML (9.x) versus predição conformal estatística (2.x) |
| SOB-0031 | 10.2.1.7 Adam e AdamW ↔ 1.3.4.7 Métodos adaptativos: teoria (AdaGrad, RMSProp, Adam) | S1 | Uso prático de Adam e AdamW (10.x) versus teoria de métodos adaptativos (1.x) |
| SOB-0032 | 10.4.3 Embeddings e aprendizado de métricas ↔ 17.2.2.1 Embeddings de texto e de documentos | S1 | Embeddings gerais e aprendizado de métricas (10.x) versus embeddings para recuperação (17.x) |
| SOB-0033 | 13.2.1 Tokenização e normalização ↔ 12.2 Modelos de linguagem de grande escala (LLMs) | S2 | Tokenização como tema de NLP (13.x) versus seu papel em LLMs (12.x) |
| SOB-0034 | 10.6.4 Leis de escala e fenômenos emergentes ↔ 12.2.1 Pré-treino de LLMs | S2 | Leis de escala como teoria (10.x) versus compute ótimo de pré-treino (12.x) |
| SOB-0035 | 9.1.1.3 Aprendizado semi-supervisionado e auto-supervisionado ↔ 9.8.1 Aprendizado semi-supervisionado | S4 | Visão geral dos paradigmas (nível básico, 9.x) versus métodos de aprendizado semi-supervisionado (9.x) |
| SOB-0036 | 9.1.1.3 Aprendizado semi-supervisionado e auto-supervisionado ↔ 10.4.2 Aprendizado auto-supervisionado | S4 | Visão geral dos paradigmas (9.x) versus métodos auto-supervisionados em redes profundas (10.x) |
| SOB-0037 | 20.6.1.3 Roteamento, fallback e cascatas de modelos ↔ 25.2.3 Cascatas e roteamento de modelos | S2 | Roteamento e cascatas como operação de LLMs (20.x) versus como padrão arquitetural (25.x) |
