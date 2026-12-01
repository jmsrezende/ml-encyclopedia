# Relações e sobreposições

Índice 0.3 (candidato). As linhas de referência (↪) ficam só em `indice.md`.

## Relações

Relações de 7.2 declaradas no nó de origem; inversas são derivadas e não listadas. Relações no índice são declaradas ao nível da categoria mais adequada; o refinamento nó a nó ocorre na seção G das fichas.

| Origem | Nome da origem | Relação | Destino | Nome do destino |
|---|---|---|---|---|
| 1.1.4.5 | Decomposição em valores singulares (SVD) | PRE | 1.1.3 | Autovalores e autovetores |
| 1.1.4.7 | Aproximação de baixo posto (Eckart–Young) | PRE | 1.1.4.5 | Decomposição em valores singulares (SVD) |
| 1.2.2.3 | Matriz hessiana | PRE | 1.2.2.2 | Matriz jacobiana |
| 1.2.3.2 | Diferenciação automática no modo direto | PRE | 1.2.2.2 | Matriz jacobiana |
| 1.2.3.3 | Diferenciação automática no modo reverso | APLICA-SE-EM | 10.1.3 | Retropropagação |
| 1.2.3.3 | Diferenciação automática no modo reverso | IMPLEMENTADO-POR | 10.7.1 | PyTorch |
| 1.2.3.3 | Diferenciação automática no modo reverso | IMPLEMENTADO-POR | 10.7.2 | TensorFlow |
| 1.2.3.3 | Diferenciação automática no modo reverso | IMPLEMENTADO-POR | 10.7.3 | JAX |
| 1.2.3.3 | Diferenciação automática no modo reverso | PRE | 1.2.2.2 | Matriz jacobiana |
| 1.2.7 | Análise de Fourier e harmônica | APLICA-SE-EM | 15.1 | Sinais e sistemas |
| 1.3.1.3 | Condições KKT | PRE | 1.3.1.5 | Convexidade de conjuntos e funções |
| 1.3.2 | Otimização convexa | IMPLEMENTADO-POR | 1.3.11.1 | CVXPY |
| 1.3.2 | Otimização convexa | PRE | 1.3.1 | Fundamentos de otimização |
| 1.3.2 | Otimização convexa | PRE | 1.3.1.5 | Convexidade de conjuntos e funções |
| 1.3.2 | Otimização convexa | VER | 1.3.10 | Transporte ótimo |
| 1.3.3 | Otimização suave sem restrições | PRE | 1.2.2.1 | Derivadas parciais e gradiente |
| 1.3.3 | Otimização suave sem restrições | PRE | 1.2.2.3 | Matriz hessiana |
| 1.3.3.1 | Descida do gradiente | PRE | 1.2.2.1 | Derivadas parciais e gradiente |
| 1.3.4 | Otimização estocástica e em larga escala | DEP | 1.3.6 | Otimização não convexa |
| 1.3.4.1 | Descida do gradiente estocástica: teoria | APLICA-SE-EM | 10.2 | Treinamento de redes profundas |
| 1.3.4.1 | Descida do gradiente estocástica: teoria | IMPLEMENTADO-POR | 10.7.1 | PyTorch |
| 1.3.4.1 | Descida do gradiente estocástica: teoria | PRE | 1.3.3.1 | Descida do gradiente |
| 1.3.4.7 | Métodos adaptativos: teoria (AdaGrad, RMSProp, Adam) | APLICA-SE-EM | 10.2 | Treinamento de redes profundas |
| 1.3.4.7 | Métodos adaptativos: teoria (AdaGrad, RMSProp, Adam) | PRE | 1.3.4.1 | Descida do gradiente estocástica: teoria |
| 1.3.10 | Transporte ótimo | APLICA-SE-EM | 12.1 | Modelos generativos profundos |
| 1.3.10 | Transporte ótimo | PRE | 1.3.2 | Otimização convexa |
| 1.4 | Métodos numéricos e computação científica | IMPLEMENTADO-POR | 4.3.2.1 | NumPy |
| 1.4 | Métodos numéricos e computação científica | IMPLEMENTADO-POR | 4.3.2.2 | SciPy |
| 1.4.2 | Álgebra linear numérica | IMPLEMENTADO-POR | 1.4.7.1 | BLAS e LAPACK (especificações) |
| 1.5.4 | Teoria dos grafos | APLICA-SE-EM | 10.3.5 | Redes neurais em grafos |
| 1.5.4 | Teoria dos grafos | APLICA-SE-EM | 16.2.2 | Ciência de redes |
| 1.5.4.4 | Teoria espectral de grafos | PRE | 1.1.3 | Autovalores e autovetores |
| 1.7.2.3 | Análise topológica de dados (homologia persistente) | PRE | 1.7.1.3 | Geometria de informação (métrica de Fisher) |
| 1.8.4 | Teoria de controle | APLICA-SE-EM | 29.1.2 | Planejamento de movimento e navegação |
| 1.8.4.6 | Estimação de estado (filtro de Kalman) | APLICA-SE-EM | 29.1.3 | Localização e mapeamento |
| 1.9 | Teoria dos jogos e teoria da decisão | APLICA-SE-EM | 12.3.2 | Alinhamento por preferências |
| 1.9.1.3 | Jogos cooperativos e valor de Shapley | APLICA-SE-EM | 27.2 | Interpretabilidade e explicabilidade |
| 2.2.1 | Cadeias de Markov | APLICA-SE-EM | 2.4.2 | Monte Carlo via cadeias de Markov (MCMC) |
| 2.2.3 | Cálculo estocástico | APLICA-SE-EM | 12.1.4 | Modelos de difusão e baseados em escore |
| 2.2.3 | Cálculo estocástico | PRE | 1.2.5 | Teoria da medida e integração |
| 2.2.3 | Cálculo estocástico | PRE | 2.2.1 | Cadeias de Markov |
| 2.3.1.2 | Estimação por máxima verossimilhança | PRE | 2.1.2 | Distribuições de probabilidade |
| 2.3.3 | Inferência bayesiana | PRE | 2.1.1.3 | Teorema de Bayes |
| 2.3.3 | Inferência bayesiana | VER | 9.5.5 | Quantificação de incerteza em ML |
| 2.3.6 | Predição conformal e inferência livre de distribuição | APLICA-SE-EM | 9.5.5 | Quantificação de incerteza em ML |
| 2.4.1 | Simulação e métodos de Monte Carlo | APLICA-SE-EM | 2.4.2 | Monte Carlo via cadeias de Markov (MCMC) |
| 2.4.2 | Monte Carlo via cadeias de Markov (MCMC) | PRE | 2.2.1 | Cadeias de Markov |
| 2.4.2 | Monte Carlo via cadeias de Markov (MCMC) | PRE | 2.4.1 | Simulação e métodos de Monte Carlo |
| 2.4.3.1 | Algoritmo EM (esperança-maximização) | PRE | 2.3.1.2 | Estimação por máxima verossimilhança |
| 2.5.3.2 | Modelos lineares generalizados mistos | ESPECIALIZA | 2.5.2 | Modelos lineares generalizados |
| 2.5.9.1 | Teoria de resposta ao item (IRT) | APLICA-SE-EM | 19.3 | Avaliação de LLMs e sistemas generativos |
| 2.6.1 | Planejamento de experimentos (DoE) | APLICA-SE-EM | 19.4 | Experimentação online |
| 2.6.3 | Inferência causal | APLICA-SE-EM | 9.9 | Estimação causal com ML |
| 2.6.3.2 | Modelos causais estruturais e DAGs | DEP | 9.5.1 | Modelos gráficos probabilísticos |
| 2.7.1.2 | Divergência de Kullback–Leibler (entropia relativa) | APLICA-SE-EM | 2.7.1.4 | Entropia cruzada |
| 3.2.7.4 | Hash sensível à localidade (LSH) | VER | 17.3 | Índices e algoritmos de ANN |
| 4.1.2.7 | Programação probabilística | VER | 9.5.4 | Processos gaussianos e não paramétricos bayesianos |
| 5.4.1.5 | Infraestrutura como código | IMPLEMENTADO-POR | 24.4.2.1.1 | Terraform |
| 5.4.1.5 | Infraestrutura como código | IMPLEMENTADO-POR | 24.4.2.1.2 | OpenTofu |
| 5.6.2 | Testes para sistemas de ML | DEP | 19.1 | Fundamentos de avaliação |
| 6.2.4 | Bancos de dados distribuídos | PRE | 23.1 | Fundamentos de sistemas distribuídos |
| 6.3.1.1 | PostgreSQL | ALTERNATIVA-A | 6.3.1.5 | SQLite |
| 7.1 | Arquiteturas de dados | USA | 7.2.3.1 | Apache Spark |
| 7.1 | Arquiteturas de dados | USA | 7.2.3.3 | Apache Kafka |
| 7.2.3.1 | Apache Spark | ALTERNATIVA-A | 7.2.3.2 | Apache Flink |
| 7.3.1.1 | DAGs e dependências | IMPLEMENTADO-POR | 7.3.2.1 | Apache Airflow |
| 7.3.2.1 | Apache Airflow | ALTERNATIVA-A | 20.3.2.1 | Kubeflow e Kubeflow Pipelines |
| 7.6.2 | Dados para modelos de fundação | VER | 12.2.1 | Pré-treino de LLMs |
| 8.1 | Análise exploratória e preparação de dados | IMPLEMENTADO-POR | 4.3.2.3 | pandas |
| 9.2.3.1 | Dupla descida (double descent) | DEP | 10.6 | Teoria do aprendizado profundo |
| 9.3.2 | Máquinas de vetores de suporte | DEP | 9.3.3 | Métodos de kernel |
| 9.3.3 | Métodos de kernel | PRE | 1.2.6.3 | Espaços de Hilbert de núcleo reprodutor (RKHS) |
| 9.3.3.5 | Embeddings de médias em kernel e MMD | PRE | 1.2.6.3 | Espaços de Hilbert de núcleo reprodutor (RKHS) |
| 9.4.3 | Ensembles | DEP | 9.1.2 | Aprendizado estatístico |
| 9.4.3 | Ensembles | IMPLEMENTADO-POR | 9.4.4.1 | scikit-learn |
| 9.4.3.6 | Gradient boosting | IMPLEMENTADO-POR | 9.4.4.2 | XGBoost |
| 9.4.3.6 | Gradient boosting | IMPLEMENTADO-POR | 9.4.4.3 | LightGBM |
| 9.4.3.6 | Gradient boosting | IMPLEMENTADO-POR | 9.4.4.4 | CatBoost |
| 9.4.4.2 | XGBoost | ALTERNATIVA-A | 9.4.4.3 | LightGBM |
| 9.4.4.2 | XGBoost | ALTERNATIVA-A | 9.4.4.4 | CatBoost |
| 9.5.1 | Modelos gráficos probabilísticos | PRE | 2.1.1.3 | Teorema de Bayes |
| 9.5.2.2 | Modelos ocultos de Markov (HMM) | PRE | 2.2.1 | Cadeias de Markov |
| 9.5.2.2 | Modelos ocultos de Markov (HMM) | PRE | 2.4.3.1 | Algoritmo EM (esperança-maximização) |
| 9.5.3 | Inferência variacional | IMPLEMENTADO-POR | 10.7.1 | PyTorch |
| 9.5.3 | Inferência variacional | PRE | 2.1.1.3 | Teorema de Bayes |
| 9.5.3 | Inferência variacional | PRE | 2.7.1.2 | Divergência de Kullback–Leibler (entropia relativa) |
| 9.5.4 | Processos gaussianos e não paramétricos bayesianos | DEP | 1.2.6.3 | Espaços de Hilbert de núcleo reprodutor (RKHS) |
| 9.5.5 | Quantificação de incerteza em ML | DEP | 2.3.6 | Predição conformal e inferência livre de distribuição |
| 9.6.2.1 | Análise de componentes principais (PCA) | PRE | 1.1.3 | Autovalores e autovetores |
| 9.6.2.1 | Análise de componentes principais (PCA) | PRE | 1.1.4.5 | Decomposição em valores singulares (SVD) |
| 9.7.2 | Ajuste de hiperparâmetros e AutoML | IMPLEMENTADO-POR | 9.7.4.1 | Optuna |
| 9.7.2.2 | Otimização bayesiana | DEP | 9.5.4 | Processos gaussianos e não paramétricos bayesianos |
| 9.9 | Estimação causal com ML | PRE | 2.6.3 | Inferência causal |
| 9.9 | Estimação causal com ML | VER | 2.6.3.7 | Efeitos heterogêneos e uplift |
| 10.1.3 | Retropropagação | IMPLEMENTADO-POR | 10.7.1 | PyTorch |
| 10.1.3 | Retropropagação | PRE | 1.2.3.3 | Diferenciação automática no modo reverso |
| 10.2 | Treinamento de redes profundas | DEP | 1.3.3 | Otimização suave sem restrições |
| 10.2 | Treinamento de redes profundas | USA | 10.7.1 | PyTorch |
| 10.2 | Treinamento de redes profundas | USA | 10.7.3 | JAX |
| 10.2.1.7 | Adam e AdamW | PRE | 1.3.4.7 | Métodos adaptativos: teoria (AdaGrad, RMSProp, Adam) |
| 10.3.3 | Transformers | IMPLEMENTADO-POR | 12.6.1 | Hugging Face Transformers |
| 10.3.3 | Transformers | PRE | 10.1.1 | Perceptron, MLPs e funções de ativação |
| 10.3.3 | Transformers | PRE | 10.1.3.4 | Normalização (BatchNorm, LayerNorm, RMSNorm, GroupNorm) |
| 10.3.4 | Modelos de espaço de estados e alternativas à atenção | APLICA-SE-EM | 15.1 | Sinais e sistemas |
| 10.3.5 | Redes neurais em grafos | DEP | 1.5.4.4 | Teoria espectral de grafos |
| 10.3.5 | Redes neurais em grafos | PRE | 1.5.4 | Teoria dos grafos |
| 10.3.5 | Redes neurais em grafos | VER | 16.2 | Aprendizado em grafos e redes |
| 10.3.6 | Mistura de especialistas (MoE) | PRE | 10.3.3 | Transformers |
| 10.4.2 | Aprendizado auto-supervisionado | DEP | 10.4.3 | Embeddings e aprendizado de métricas |
| 10.4.3 | Embeddings e aprendizado de métricas | DEP | 2.7.1.2 | Divergência de Kullback–Leibler (entropia relativa) |
| 10.5 | Aprendizado profundo geométrico | DEP | 1.6.1 | Grupos e simetria |
| 10.5 | Aprendizado profundo geométrico | DEP | 1.6.1.3 | Teoria de representações |
| 10.6 | Teoria do aprendizado profundo | DEP | 9.2 | Teoria da aprendizagem |
| 10.6.4 | Leis de escala e fenômenos emergentes | PRE | 10.3.3 | Transformers |
| 10.7.1 | PyTorch | ALTERNATIVA-A | 10.7.2 | TensorFlow |
| 10.7.1 | PyTorch | ALTERNATIVA-A | 10.7.3 | JAX |
| 11.1 | Processos de decisão de Markov | APLICA-SE-EM | 12.3.2 | Alinhamento por preferências |
| 11.1 | Processos de decisão de Markov | PRE | 2.2.1 | Cadeias de Markov |
| 11.3 | DQN e extensões | PRE | 11.1 | Processos de decisão de Markov |
| 11.4 | Gradiente de política e atores-críticos | PRE | 11.1 | Processos de decisão de Markov |
| 11.5 | Bandits e exploração | APLICA-SE-EM | 17.5 | Sistemas de recomendação |
| 11.5 | Bandits e exploração | PRE | 1.3.4.4 | Otimização online e arrependimento (regret) |
| 11.6.3 | Dreamer e modelos de mundo latentes | DEP | 12.1.2 | Autoencoders variacionais e flows |
| 11.6.4 | Busca em árvore de Monte Carlo (MCTS) | PRE | 11.1 | Processos de decisão de Markov |
| 11.7 | Aprendizado offline | PRE | 11.1 | Processos de decisão de Markov |
| 12.1.2 | Autoencoders variacionais e flows | PRE | 9.5.3 | Inferência variacional |
| 12.1.4 | Modelos de difusão e baseados em escore | PRE | 2.2.3 | Cálculo estocástico |
| 12.2 | Modelos de linguagem de grande escala (LLMs) | PRE | 10.3.3 | Transformers |
| 12.2 | Modelos de linguagem de grande escala (LLMs) | PRE | 13.2.1 | Tokenização e normalização |
| 12.2 | Modelos de linguagem de grande escala (LLMs) | USA | 12.6.1 | Hugging Face Transformers |
| 12.2.1 | Pré-treino de LLMs | PRE | 10.3.3 | Transformers |
| 12.2.1 | Pré-treino de LLMs | USA | 21.1.4.2 | Megatron-LM |
| 12.3 | Pós-treino e alinhamento de modelos | PRE | 12.2.1 | Pré-treino de LLMs |
| 12.3 | Pós-treino e alinhamento de modelos | USA | 12.6.3 | Hugging Face PEFT |
| 12.3 | Pós-treino e alinhamento de modelos | VER | 11.8.4 | RL baseado em preferências e modelos de recompensa |
| 12.3.2 | Alinhamento por preferências | PRE | 11.4 | Gradiente de política e atores-críticos |
| 12.3.2 | Alinhamento por preferências | PRE | 11.8.4 | RL baseado em preferências e modelos de recompensa |
| 12.3.2.3 | Otimização por recompensas verificáveis (RLVR, GRPO) | PRE | 11.4.4 | PPO |
| 12.3.3 | Ajuste fino eficiente em parâmetros | IMPLEMENTADO-POR | 12.6.3 | Hugging Face PEFT |
| 12.3.3 | Ajuste fino eficiente em parâmetros | PRE | 10.3.3 | Transformers |
| 13.4 | Tarefas de NLP | PRE | 13.2.1 | Tokenização e normalização |
| 14.1 | Fundamentos de imagem e geometria | USA | 14.5.1 | OpenCV |
| 14.3.1.1 | Campos de radiância neurais (NeRF) | PRE | 14.1.2 | Geometria multi-vista |
| 15.1 | Sinais e sistemas | PRE | 1.2.7 | Análise de Fourier e harmônica |
| 15.3 | Reconhecimento e síntese de fala | USA | 15.4.5 | FFmpeg |
| 15.3.1 | Reconhecimento automático de fala (ASR) | PRE | 15.1 | Sinais e sistemas |
| 16.1 | Séries temporais e previsão com ML | PRE | 2.5.5 | Séries temporais: abordagem estatística |
| 17.1.1.2 | BM25 e modelos probabilísticos | IMPLEMENTADO-POR | 6.3.2.5 | Elasticsearch e OpenSearch |
| 17.2 | Recuperação neural e densa | PRE | 10.4.3 | Embeddings e aprendizado de métricas |
| 17.3 | Índices e algoritmos de ANN | IMPLEMENTADO-POR | 6.3.4.1 | pgvector |
| 17.3 | Índices e algoritmos de ANN | IMPLEMENTADO-POR | 6.3.4.7 | FAISS (biblioteca) |
| 17.3 | Índices e algoritmos de ANN | PRE | 3.2.3 | Estruturas de dados avançadas |
| 17.3 | Índices e algoritmos de ANN | VER | 3.2.7.4 | Hash sensível à localidade (LSH) |
| 17.3.1 | Grafos navegáveis (HNSW) | IMPLEMENTADO-POR | 6.3.4.7 | FAISS (biblioteca) |
| 17.4 | Métodos de ranking | PRE | 17.1.1.2 | BM25 e modelos probabilísticos |
| 17.5 | Sistemas de recomendação | PRE | 10.4.3 | Embeddings e aprendizado de métricas |
| 18.1.2 | Engenharia de contexto | VER | 18.2 | Geração aumentada por recuperação (RAG) |
| 18.2 | Geração aumentada por recuperação (RAG) | IMPLEMENTADO-POR | 18.6.1 | LangChain |
| 18.2 | Geração aumentada por recuperação (RAG) | PRE | 10.4.3 | Embeddings e aprendizado de métricas |
| 18.2 | Geração aumentada por recuperação (RAG) | PRE | 17.3 | Índices e algoritmos de ANN |
| 18.2 | Geração aumentada por recuperação (RAG) | USA | 6.3.4.1 | pgvector |
| 18.3.1 | Uso de ferramentas | IMPLEMENTADO-POR | 18.3.2.1 | Model Context Protocol (MCP) |
| 18.3.1 | Uso de ferramentas | PRE | 12.2 | Modelos de linguagem de grande escala (LLMs) |
| 18.4 | Agentes baseados em LLMs | IMPLEMENTADO-POR | 18.6.1 | LangChain |
| 18.4 | Agentes baseados em LLMs | PRE | 12.2 | Modelos de linguagem de grande escala (LLMs) |
| 18.4 | Agentes baseados em LLMs | PRE | 18.3.1 | Uso de ferramentas |
| 19.1 | Fundamentos de avaliação | DEP | 2.3.2.10 | Bootstrap e jackknife |
| 19.3 | Avaliação de LLMs e sistemas generativos | VER | 26.2.2.1 | Red teaming de modelos e de agentes |
| 19.4 | Experimentação online | VER | 2.6.1 | Planejamento de experimentos (DoE) |
| 20.1 | Ciclo de vida de ML | USA | 20.2.2.1 | MLflow |
| 20.2 | Rastreamento e gestão de artefatos | PRE | 20.1 | Ciclo de vida de ML |
| 20.2.1.1 | Rastreamento de experimentos | IMPLEMENTADO-POR | 20.2.2.1 | MLflow |
| 20.2.1.1 | Rastreamento de experimentos | IMPLEMENTADO-POR | 20.2.2.2 | Weights & Biases |
| 20.4 | Serving e implantação de modelos | PRE | 20.1 | Ciclo de vida de ML |
| 20.5 | Monitoramento e manutenção | IMPLEMENTADO-POR | 24.6.1 | Prometheus |
| 20.5 | Monitoramento e manutenção | PRE | 20.4 | Serving e implantação de modelos |
| 20.5.1.6 | Drift de dados e de conceito | PRE | 2.1.2 | Distribuições de probabilidade |
| 20.6 | LLMOps | PRE | 20.4 | Serving e implantação de modelos |
| 21.1 | Treinamento distribuído | PRE | 10.1.3 | Retropropagação |
| 21.1.1.7 | FSDP e ZeRO | IMPLEMENTADO-POR | 21.1.4.1 | DeepSpeed |
| 21.1.2.1 | Comunicação coletiva (all-reduce, all-gather) | IMPLEMENTADO-POR | 21.1.4.8 | NCCL |
| 21.2.1 | Quantização | PRE | 1.4.1.4 | Formatos numéricos de baixa precisão (FP16, BF16, FP8, FP4, INT8, microscaling) |
| 21.4 | Inferência de LLMs | PRE | 10.3.3 | Transformers |
| 21.4.1.2 | Batching contínuo | IMPLEMENTADO-POR | 21.4.3.1 | vLLM |
| 21.4.1.2 | Batching contínuo | PRE | 21.4.1.9 | KV cache e PagedAttention |
| 21.4.1.9 | KV cache e PagedAttention | IMPLEMENTADO-POR | 21.4.3.1 | vLLM |
| 21.4.1.9 | KV cache e PagedAttention | PRE | 10.3.3 | Transformers |
| 21.4.3.1 | vLLM | ALTERNATIVA-A | 21.4.3.4 | llama.cpp |
| 22.1 | Arquitetura de aceleradores | USA | 22.4.2.1 | CUDA Toolkit |
| 23.3 | Sistemas em larga escala | PRE | 23.1 | Fundamentos de sistemas distribuídos |
| 24.3 | Orquestração com Kubernetes | PRE | 24.2 | Contêineres e virtualização |
| 26.3.1 | Privacidade diferencial | PRE | 2.3.1.2 | Estimação por máxima verossimilhança |
| 26.3.2.1 | Aprendizado federado | IMPLEMENTADO-POR | 26.3.4.4 | Flower |
| 26.3.2.1 | Aprendizado federado | PRE | 26.3.1 | Privacidade diferencial |
| 26.3.3.3 | Desaprendizado de máquina (machine unlearning) | PRE | 26.1.3.5 | Inferência de pertinência (membership inference) |
| 27.2 | Interpretabilidade e explicabilidade | PRE | 1.2.2.1 | Derivadas parciais e gradiente |
| 27.3 | Justiça e viés | PRE | 19.2 | Métricas |
| 27.4 | Segurança de IA e alinhamento técnico | VER | 26.2.2.1 | Red teaming de modelos e de agentes |
| 29.1.2 | Planejamento de movimento e navegação | PRE | 1.8.4 | Teoria de controle |
| 29.1.2 | Planejamento de movimento e navegação | VER | 11.6.4 | Busca em árvore de Monte Carlo (MCTS) |
| 29.1.3 | Localização e mapeamento | IMPLEMENTADO-POR | 29.4.1 | ROS 2 |
| 29.2.3 | Sim-to-real e randomização de domínio | PRE | 11.12 | Engenharia e ferramentas de RL |
| 29.2.3 | Sim-to-real e randomização de domínio | VER | 11.6.3 | Dreamer e modelos de mundo latentes |
| 29.2.7 | Modelos visão-linguagem-ação (VLA) | ESPECIALIZA | 12.4.1 | Modelos visão-linguagem |
| 30.1.1.1 | Imagens médicas e radiologia assistida por IA | APLICA-SE-EM | 14.2 | Tarefas de visão computacional |
| 30.1.1.2 | PLN clínico e prontuários eletrônicos | APLICA-SE-EM | 13.4 | Tarefas de NLP |
| 30.1.1.4 | Saúde digital, dispositivos vestíveis e monitoramento | APLICA-SE-EM | 16.5 | Sensores e IoT |
| 30.1.1.6 | Regulação de dispositivos médicos com IA (SaMD) | APLICA-SE-EM | 27.6.1 | Regulação |
| 30.1.1.7 | Privacidade e ética em dados de saúde | APLICA-SE-EM | 26.3 | Privacidade em ML |
| 30.1.1.7 | Privacidade e ética em dados de saúde | APLICA-SE-EM | 27.5.1 | Ética aplicada à IA |
| 30.1.2.1.2 | Modelos de linguagem de proteínas | APLICA-SE-EM | 13.3.2 | Modelos de linguagem neurais |
| 30.1.2.4 | Biologia sintética e desenho de proteínas | APLICA-SE-EM | 12.1 | Modelos generativos profundos |
| 30.2.1 | Aprendizado de máquina científico | PRE | 1.3.3 | Otimização suave sem restrições |
| 30.2.1.1 | Redes neurais informadas pela física (PINNs) | PRE | 1.2.2.1 | Derivadas parciais e gradiente |
| 30.2.2.1 | Clima, previsão do tempo e geociências | APLICA-SE-EM | 16.4 | Dados geoespaciais |
| 30.2.2.3 | Materiais e potenciais interatômicos aprendidos | APLICA-SE-EM | 30.2.1 | Aprendizado de máquina científico |
| 30.2.2.4 | Dinâmica de fluidos computacional com ML | APLICA-SE-EM | 30.2.1 | Aprendizado de máquina científico |
| 30.2.2.6 | Manufatura e manutenção preditiva | APLICA-SE-EM | 14.2.4 | Inspeção visual e anomalias |
| 30.2.2.6 | Manufatura e manutenção preditiva | APLICA-SE-EM | 16.5.2 | Dados de eventos e telemetria |
| 30.2.2.7 | Projeto de engenharia assistido por ML | APLICA-SE-EM | 30.2.1.3 | Modelos substitutos e emuladores |
| 30.3.2.1 | Detecção de fraude | APLICA-SE-EM | 9.6.3 | Detecção de anomalias e novidades |
| 30.3.2.2 | Prevenção à lavagem de dinheiro | APLICA-SE-EM | 9.6.3 | Detecção de anomalias e novidades |
| 30.3.3 | Trading algorítmico e finanças quantitativas | APLICA-SE-EM | 16.1 | Séries temporais e previsão com ML |
| 30.3.5 | Econometria com ML | APLICA-SE-EM | 9.9 | Estimação causal com ML |
| 30.3.6 | Explicabilidade regulatória em finanças | APLICA-SE-EM | 27.2 | Interpretabilidade e explicabilidade |
| 30.4.3 | Previsão de demanda e cadeia de suprimentos | APLICA-SE-EM | 16.1 | Séries temporais e previsão com ML |
| 30.4.4 | Marketing, CRM e propensão | APLICA-SE-EM | 9.9.4 | Uplift modeling com ML |
| 30.4.5 | Atendimento ao cliente e contact centers | APLICA-SE-EM | 18.5.1 | Assistentes conversacionais e copilotos |
| 30.4.6 | Agricultura de precisão | APLICA-SE-EM | 16.4.2 | ML geoespacial |
| 30.4.9 | RH e recrutamento com atenção a justiça | APLICA-SE-EM | 27.3 | Justiça e viés |
| 30.5.8 | Arte, criatividade e IA criativa | APLICA-SE-EM | 12.5 | Geração de imagem, vídeo, áudio e 3D |
| 34.4.1.1 | Solvers SAT (DPLL, CDCL) | PRE | 1.5 | Matemática discreta, lógica e combinatória |
| 34.4.1.2 | Teorias módulo satisfatibilidade (SMT) | PRE | 34.4.1.1 | Solvers SAT (DPLL, CDCL) |
| 34.6 | Integração neural-simbólica | PRE | 34.3 | Representação |

## Sobreposições legítimas (7.4)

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
