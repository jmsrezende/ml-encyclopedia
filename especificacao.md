# ML Engineering Encyclopedia — Especificação Mestra

| Campo | Valor |
|---|---|
| Projeto | ML Engineering Encyclopedia |
| Documento | Especificação Mestra (a "constituição" do projeto) |
| Versão da especificação | **2.0.0** (MAJOR; DEC-0028). A v1.0.0 e a emenda 1.1.0 (DEC-0019) foram aprovadas pelo responsável. |
| Data de emissão | 2026-11-06 (v1.0.0) · 2026-11-09 (v1.1.0) · 2026-12-01 (v2.0.0) |
| Estado | v2.0.0 incorpora a DEC-0028 (aprovada pelo responsável) |
| Idioma de trabalho | Português do Brasil, com termos técnicos em inglês quando este for o termo dominante |
| Arquivo | `especificacao.md` |
| Origem | Documento de continuidade `ML_Engineering_Encyclopedia_Historico.md` e prompt da Parte 1 |
| Índice mestre | Não construído. Pertence à Parte 2. |

---

## Sumário

0. Convenções, precedência e escopo deste documento
1. Objetivo, escopo e critério de completude
2. Princípios do projeto
3. Estrutura hierárquica e nomenclatura
4. Identificação e numeração
5. Classificação dos conhecimentos
6. Catalogação de tecnologias
7. Lar canônico, relações e prevenção de duplicações
8. Fundamentos, complementos e especializações
9. Modelo padronizado de desenvolvimento
10. Controle de progresso
11. Fontes, verificação e atualização
12. Auditorias
13. Critérios mínimos de qualidade
14. Checkpoints e continuidade
15. Registros e artefatos do projeto
16. Operação: fluxos, comandos e regras de sessão
17. Riscos de escala e mitigações
18. Governança da especificação e decisões iniciais
- Anexo A — Dicionário de códigos e validadores
- Anexo B — Glossário da especificação
- Anexo C — Modelos de registro

---

## 0. Convenções, precedência e escopo deste documento

### 0.1. Linguagem normativa

| Termo | Significado |
|---|---|
| **DEVE** / **NÃO DEVE** | Regra obrigatória. Violá-la é um defeito. |
| **DEVERIA** / **NÃO DEVERIA** | Recomendação forte. O desvio exige justificativa registrada. |
| **PODE** | Faculdade. Nenhuma justificativa é necessária. |

### 0.2. Precedência

Em caso de conflito, vale a seguinte ordem:

1. Decisão formal do responsável pelo projeto, registrada como `DEC-xxxx` (ver 18).
2. Esta especificação, na versão vigente.
3. O índice mestre aprovado.
4. Fichas de tópicos, registros e checkpoints.
5. O documento histórico (`..._Historico.md`), que tem valor de contexto e não normativo.

Uma regra mais específica prevalece sobre uma mais geral dentro do mesmo nível de precedência.

### 0.3. O que esta especificação governa

Ela define **como** a enciclopédia é construída, classificada, auditada, mantida e continuada entre sessões e entre diferentes LLMs. Ela **não** define o conteúdo da enciclopédia: não enumera as grandes áreas, não contém o índice, não desenvolve disciplinas e não propõe trilhas, cronogramas ou prioridades de estudo.

### 0.4. Exemplos

Todo exemplo com IDs ou nomes de tópicos é **ilustrativo**. Ele não faz parte do índice e não cria, reserva nem sugere nenhum ID real.

### 0.5. Responsáveis e papéis

| Papel | Descrição |
|---|---|
| **Responsável pelo projeto** | A pessoa que detém a autoridade de aprovação formal (hoje, o usuário do projeto). |
| **Autor** | A sessão de LLM (ou pessoa) que desenvolve o conteúdo. |
| **Auditor** | A sessão de LLM (ou pessoa) que executa uma auditoria. O ideal é que seja uma sessão distinta da do autor (ver 12.1). |
| **Guardião do índice** | O artefato (e a sessão que o edita) que detém a autoridade exclusiva sobre a criação de IDs (ver 4.9). |

---

## 1. Objetivo, escopo e critério de completude

### 1.1. Objetivo

Construir uma enciclopédia que cubra, de maneira sistemática e profundamente abrangente, o universo de conhecimentos relevantes para a formação e a evolução de um profissional de Machine Learning Engineering. O alcance vai dos fundamentos elementares à fronteira da pesquisa científica. A enciclopédia deve funcionar como referência de longo prazo, capaz de acompanhar toda a evolução profissional e intelectual de um ML Engineer.

### 1.2. Escopo incluído

O escopo inclui, sem se limitar a:

- conhecimentos acadêmicos, matemáticos, científicos, computacionais, industriais, tecnológicos e interdisciplinares;
- fundamentos teóricos e aplicações práticas;
- tecnologias consolidadas, emergentes, experimentais e legadas;
- competências humanas e profissionais;
- conhecimentos que distinguem profissionais excepcionais de profissionais apenas competentes.

### 1.3. Não são critérios de limitação do escopo

Os itens abaixo **NÃO DEVEM** ser usados para excluir um conhecimento:

- ele não aparece em vagas de emprego;
- ele não é popular hoje;
- ele não é necessário para o primeiro emprego;
- ele pertence a uma empresa ou a um ecossistema específico (isso afeta a classificação, não a inclusão);
- ele é tradicional em cursos de graduação, ou não é;
- ele é pouco usado no cotidiano da indústria.

### 1.4. Critérios de inclusão e exclusão de tópicos

Um conhecimento **entra** na enciclopédia se satisfizer **ao menos um** dos critérios abaixo:

| Código | Critério de inclusão |
|---|---|
| C1 | É necessário para entender, construir, operar, avaliar ou governar sistemas de Machine Learning. |
| C2 | É pré-requisito de outro tópico incluído. |
| C3 | Fornece o fundamento teórico de uma técnica ou tecnologia incluída. |
| C4 | É uma tecnologia em uso real (atual ou legada) ou representa um paradigma tecnológico. |
| C5 | É uma técnica, um resultado ou uma questão de fronteira com impacto potencial. |
| C6 | É uma competência humana ou profissional que afeta a qualidade ou o impacto do trabalho. |
| C7 | É um conhecimento interdisciplinar que condiciona decisões em projetos de ML. |

Um conhecimento **não entra** se incorrer em algum dos critérios abaixo:

| Código | Critério de exclusão |
|---|---|
| E1 | Não tem relação demonstrável com nenhum critério C1 a C7. |
| E2 | Sua existência ou natureza não é verificável (ver 11). É proibido incluir ferramentas, APIs, bibliotecas, conceitos ou referências inventados. |
| E3 | É duplicata de um tópico existente (ver 7). |
| E4 | É material puramente promocional, sem conteúdo técnico verificável. |

Na dúvida entre incluir e excluir, **inclui-se** o tópico, com a marca `[?]` (ver 11.2) e um registro de lacuna ou de decisão pendente.

### 1.5. Critério de abrangência e completude

A completude é **operacional e mensurável**. Ela não é uma promessa de abarcar "absolutamente tudo". Ela é definida contra um **Universo de Referência (UR)**.

**Universo de Referência (UR).** É o conjunto de fontes externas usadas para aferir cobertura de cada área. Ele deve combinar, **por área**, fontes de naturezas distintas:

1. programas e ementas de cursos reconhecidos;
2. índices de livros-texto e handbooks de referência;
3. taxonomias de conferências e periódicos;
4. documentação oficial de ecossistemas e plataformas;
5. padrões e especificações;
6. surveys e artigos de revisão;
7. descrições de funções e perfis profissionais (usadas como **contribuição**, nunca como limite).

**Definição de completude de uma área.** Uma área é completa em uma versão do índice quando:

- todo item **nuclear** do UR aplicável está mapeado a um nó ou excluído com justificativa registrada;
- a cobertura total do UR é de pelo menos 95% (ver 12.2);
- as lacunas remanescentes estão registradas como `LAC-xxxx`, com severidade e plano.

Essa definição é verificada pela auditoria de completude disciplinar (12.2).

### 1.6. O que a enciclopédia não é

- Ela **não é** uma trilha de aprendizagem, um cronograma ou uma lista de prioridades individuais.
- Ela **não é** uma cópia de documentações oficiais. Ela diz o que precisa ser conhecido, por que importa e onde aprender mais.
- Artefatos **derivados** (matriz de competências, roadmaps, currículos) poderão ser construídos depois, a partir da enciclopédia. Eles **não fazem parte** dela e dependem de decisão posterior.

---

## 2. Princípios do projeto

Os doze princípios abaixo são vinculantes. A coluna "Como se verifica" aponta o mecanismo que torna cada princípio auditável.

| # | Princípio | Consequência operacional | Como se verifica |
|---|---|---|---|
| 1 | Abrangência acima de simplificação excessiva | Em caso de dúvida, incluir e marcar. Nenhum agrupamento genérico esconde conceitos distintos. | 12.2 |
| 2 | Profundidade sem limites artificiais | Subdivide-se até o tópico atômico (3.3). Nenhum limite máximo de nível é imposto. | 12.3 |
| 3 | Precisão técnica e terminológica | Cada termo tem nome canônico, aliases e desambiguação. Afirmações verificáveis têm estatuto epistêmico (11.2). | 11, 12.4 |
| 4 | Organização hierárquica consistente | IDs, nomenclatura e tipos de nó seguem as regras de 3 e 4. | 12.3 |
| 5 | Rastreabilidade de todos os conhecimentos | Todo tópico tem ID, lar, classificação, fontes, data de verificação (quando aplicável) e histórico. | 12.3 |
| 6 | Prevenção de duplicações | Um lar canônico por conhecimento. Sobreposições só se forem legítimas e registradas. | 12.3 |
| 7 | Inclusão de conhecimentos acadêmicos e industriais | Importância baixa nunca é motivo de exclusão (8.2). | 12.2 |
| 8 | Atualização tecnológica contínua | Toda tecnologia tem maturidade, volatilidade e data de verificação. | 12.4 |
| 9 | Separação entre conceitos, aplicações e ferramentas | Tipos de nó distintos (3.2). Tecnologias ficam em nós próprios, ligadas por relação. | 12.3 |
| 10 | Continuidade entre sessões e diferentes LLMs | Estado externalizado em registros e checkpoints (14, 15). Nada depende de memória interna. | 12.5 |
| 11 | Expansão incremental e auditável | Unidade de trabalho pequena, com checkpoint ao fim (16.2). | 12 |
| 12 | Preservação do histórico de decisões | Decisões, mudanças e IDs retirados são registrados e nunca apagados. | 4.6, 18 |

---

## 3. Estrutura hierárquica e nomenclatura

### 3.1. Níveis de referência

Os níveis abaixo são **referência**, não limite. A profundidade é determinada pela complexidade natural do assunto.

| Nível | Papel de referência | Exemplo genérico de natureza do nó |
|---|---|---|
| 1 | Grande área de conhecimento | Organizador |
| 2 | Disciplina ou subárea | Organizador |
| 3 | Categoria específica | Organizador ou conceito |
| 4 | Conceito, competência ou família de conhecimentos | Conceito, competência |
| 5 | Técnica, método, algoritmo ou propriedade | Método |
| 6 | Implementação, ferramenta, biblioteca, framework ou tecnologia | Tecnologia |
| 7 em diante | Variantes, especializações, aplicações e subconceitos | Qualquer tipo |

**Alvo mínimo para o índice mestre.** O índice mestre (Parte 2) **DEVERIA** cobrir os níveis 1, 2 e 3 sempre que aplicável, para permitir avaliar a cobertura antes da expansão (decisão `DEC-0005`). Esse alvo é um **piso**, não um teto. Os níveis mais profundos são criados durante o desenvolvimento, com as regras de 4.5.

O nível de um nó coincide com a quantidade de segmentos do seu ID (ver 4.1), e não com o seu "papel de referência". Um nó de nível 2 pode ser, por exemplo, uma tecnologia, se isso refletir a realidade. O **tipo do nó** (3.2) é o atributo que carrega o significado, e o nível apenas descreve a posição.

### 3.2. Tipos de nó

Todo nó tem **exatamente um** tipo. O tipo determina quais seções da ficha são exigidas (9.3) e viabiliza o princípio 9.

| Código | Tipo | Descrição | Pode ter filhos? |
|---|---|---|---|
| `ORG` | Organizador | Agrupa nós por afinidade. Não carrega conteúdo próprio além de um mapa de filhos e uma introdução. | Sim |
| `CNC` | Conceito | Ideia, teoria, propriedade, resultado ou princípio. | Sim |
| `MTD` | Método | Técnica, algoritmo, procedimento ou método formal. | Sim |
| `TCN` | Tecnologia | Ferramenta, linguagem, biblioteca, framework, API, plataforma, protocolo, padrão ou hardware (ver 6). | Sim (componentes relevantes) |
| `CSU` | Caso de uso / Aplicação | Aplicação em contexto, problema real ou cenário industrial ou científico. | Sim |
| `CMT` | Competência | Habilidade prática, profissional ou humana, avaliável por desempenho. | Sim |

Regras:

1. Um tópico que mistura tipos **DEVE** ser dividido. Por exemplo, "o algoritmo X e a biblioteca Y que o implementa" são dois nós (`MTD` e `TCN`), ligados por `IMPLEMENTADO-POR`.
2. Um nó `ORG` **NÃO DEVE** receber classificação de importância ou de domínio própria. Esses atributos são **derivados** dos filhos (5.5).
3. Um nó `ORG` **NÃO DEVE** ser usado como "gaveta" (ver 7.8).

### 3.3. Tópico atômico e critério de parada

**Tópico atômico** é um nó que satisfaz **todos** os critérios:

1. Trata de **uma única ideia, técnica, tecnologia, aplicação ou competência**, que pode ser definida em uma frase.
2. Pode ser **avaliado** de forma independente (existe ao menos uma pergunta de domínio válida só para ele; ver 9, seção J).
3. Pode ser **aprendido ou citado** como unidade, com fontes próprias.
4. Subdividi-lo produziria filhos que não podem ser definidos ou avaliados separadamente (apenas "capítulos" do mesmo conteúdo).

**Regra de subdivisão.** Subdivide-se um nó quando:

- ele cobre ideias distintas avaliáveis separadamente;
- seus filhos teriam níveis de domínio ou importâncias distintos;
- seus filhos teriam lares, tecnologias ou aplicações distintos;
- a ficha ficaria longa demais para ser auditada como unidade.

**Regra de parada.** Para-se de subdividir quando o nó satisfaz o critério de tópico atômico. Isso é a única justificativa válida para parar. **Limites de espaço, tokens ou tempo NÃO são justificativa** (ver 13.4).

**Heurística de largura.** Entre 3 e 15 filhos por nó é a faixa usual. Um nó com mais de 20 filhos **DEVERIA** ser revisto para agrupamento intermediário. Um nó com apenas 1 filho **DEVERIA** ser fundido ao filho, salvo se a existência isolada tiver justificativa registrada.

### 3.4. Padrão de nomenclatura

| Regra | Descrição |
|---|---|
| N1. Nome canônico | Cada tópico tem **um** nome canônico, na forma mais usada na literatura técnica. |
| N2. Idioma | Nome em português, seguido do termo original em inglês entre parênteses quando o inglês é o termo dominante. Ex.: `Retropropagação (Backpropagation)`. Se o termo em inglês for o único em uso na prática, usa-se somente ele. |
| N3. Tecnologias | Nome oficial exato do produto ou projeto (grafia e capitalização), sem tradução. |
| N4. Forma | Substantivo ou sintagma nominal. Sem verbos de ação ("Aprender X") e sem adjetivos de valor ("Principais", "Essenciais"). |
| N5. Caixa | Primeira letra maiúscula, demais minúsculas, exceto siglas e nomes próprios. |
| N6. Siglas | A sigla vem entre parênteses após a forma por extenso, na primeira ocorrência: `Análise de Componentes Principais (PCA)`. |
| N7. Sem numeração no nome | O ID é um campo separado. O nome não carrega números de ordem nem de nível. |
| N8. Sem versão no nome | A versão de uma tecnologia vai no campo próprio da ficha. Exceção: quando versões são produtos distintos e conceitualmente diferentes (registrar na ficha o motivo). |
| N9. Desambiguação | Homônimos recebem qualificador entre colchetes, `Normalização [estatística]`, e entrada no glossário de desambiguação (7.6). |
| N10. Nomes proibidos | `Outros`, `Diversos`, `Miscelânea`, `Geral`, `Etc.`, `Tópicos avançados` (sem qualificador), `Pendente`. |
| N11. Unicidade de nome | Dois nós **não DEVEM** ter o mesmo nome e o mesmo pai. Dois nós de pais diferentes com o mesmo nome exigem desambiguação (N9) e verificação de duplicação (7.5). |
| N12. Estabilidade | Renomear não altera o ID. Todo renome registra o nome anterior em `aliases` e no histórico. |

### 3.5. Granularidade e separação entre conceito e tecnologia

Os critérios abaixo operacionalizam o princípio 9.

1. A teoria e o método vivem em nós `CNC` e `MTD`. Quem os implementa vive em nós `TCN`.
2. Um nó `TCN` **NÃO DEVE** reexplicar a teoria. Ele a referencia (`IMPLEMENTA` → `MTD` ou `CNC`, ver 7.2) e trata apenas do que é específico do produto: papel, modelo de uso, limites, alternativas, maturidade.
3. Aplicações em contexto (`CSU`) **NÃO DEVEM** redefinir o conceito. Elas descrevem o que o contexto acrescenta (7.3).

---

## 4. Identificação e numeração

### 4.1. Formato do ID

O ID é uma sequência de inteiros positivos separados por ponto.

| Elemento | Regra |
|---|---|
| Grande área (nível 1) | `N.0`, onde `N ≥ 1`. Exemplo: `1.0`. |
| Demais níveis | `N.a`, `N.a.b`, `N.a.b.c`, ... com cada segmento ≥ 1. Exemplo: `1.1`, `1.1.3`. |
| Nível do nó | Número de segmentos do ID, com `N.0` contado como nível 1. `1.1` é nível 2, `1.1.3` é nível 3. |
| Pai | Remove-se o último segmento. O pai de `1.1.3` é `1.1`. O pai de `1.1` é `1.0`. |
| Segmentos | Sem zeros à esquerda e **sem limite superior** (`1.12.103` é válido). O ID não é um número decimal. |
| Ordenação | Comparação segmento a segmento, de forma numérica. `1.2` precede `1.10`. |
| Sufixo `.0` | Aparece **somente** no nível 1. É proibido em qualquer outro nível. |

Os validadores formais estão no Anexo A.

### 4.2. Atribuição de IDs

- O ID é atribuído **na ordem de criação** sob o pai, ou seja, pelo próximo inteiro livre. Ele **não** reflete ordem alfabética, importância nem sequência pedagógica.
- Cada nó pai mantém um **contador de filhos** (`prox_filho`), que guarda o maior inteiro já usado sob ele, inclusive por nós retirados. O próximo ID livre é sempre `prox_filho + 1`. Isso garante que IDs retirados nunca sejam reutilizados.
- A ordem de exibição de irmãos **PODE** diferir da ordem numérica após o congelamento. Nesse caso, o índice adota o atributo opcional `ord` (inteiro). Na ausência de `ord`, vale a ordem numérica.

### 4.3. Regras obrigatórias

| # | Regra |
|---|---|
| R1 | Cada tópico **DEVE** possuir um ID único em todo o projeto. |
| R2 | Os IDs **DEVEM** refletir a posição hierárquica (4.1). |
| R3 | Novos tópicos **NÃO PODEM** exigir a renumeração de tópicos existentes. |
| R4 | IDs removidos **NÃO PODEM** ser reutilizados (4.6). |
| R5 | Alterações estruturais **DEVEM** preservar o histórico (4.5 e 4.6). |
| R6 | A numeração só é congelada após **aprovação formal** do índice mestre (4.4). |

### 4.4. Ciclo de vida da numeração

| Fase | Versão do índice | Regras |
|---|---|---|
| **Rascunho** | `0.x` | A numeração é provisória e pode ser refeita livremente. Nenhuma ficha de conteúdo é desenvolvida. |
| **Candidata** | `1.0-rc.N` | A numeração está em revisão final. Mudanças estruturais só ocorrem por correção de erro, e cada uma é registrada. |
| **Congelada** | `1.0.0` e posteriores | Vale a regra append-only (4.5). A aprovação formal é registrada como `DEC-xxxx`, contendo a data, a versão e o total de nós. |

**Aprovação formal.** É a declaração explícita do responsável pelo projeto, no formato `APROVO O ÍNDICE vX.Y.Z`. Ela é registrada em `DEC-xxxx`. Sem esse registro, a numeração **NÃO** está congelada, qualquer que seja o estado do índice.

**Desenvolvimento antes do congelamento.** Fichas de conteúdo **NÃO DEVERIAM** ser desenvolvidas antes do congelamento, porque qualquer renumeração as invalidaria. Se houver exceção, as fichas devem referenciar tópicos por ID e por nome, e o `DEC` correspondente deve registrar o risco.

### 4.5. Operações estruturais após o congelamento

Todas as operações são **append-only**. Nenhuma altera IDs existentes.

| Operação | Procedimento | Efeito no registro |
|---|---|---|
| **Adicionar** | Cria-se o nó com o próximo ID livre sob o pai (4.2). | Entrada no log de mudanças do índice. |
| **Renomear** | Altera-se o nome. O ID permanece. O nome anterior vai para `aliases`. | Entrada no histórico do nó. |
| **Reclassificar** | Altera-se tipo, nível de domínio, importância, natureza ou tags. O ID permanece. | Entrada no histórico, com motivo. |
| **Mover (reparentar)** | Cria-se **novo nó** sob o novo pai, com novo ID, herdando o conteúdo. O nó original é retirado com a marca `MOVIDO → novo ID`. | Registro de IDs retirados (4.6). Todas as referências são atualizadas. |
| **Inserir nível intermediário** | Cria-se o novo nó intermediário sob o pai (próximo ID livre). Os nós a agrupar são movidos para sob ele (operação "Mover"). | Idem. |
| **Fundir** | Um nó sobrevive. O outro é retirado com a marca `FUNDIDO → ID do sobrevivente`. O conteúdo é consolidado no sobrevivente. | Idem. |
| **Dividir** | O nó original permanece como `ORG` (ou `CNC`) e recebe filhos novos com IDs novos. Alternativamente, é retirado com a marca `DIVIDIDO → IDs`. | Idem. |
| **Retirar** | O nó é retirado com a marca `RETIRADO` e um motivo. | Idem. |

**Regra da ordenação dependente.** Se uma operação exigir que a ordem numérica deixe de refletir a ordem editorial, usa-se o atributo `ord` (4.2), e nunca a renumeração.

### 4.6. Registro de IDs retirados (tombstones)

Cada ID retirado permanece **para sempre** no `Registro de IDs Retirados`, que é uma seção do índice mestre (formato no Anexo C), com:

- o ID;
- o último nome;
- a data da retirada;
- o motivo (`MOVIDO`, `FUNDIDO`, `DIVIDIDO`, `RETIRADO`);
- o destino (ID ou IDs que o sucedem), quando houver;
- a referência à decisão (`DEC-xxxx`) que autorizou.

Referências a um ID retirado **DEVEM** ser redirecionadas ao destino no próximo checkpoint. A auditoria de consistência hierárquica (12.3) falha se houver referências a IDs retirados sem redirecionamento.

### 4.7. IDs de entidades que não são tópicos

Os demais artefatos do projeto têm identificadores próprios, também únicos, sequenciais e nunca reutilizados.

| Prefixo | Entidade | Formato | Exemplo |
|---|---|---|---|
| `DEC` | Decisão | `DEC-0001` | `DEC-0007` |
| `LAC` | Lacuna identificada | `LAC-0001` | `LAC-0042` |
| `ADI` | Tópico adiado | `ADI-0001` | `ADI-0003` |
| `XR` | Referência cruzada pendente | `XR-0001` | `XR-0120` |
| `SOB` | Sobreposição legítima | `SOB-0001` | `SOB-0015` |
| `AUD` | Auditoria executada | `AUD-0001` | `AUD-0009` |
| `CP` | Checkpoint | `CP-0001` | `CP-0034` |
| `SRC` | Fonte registrada (opcional) | `SRC-0001` | `SRC-0200` |
| `EXC` | Exclusão justificada de item do UR | `EXC-0001` | `EXC-0030` |

### 4.8. Sintaxe de referência a IDs

- Em texto corrido: `[→ 1.1.3]`, opcionalmente com o nome: `[→ 1.1.3 Autovalores e autovetores]`.
- Em campos de relação (ver 7.2): `PRE → 1.1.3`.
- Para um ID ainda inexistente, mas planejado: `[→ ?]` combinado com um `XR-xxxx` (7.9). Nunca se escreve um ID inventado.
- Nas linhas de referência do índice (4.10, DEC-0019), o ID entre colchetes é sempre o **ID do nó-alvo** (o lar canônico do conhecimento referenciado). Não é um ID da própria linha de referência.

### 4.9. Guardião do índice (autoridade única de criação de IDs)

**Apenas o índice mestre cria IDs.** Uma ficha de tópico, um checkpoint ou um registro **NÃO DEVE** introduzir um ID que o índice não contenha.

Quando o desenvolvimento de um tópico revela a necessidade de um novo nó:

1. o autor registra uma **proposta de tópico** (campos: pai proposto, nome, tipo, justificativa) no checkpoint;
2. o novo ID é alocado **no índice**, pelo próximo inteiro livre sob o pai, no momento em que a proposta é aceita;
3. a ficha só referencia o novo ID depois dessa alocação.

**Regra de partição para sessões concorrentes.** Duas sessões **NÃO DEVEM** editar simultaneamente a mesma subárvore. Cada sessão declara no checkpoint a subárvore que possui. Propostas que atinjam subárvores de outra sessão são encaminhadas pelo checkpoint e só são aceitas por quem possui a subárvore (ver 17).

### 4.10. Formato de linha do índice

Cada linha do índice mestre (Parte 2) **DEVE** seguir este formato:

```
- **<ID>** <Nome canônico> · tipo=<ORG|CNC|MTD|TCN|CSU|CMT> · dom=<BAS|INT|AVA|EXP|FRO> · imp=<FUN|CPL|ESP|EME> · nat=<tags> · lar=<ID> · st=<ND|DV|DS|AU|AP>
```

Regras de preenchimento:

- Nós `ORG` omitem `dom` e `imp` (ficam implícitos e derivados, ver 5.5).
- `lar=` contém o ID do próprio nó se ele for o lar canônico.
- Se a linha for apenas uma **referência** a um conhecimento que mora em outro lugar (**DEC-0019**, aprovada), usa-se o formato:

```
- ↪ [→ <ID-alvo>] <Nome-alvo> · relação=<REL> · motivo=<texto curto>
```

  - `<ID-alvo>` é o ID do **nó-alvo**, isto é, o lar canônico do conhecimento referenciado. **Não é um ID independente da referência.** A linha de referência **não é um nó**: não recebe ID próprio, não tem `tipo`, classificação, `lar` nem `st`, não consome `prox_filho` e não entra nas contagens de nós.
  - `<Nome-alvo>` é o nome canônico do nó-alvo no índice.
  - `relação=` é **obrigatório** e usa os códigos de relação de 7.2 (Anexo A.1). A referência é a forma visível, na árvore, da relação registrada no Registro de Relações.
  - Posição (convenção praticada desde o índice v0.1): a linha ↪ pertence ao nó **dono** e é escrita após o último descendente do dono, com dois espaços de indentação além dos do dono.
- Nós `TCN` acrescentam `mat=<CON|EME|EXP|LEG>` e `ver=<AAAA-MM-DD|NV>`.
- O dicionário de códigos está no Anexo A.

---

## 5. Classificação dos conhecimentos

Cada nó (exceto `ORG`, ver 5.5) recebe quatro classificações **independentes**:

1. **Nível de domínio** (5.1)
2. **Importância profissional** (5.2)
3. **Natureza** (5.3, com tags)
4. **Tipo de nó** (3.2)

Tecnologias recebem, adicionalmente, a **maturidade tecnológica** e a **volatilidade** (6.4 e 6.5).

> **Independência.** Nível e importância são dimensões distintas. Um tópico pode ser Fundamental e de nível Básico, e também possuir aspectos Especializados em nível Avançado. Nesse caso ele **DEVE** ser dividido em nós distintos (5.1, regra D3).

### 5.1. Nível de domínio

O nível de domínio descreve **o quanto o conteúdo central do tópico exige** para ser compreendido e aplicado. Ele é uma propriedade do **conhecimento**, não do leitor.

| Nível | Código | Critérios objetivos (todos devem valer) | Capacidade demonstrável | Indicadores típicos de fonte |
|---|---|---|---|---|
| **Básico** | `BAS` | Pode ser compreendido com pré-requisitos gerais (sem exigir domínio de outros tópicos da enciclopédia). Não exige derivação formal. Os resultados são estáveis e universalmente aceitos. | Definir, explicar com exemplos e aplicar em casos guiados, com documentação à mão. | Capítulos introdutórios, tutoriais oficiais, cursos de nível introdutório. |
| **Intermediário** | `INT` | Exige o domínio de tópicos de nível básico. Envolve escolha entre alternativas com trade-offs conhecidos. | Implementar com autonomia, comparar abordagens, depurar falhas comuns, justificar escolhas. | Capítulos centrais de livros-texto, cursos de graduação ou profissionais, documentação de uso avançado. |
| **Avançado** | `AVA` | Exige o domínio de tópicos de nível intermediário. Envolve derivações, otimização, condições de aplicabilidade ou integração de várias áreas. | Projetar soluções para problemas novos dentro do domínio, derivar resultados, diagnosticar falhas sutis, otimizar desempenho e custo. | Capítulos finais de livros-texto, cursos de pós-graduação, artigos de revisão. |
| **Especialista** | `EXP` | Exige o conhecimento de internals, provas, ou projeto em larga escala. As soluções-padrão frequentemente falham ou não existem. | Fundamentar teoricamente decisões, resolver casos em que as soluções-padrão falham, projetar sistemas ou métodos e arbitrar entre arquiteturas. | Artigos científicos originais, monografias, código-fonte, relatórios técnicos de sistemas em escala. |
| **Fronteira da pesquisa** | `FRO` | Pelo menos um dos fatores: (a) conteúdo ainda **não consolidado** em livros-texto ou documentação estável; (b) existência de **problemas em aberto** ou resultados contestados; (c) mudança de **estado da arte** em escala de meses. | Avaliar criticamente resultados recentes, reproduzir e estender trabalhos, formular hipóteses ou problemas. | Pré-publicações, artigos recentes de conferências e periódicos, relatórios de grupos de pesquisa. |

Regras de classificação:

| # | Regra |
|---|---|
| D1 | Classifica-se pelo nível em que o **conteúdo central** do tópico se enquadra, e não pelo seu aspecto mais exótico. |
| D2 | O nível é independente do perfil profissional. A variação por perfil afeta a importância (5.2), não o nível. |
| D3 | Se o conteúdo central cobre mais de um nível de modo substantivo, o nó **DEVE** ser **dividido** em filhos com níveis distintos. É admissível, como exceção registrada, um **intervalo** `dom=INT–AVA`, desde que se declare o nível-âncora (o nível em que o tópico é tipicamente dominado primeiro). |
| D4 | O nível `FRO` exige a data de verificação (11) e uma nota sobre o estado do consenso. Um tópico `FRO` que se consolida **DEVE** ser reclassificado na próxima verificação. |
| D5 | Nós `ORG` **não** têm nível próprio. Exibem o intervalo derivado dos filhos (5.5). |

### 5.2. Importância profissional

| Classe | Código | Definição | Teste decisivo |
|---|---|---|---|
| **Fundamental** | `FUN` | Conhecimento sem o qual o profissional de referência não consegue atuar de forma competente na profissão. | Sua ausência compromete a execução do trabalho central em quase todos os perfis. |
| **Complementar** | `CPL` | Conhecimento que amplia a capacidade de atuação, melhora a qualidade ou a eficiência, mas cuja ausência não impede o trabalho central. | Sua ausência limita o alcance, e não a competência essencial. |
| **Especializado** | `ESP` | Conhecimento indispensável em um segmento, perfil ou domínio de aplicação específico, e irrelevante ou periférico fora dele. | Sua ausência compromete o trabalho em um segmento identificável, e apenas nele. |
| **Emergente** | `EME` | Conhecimento cuja relevância ainda está em formação. Pode vir a se tornar qualquer uma das outras classes. | Há evidência de adoção ou impacto crescente, sem consolidação. |

**Como classificar conhecimentos cuja importância varia por especialização.**

1. **Perfis de referência.** A importância é avaliada contra um conjunto de **perfis de referência**, definido a seguir. O conjunto PODE ser estendido por decisão registrada (`DEC-xxxx`).

   | Código | Perfil |
   |---|---|
   | `P-GEN` | Machine Learning Engineer generalista (**perfil-base**) |
   | `P-PSQ` | Engenharia de pesquisa e pesquisa aplicada |
   | `P-OPS` | Plataforma e operações de ML (MLOps, ML Platform) |
   | `P-INF` | Infraestrutura, desempenho e sistemas de IA |
   | `P-DAD` | Engenharia de dados para ML |
   | `P-GEA` | Sistemas de IA generativa e LLMs |
   | `P-ARQ` | Arquitetura técnica e liderança técnica |
   | `P-VRT:<setor>` | Vertical de domínio de aplicação (parametrizado pelo setor) |

2. **Importância-base.** O campo `imp` do nó registra a importância no perfil-base `P-GEN`.
3. **Exceções por perfil.** Se a importância em outro perfil difere da base, registra-se no campo `imp_perfil` da ficha: `P-OPS=FUN; P-PSQ=ESP`. Perfis sem registro herdam a importância-base.
4. **Regra de coerência.** Um tópico **NÃO PODE** ser `FUN` e `ESP` no **mesmo** perfil. É possível ser `ESP` na base e `FUN` em um perfil específico, e esse é o uso típico.
5. **Regra de promoção.** Se um tópico `ESP` na base é `FUN` em **três ou mais** perfis de referência, **DEVE** ser reavaliado para `CPL` ou `FUN` na base, com registro da decisão.
6. **Importância nunca exclui.** A importância ordena e rotula. Ela **não** decide a inclusão (8.2).
7. **Emergente é transitório.** Um tópico `EME` **DEVE** ser revisado em, no máximo, 12 meses. A revisão o promove a outra classe ou o mantém com justificativa, e a data é registrada. `EME` descreve o papel do **conhecimento** na profissão. Ele não se confunde com a **maturidade tecnológica** `Emergente` (6.4), que descreve o **estado de uma tecnologia**. Uma tecnologia pode ser Consolidada e ter importância `EME` (um papel novo para algo maduro), ou ser Experimental e ter importância `EME`.

### 5.3. Natureza do conhecimento (sistema de tags)

Cada tópico recebe **uma tag primária** (obrigatória, a primeira da lista) e **até três tags secundárias** (recomendado). Uma lista maior exige justificativa na ficha. Isso evita a inflação de tags, que as torna inúteis.

| Código | Tag | Critério de uso |
|---|---|---|
| `MAT` | Matemática | Conteúdo cujo método é demonstração ou cálculo formal (álgebra, cálculo, otimização, análise, etc.). |
| `EST` | Estatística e probabilidade | Modelagem de incerteza, inferência, estimação, testes, experimentos. |
| `TEO` | Teoria e conceitos | Fundamentação conceitual ou teórica que não se reduz a cálculo formal. |
| `CMP` | Computação | Ciência da computação: algoritmos, estruturas, sistemas, arquitetura de computadores, redes, teoria da computação. |
| `PRG` | Programação | Linguagens, paradigmas, idiomas de código, uso de bibliotecas e de APIs em código. |
| `ENG` | Engenharia | Engenharia de software, de dados, de sistemas: padrões, qualidade, projeto, testes. |
| `PRT` | Prática e implementação | Saber-fazer aplicado, "como se faz" em contexto real. |
| `PSQ` | Pesquisa científica | Método científico, metodologia de pesquisa, estado da arte, reprodutibilidade, problemas em aberto. |
| `ARQ` | Arquitetura | Decisões estruturais de sistemas e componentes, padrões e estilos arquiteturais. |
| `OPS` | Operações e infraestrutura | Implantação, execução, monitoramento, infraestrutura, custos, confiabilidade. |
| `SEG` | Segurança e privacidade | Segurança, privacidade, robustez adversarial, conformidade e governança de risco. |
| `NEG` | Negócios e produto | Valor, métricas de negócio, produto, economia, regulação com efeito de negócio. |
| `HUM` | Competências humanas | Comunicação, colaboração, liderança, ética aplicada, pensamento crítico, aprendizagem. |
| `ITD` | Interdisciplinaridade | Conhecimento vindo de outra disciplina e aplicado a ML (por exemplo, domínios científicos, direito, ciências sociais, saúde). |

Regras:

| # | Regra |
|---|---|
| T1 | A tag primária reflete o **método** dominante do tópico. |
| T2 | `ITD` **NÃO DEVE** ser a tag primária salvo se o tópico pertencer, de fato, a outra disciplina. Ela costuma ser secundária. |
| T3 | Novas tags só são criadas por decisão registrada (`DEC-xxxx`), com definição e critério de uso. |
| T4 | Tags **NÃO DEVEM** ser usadas para codificar nível, importância ou maturidade. |
| T5 | Mapeamento de rótulos antigos do histórico: teórico → `TEO`; matemático → `MAT`; prático → `PRT`; computacional → `CMP`; científico → `PSQ`; arquitetural → `ARQ`; operacional → `OPS`; profissional → `HUM` ou `NEG`. |

### 5.4. Conflitos de classificação

Conflitos típicos e a resolução prevista:

| Conflito | Resolução |
|---|---|
| Duas sessões classificam o mesmo tópico de modo diferente. | Aplicam-se as regras D1 a D5, 5.2 e T1 a T5. Persistindo a divergência, registra-se `DEC-xxxx` com a classificação decidida e o motivo. |
| O mesmo conceito aparece com níveis diferentes em áreas distintas. | Isso indica duplicação ou falta de divisão. Resolve-se por 7.5 (duplicação) ou por D3 (divisão). A classificação só pode diferir entre nós **materialmente distintos** (7.3). |
| A importância muda conforme o perfil. | Usa-se `imp` (base) e `imp_perfil` (exceções) (5.2). |
| O tópico mistura tipos de nó. | Divide-se (3.2, regra 1). |
| Um filho aparenta ser mais importante que o seu pai. | Não há conflito: nós `ORG` não têm importância própria (5.5), e a importância de cada filho é avaliada contra a profissão, e não contra o pai. |

### 5.5. Atributos derivados de nós organizadores

Nós `ORG` exibem, calculados e **nunca** editados à mão:

- **Faixa de domínio:** do menor ao maior `dom` entre os descendentes não retirados.
- **Perfil de importância:** contagem de descendentes por classe `imp`.
- **Tags agregadas:** as tags mais frequentes entre os descendentes.
- **Status agregado:** ver 10.3.

---

## 6. Catalogação de tecnologias

### 6.1. Escopo e classes

A enciclopédia **DEVE** conter tecnologias concretas, e não apenas conceitos. Cada tecnologia é um nó `TCN` com uma **classe tecnológica** (campo `classe_tec`).

| Código | Classe tecnológica |
|---|---|
| `LNG` | Linguagem de programação |
| `BIB` | Biblioteca ou pacote |
| `FWK` | Framework |
| `API` | API ou SDK |
| `PRO` | Protocolo |
| `FDV` | Ferramenta de desenvolvimento |
| `AMB` | Ambiente de execução |
| `SOP` | Sistema operacional |
| `PEX` | Plataforma de experimentação |
| `TRI` | Ferramenta de treinamento ou de inferência |
| `HWD` | Infraestrutura de hardware |
| `CLD` | Plataforma de nuvem (cloud) |
| `BDD` | Banco de dados |
| `ARM` | Sistema de armazenamento |
| `ORQ` | Orquestrador |
| `OBS` | Ferramenta de observabilidade |
| `DPL` | Ecossistema de implantação (deployment) |
| `PAD` | Padrão ou especificação |

Uma tecnologia que pertence a mais de uma classe recebe uma **classe primária** e classes secundárias.

### 6.2. Critérios de inclusão de tecnologias

Uma tecnologia **entra** como nó `TCN` se satisfizer **ao menos um** dos critérios abaixo, **e** for verificável (E2):

| Código | Critério |
|---|---|
| T-A | **Adoção:** é amplamente usada na prática. |
| T-B | **Representatividade:** representa um paradigma, abordagem ou categoria que o profissional precisa distinguir. |
| T-C | **Valor arquitetural ou didático:** seu projeto ensina princípios relevantes. |
| T-D | **Legado em uso:** ainda sustenta sistemas reais, ou é necessária para entender ou migrar sistemas existentes. |
| T-E | **Fronteira:** é relevante para a pesquisa, ou antecipa mudanças prováveis de prática. |
| T-F | **Padrão:** é uma especificação ou padrão que governa interoperabilidade. |

Uma tecnologia **não entra** se: for clone sem diferencial relevante; for descontinuada **e** sem valor histórico ou legado; não tiver documentação verificável; ou for puramente promocional. **Popularidade não é relevância técnica**: a inclusão por T-B a T-F independe de popularidade.

Para tecnologias de nicho, a inclusão **DEVERIA** vir acompanhada do critério que a justifica na própria ficha.

### 6.3. Granularidade e ficha de tecnologia

**Nível de registro.** Registra-se a tecnologia no nível em que o profissional precisa distinguir decisões:

1. **Família ou ecossistema** (por exemplo, um conjunto de produtos de um provedor) só vira nó se a distinção entre os produtos for irrelevante. Caso contrário, cada produto é um nó.
2. **Produto, biblioteca ou serviço** é a unidade padrão de registro.
3. **Componentes, módulos ou recursos** viram nós próprios apenas quando têm peso conceitual ou decisório autônomo. Nos demais casos, aparecem como `componentes_chave` na ficha do produto.

**Regra anticópia.** A ficha **NÃO DEVE** reproduzir documentação. O objetivo é permitir identificar **o que precisa ser conhecido, por que é relevante e onde aprender mais**.

**Ficha de tecnologia (FT).** Campos mínimos, além da identificação padrão (9.2):

| Campo | Conteúdo |
|---|---|
| `classe_tec` | Classe primária e secundárias (6.1). |
| `organizacao` | Organização ou comunidade mantenedora. |
| `licenca` | Licença ou modelo de distribuição (código aberto, proprietário, serviço gerenciado). |
| `versao_ref` | Versão de referência na data de verificação. |
| `maturidade` | Consolidada, Emergente, Experimental ou Legada (6.4). |
| `volatilidade` | Alta, Média ou Baixa (6.5). |
| `verificado_em` | Data `AAAA-MM-DD` da última verificação, ou `NV` (não verificado). |
| `fontes` | Fontes de verificação (11). |
| `o_que_e` | Descrição em até três frases. |
| `por_que_importa` | Critério de inclusão (6.2) e relevância. |
| `papel_no_ecossistema` | Onde se encaixa e com o que interage. |
| `quando_usar` / `quando_evitar` | Condições de escolha e de evitação. |
| `alternativas` | Relações `ALTERNATIVA-A` (7.2). |
| `implementa` | Conceitos e métodos que implementa (`IMPLEMENTA` → ID). |
| `componentes_chave` | Módulos ou recursos que o profissional precisa conhecer. |
| `riscos` | Aprisionamento tecnológico (lock-in), descontinuação, segurança, custo, licenciamento. |
| `onde_aprender` | Documentação oficial, repositório, materiais (9.6). |
| `substituida_por` | Se Legada: sucessora(s). |

### 6.4. Maturidade tecnológica

| Estado | Código | Critérios objetivos (padrões de referência) |
|---|---|---|
| **Consolidada** | `CON` | API estável (sem quebras frequentes em versões maiores). Uso em produção por **múltiplas organizações independentes**, de forma sustentada (referência: três anos ou mais). Documentação oficial estável. Governança e manutenção visíveis. |
| **Emergente** | `EME` | Adoção **crescente** em produção, mas com API ou ecossistema ainda sujeitos a mudanças relevantes, ou com histórico curto (referência: menos de três anos). |
| **Experimental** | `EXP` | Pesquisa, protótipo ou pré-lançamento. Sem garantias de estabilidade. Adoção em produção limitada ou inexistente. |
| **Legada** | `LEG` | Deixou de ser a escolha padrão para novos projetos, mas permanece em sistemas reais. Subflag `EOL` quando for formalmente descontinuada ou sem manutenção. |

Regras:

| # | Regra |
|---|---|
| M1 | Os limiares numéricos são **padrões de referência**, e não exclusões mecânicas. Desvios exigem justificativa na ficha. |
| M2 | Em caso de dúvida entre dois estados, usa-se o de **maior risco** (mais próximo de `EXP`) e registra-se a razão. |
| M3 | Transições esperadas: `EXP → EME → CON → LEG`. Transições fora dessa ordem (por exemplo, `CON → EME` após uma mudança de licença) exigem nota. |
| M4 | Toda transição de maturidade é registrada no histórico da ficha, com data e fonte. |
| M5 | Um estado `LEG` **NÃO** significa exclusão: tecnologia legada que sustenta sistemas reais permanece na enciclopédia (T-D). |

### 6.5. Datas de verificação e atualização

**Registro de verificação.** Toda tecnologia (`TCN`) e todo tópico `FRO` ou `EME` carregam:

```
verificado_em: AAAA-MM-DD   # data em que a informação foi confirmada em fonte
versao_ref: <versão>        # versão ou release de referência, quando aplicável
fonte_verificacao: <URL ou citação de fonte, ver 11.4>
verificado_por: <sessão/pessoa/ferramenta>
```

Se a verificação não foi possível (por exemplo, a sessão não teve acesso à web), o campo recebe `verificado_em: NV` e a ficha **DEVE** declarar a limitação (11.6). Um dado `NV` **NÃO DEVE** ser tratado como verificado em nenhuma auditoria.

**Volatilidade e janela de validade.**

| Volatilidade | Código | Definição | Janela máxima de validade |
|---|---|---|---|
| Alta | `ALT` | Mudanças frequentes de versão, de API, de preços, de limites ou de estado da arte. | **90 dias** |
| Média | `MED` | Evolução regular, com quebras ocasionais. | **180 dias** |
| Baixa | `BAI` | Estável, com mudanças raras. | **12 meses** |

**Atualização.**

1. Ao **desenvolver** uma tecnologia de volatilidade `ALT` ou `MED`, a verificação em fonte é **obrigatória naquele momento** (11.3).
2. Dados cuja `verificado_em` ultrapassou a janela recebem a marca `⚠ VENCIDA`. Uma ficha vencida **NÃO PODE** avançar para `Auditada` nem `Aprovada` (10.1).
3. Quando a verificação detecta mudança, atualiza-se a ficha **no local**, preserva-se o valor anterior no `historico_verificacao` (ao menos os três últimos registros) e registra-se a data.
4. Alterações de maturidade, de nome, de licença ou de descontinuação são **eventos** registrados no histórico da ficha.
5. **Dados que a sessão NÃO DEVE afirmar de memória:** versões, preços, limites, nomes de produtos recentes, recursos de serviços, resultados de benchmarks, datas de lançamento e estado da arte. Para esses, aplica-se 11.2 (marca `[V]` ou `[N]`).

**Registro de Tecnologias.** Contém, para cada `TCN`, `ID`, `nome`, `classe_tec` e `volatilidade`. `maturidade` (`mat=`) e `verificado_em` (`ver=`) ficam só na linha do nó no índice (4.10). A versão de referência e a fonte das verificações ficam no Registro de Fontes. O vencimento é calculado a partir de `verificado_em` e da volatilidade, e não armazenado (15).

### 6.6. Tecnologias compartilhadas

Uma tecnologia relevante para várias disciplinas tem **um único** nó `TCN`, no seu lar canônico (7.1). As demais áreas a referenciam por `USA` (7.2) e descrevem somente o **uso específico**.

---

## 7. Lar canônico, relações e prevenção de duplicações

### 7.1. Lar canônico

**Definição.** O **lar canônico** de um conhecimento é a **única** localização oficial dele na hierarquia. Todo conhecimento tem exatamente um lar. O conteúdo é **desenvolvido integralmente** no lar. Nas demais áreas, o conhecimento aparece apenas como **referência** (7.3).

**Exemplos (do projeto):**

| Conhecimento | Lar canônico | Em outras áreas |
|---|---|---|
| Otimização convexa | Matemática | — |
| Aplicação de SGD em redes neurais | Área de Deep Learning | Referencia a otimização na Matemática |
| Otimização de inferência | Área de engenharia de inferência | Referencia as técnicas gerais no lar delas |

**Critérios de escolha do lar (em ordem de precedência):**

| Ordem | Critério |
|---|---|
| L1 | **Generalidade:** o lar é a área mais geral em que o conhecimento pode ser **plenamente definido sem referência a uma aplicação**. |
| L2 | **Independência:** na dúvida, vale a área cuja teoria é mais independente das demais. |
| L3 | **Posição de pré-requisito:** o lar é a área que contém os pré-requisitos mais fundamentais desse conhecimento. |
| L4 | **Menor acoplamento:** o lar minimiza o número de relações `PRE` que cruzam áreas. |
| L5 | **Estabilidade:** na persistência do empate, vale a área mais estável. |

Se os critérios ainda não decidirem, registra-se um `DEC-xxxx` com a escolha e o motivo.

### 7.2. Tipos de relação

Toda relação é **dirigida** e tem uma **inversa**. Registra-se **uma só vez**, no nó de origem. A inversa é **gerada** pelo índice e nunca é editada à mão, para evitar inconsistência.

| Relação | Inversa | Significado | Restrições |
|---|---|---|---|
| `PRE` | `É-PRÉ-REQUISITO-DE` | Pré-requisito: precisa ser dominado antes para compreender o nó. | O grafo `PRE` **DEVE** ser **acíclico**. Pré-requisitos reais, e não "úteis". |
| `DEP` | `SUSTENTA` | Dependência conceitual: o nó **usa** ou se apoia em outro, sem que isso seja estritamente necessário à compreensão. | Não substitui `PRE`. |
| `APLICA-SE-EM` | `APLICA` | O conhecimento é aplicado em outro contexto (aplicação interdisciplinar). | O nó destino descreve apenas o que o contexto **acrescenta** (7.3). |
| `IMPLEMENTADO-POR` | `IMPLEMENTA` | O conceito ou método é implementado por uma tecnologia. | Destino é `TCN`. |
| `USA` | `USADO-POR` | Tecnologia compartilhada: o nó utiliza uma tecnologia catalogada em outro lar. | Destino é `TCN`. |
| `ALTERNATIVA-A` | (simétrica) | Alternativas intercambiáveis para o mesmo problema. | Mesmo tipo de nó. |
| `ESPECIALIZA` | `GENERALIZA` | O nó é uma variante ou especialização de outro, sem ser seu filho hierárquico. | — |
| `VER` | `CITADO-POR` | Referência cruzada geral ("ver também"). | Não implica dependência. |
| `SOBREPÕE` | (simétrica) | Sobreposição legítima declarada (7.4). | **DEVE** apontar um `SOB-xxxx`. |

**Sintaxe:** `PRE → 1.1.3`, `IMPLEMENTADO-POR → 6.4.2`, `VER → 3.2.1`.

### 7.3. O que é desenvolvido e o que é referenciado

**Regra do conteúdo único.** Definição, teoria, derivações, algoritmos gerais, propriedades e limitações gerais ficam **no lar**. Em contextos de aplicação, a ficha contém:

1. as **especificidades** do contexto;
2. as **restrições e adaptações** que o contexto impõe;
3. as **interações** com outros conhecimentos do contexto;
4. a **referência** ao lar.

**Teste da substituição.** Para decidir se dois tópicos são duplicação ou nós distintos:

1. Copie a ficha do tópico A para o lugar de B.
2. Se o resultado for **substancialmente idêntico**, B é duplicação. Resolve-se por 7.5.
3. Se o resultado for **materialmente diferente** (novas restrições, variantes de algoritmo, modos de falha diferentes, outros níveis de domínio ou outra população de tecnologias), A e B são **nós distintos**. B recebe `PRE → A` ou `ESPECIALIZA → A`, e a distinção é preservada.

> Isto preserva a exigência de "não eliminar distinções importantes entre áreas apenas porque compartilham conhecimentos".

### 7.4. Sobreposições legítimas

Uma sobreposição é **legítima** se atender a **ao menos um** dos critérios:

| Código | Critério |
|---|---|
| S1 | **Contextos diferentes** com conteúdo materialmente distinto (7.3). |
| S2 | **Perspectivas diferentes** do mesmo objeto (por exemplo, teórica e operacional) com públicos e usos diferentes. |
| S3 | **Tecnologia multiuso** que precisa ser compreendida em papéis diferentes. |
| S4 | **Níveis de domínio** distintos, que justifiquem fichas separadas. |

Toda sobreposição legítima **DEVE** ser registrada como `SOB-xxxx` (Anexo C), contendo: IDs envolvidos, critério (S1 a S4), justificativa e a relação `SOBREPÕE`. **Sobreposição não registrada é defeito de duplicação** (12.3).

### 7.5. Resolução de duplicações

Quando se detecta uma suspeita de duplicação:

1. **Confirmar** com o teste da substituição (7.3).
2. Se for duplicação: **escolher o lar** com 7.1 e **fundir** (4.5), retirando o outro ID com `FUNDIDO → ID`.
3. Se for sobreposição legítima: **registrar** `SOB-xxxx`.
4. **Redirecionar** todas as referências e registrar um `DEC-xxxx` quando a escolha não for trivial.
5. **Verificar** a ausência de dependências quebradas (12.3).

### 7.6. Aliases, sinônimos e homônimos

- Cada tópico mantém `aliases` (sinônimos, siglas, nomes antigos, grafias em inglês).
- Um **Glossário de Desambiguação** (15) registra os **homônimos** (mesmo termo, conceitos diferentes) e indica o ID correto de cada sentido.
- Dois tópicos com nomes diferentes mas **o mesmo conceito** são suspeitos de duplicação (7.5).
- Toda busca de duplicação **DEVE** considerar aliases e a grafia em inglês.

### 7.7. Árvore de decisão: onde este conhecimento mora?

1. **Já existe um nó que cobre este conhecimento** (nome, alias ou definição)? Se sim: **não crie**. Referencie (7.2), ou acrescente conteúdo ao nó existente.
2. **O conhecimento é materialmente distinto** de um existente (teste da substituição)? Se sim: crie um nó distinto com `PRE` ou `ESPECIALIZA`.
3. **É uma tecnologia?** Crie um nó `TCN` no lar da **classe tecnológica e da disciplina** em que seu papel principal é definido (L1 a L5). Outras áreas a referenciam por `USA`.
4. **É uma aplicação ou um contexto?** Crie um `CSU` sob a área do **contexto**, com `APLICA-SE-EM` para o lar do conhecimento geral.
5. **Aplique L1 a L5** para o lar. Persistindo o empate, `DEC-xxxx`.
6. **Registre** os pré-requisitos, as dependências e as referências.

### 7.8. Nós proibidos, órfãos e fila de triagem

- É proibido criar nós `Outros`, `Diversos`, `Miscelânea`, `Geral` ou equivalentes (N10).
- Um conhecimento que ainda **não tem lar** definido fica na **Fila de Triagem** (parte do checkpoint, ver 14), e não dentro da árvore. Um item da fila **NÃO PODE** permanecer por mais de **duas** sessões de trabalho sem decisão.
- Um nó sem pai, sem tipo ou sem ID válido é um **órfão** e constitui defeito crítico (12.3).

### 7.9. Referências cruzadas pendentes

Uma referência a um tópico ainda inexistente ou não desenvolvido é permitida, mas **registrada** como `XR-xxxx`, com origem, destino pretendido (nome, se o ID ainda não existir), tipo de relação e motivo.

- Ao final de cada etapa, o checkpoint lista os `XR` abertos (14).
- Uma subárea **NÃO PODE** ser `Aprovada` com `XR` abertos que partam dela, salvo exceção registrada em `DEC-xxxx`.

### 7.10. Sobre ciclos e ordem de desenvolvimento

- O grafo `PRE` **DEVE** ser acíclico. A auditoria de consistência hierárquica verifica ciclos (12.3).
- A ordem de **desenvolvimento** das fichas **NÃO** precisa obedecer à ordem de pré-requisitos. Um tópico pode ser desenvolvido antes do seu pré-requisito, desde que a referência fique registrada (`XR`).

---

## 8. Fundamentos, complementos e especializações

### 8.1. Correspondência com as classes de importância

| Categoria exigida | Classe de importância | Teste de classificação |
|---|---|---|
| Conhecimentos **fundamentais** para a profissão | `FUN` | Teste de remoção: se o conhecimento for retirado do repertório do profissional de referência (`P-GEN`), ele deixa de executar parte central do trabalho? Sim → `FUN`. |
| Conhecimentos **complementares** | `CPL` | Teste de alcance: ele melhora qualidade, eficiência ou alcance, sem inviabilizar o trabalho central? Sim → `CPL`. |
| Conhecimentos **especializados** | `ESP` | Teste de segmento: ele é indispensável em um perfil ou segmento identificável e periférico fora dele? Sim → `ESP`. |
| Conhecimentos em formação | `EME` | Teste de evidência: há adoção ou impacto crescente sem consolidação? Sim → `EME`. |

Os testes são aplicados **nessa ordem**. A importância por perfil segue 5.2.

### 8.2. Regra de inclusão universal

**A importância não é critério de exclusão.** Conhecimento avançado, acadêmico ou raramente usado no cotidiano da indústria **permanece no escopo** se atender a algum critério de 1.4. Em particular, **DEVEM** permanecer dentro do escopo:

- matemática avançada;
- teoria da aprendizagem;
- computação de alto desempenho;
- pesquisa científica e metodologia;
- arquiteturas experimentais;
- áreas correlatas que sustentem as anteriores.

Esses conhecimentos recebem classes como `ESP`, `CPL` ou `EME`, e níveis `AVA`, `EXP` ou `FRO`, e **não** são omitidos.

### 8.3. Matriz de independência entre nível e importância

A tabela abaixo mostra que as duas dimensões não se determinam. Todos os exemplos são genéricos e ilustrativos.

| | Importância `FUN` | `CPL` | `ESP` | `EME` |
|---|---|---|---|---|
| **`BAS`** | Conceito elementar usado por todos | Ferramenta de conveniência | Conceito básico de um segmento | Conceito introdutório de uma prática nova |
| **`AVA`** | Aspecto avançado de um conceito central | Técnica avançada geral | Técnica avançada de um segmento | Técnica avançada ainda em consolidação |
| **`FRO`** | (raro) | Resultado de fronteira de uso amplo | Resultado de fronteira de um segmento | Resultado recente com impacto crescente |

### 8.4. Consequência para a ficha

O campo `imp_perfil` (5.2) é obrigatório quando houver exceção. As fichas **DEVEM** declarar, nas seções H e J (9.2), o que distingue o conhecimento básico do avançado de um mesmo conceito.

---

## 9. Modelo padronizado de desenvolvimento

### 9.1. Princípios do modelo

1. O modelo é **modular**: dez seções (A a J), cada uma com campos próprios.
2. A **obrigatoriedade** de cada seção depende do **tipo de nó** (9.3).
3. Nenhuma seção é forçada se não fizer sentido, mas toda **omissão** exige justificativa padronizada (9.4).
4. Há **três formatos de ficha**: Ficha Completa (FC), Ficha de Contêiner (FK) e Ficha de Tecnologia (FT).

| Formato | Usada em | Conteúdo |
|---|---|---|
| **FC** | Nós `CNC`, `MTD`, `CSU`, `CMT` | Seções A a J conforme 9.3. |
| **FK** | Nós `ORG` | Seção A, definição e objetivo (B), **mapa de filhos**, G e um resumo de J. |
| **FT** | Nós `TCN` | Seção A, campos de 6.3, e seções B, E, F, G, I e J conforme 9.3. |

### 9.2. Modelo da ficha completa (FC)

Cada ficha **DEVE** iniciar com o bloco de metadados e seguir as seções A a J, nessa ordem.

```markdown
### <ID> — <Nome canônico>

#### A. Identificação
- **ID:** <ID>
- **Nome:** <nome canônico> | **Aliases:** <lista>
- **Área (caminho):** <ID1> > <ID2> > ... > <ID>
- **Lar canônico:** <próprio | ID do lar>
- **Tipo de nó:** <ORG|CNC|MTD|TCN|CSU|CMT>
- **Importância profissional:** <FUN|CPL|ESP|EME> | **imp_perfil:** <exceções ou "—">
- **Nível de domínio:** <BAS|INT|AVA|EXP|FRO> (nível-âncora, se for intervalo)
- **Natureza:** <tag primária>, <secundárias>
- **Status:** <ND|DV|DS|AU|AP> | **Versão da ficha:** <n> | **Atualizada em:** <AAAA-MM-DD>
- **Verificado em (se aplicável):** <AAAA-MM-DD | NV>

#### B. Fundamentos
- **Definição:** ...
- **Objetivos:** ...
- **Motivação:** ...
- **Contexto histórico:** ...
- **Problemas resolvidos:** ...
- **Relação com ML Engineering:** ...

#### C. Estrutura conceitual
- **Conceitos e subconceitos:** ...
- **Terminologia:** (termo — definição curta — alias)
- **Propriedades:** ...
- **Princípios:** ...
- **Teoremas e resultados relevantes:** ...

#### D. Fundamentos técnicos
- **Formulações matemáticas:** ...
- **Algoritmos, técnicas e métodos:** ...
- **Arquiteturas:** ...
- **Complexidade computacional:** ...
- **Hipóteses e limitações:** ...

#### E. Implementação
- **Exemplos práticos:** ...
- **Linguagens:** ... | **Bibliotecas e frameworks:** ... (cada um com `[→ ID]`)
- **APIs e ferramentas:** ... | **Tecnologias:** ...

#### F. Aplicações
- **Aplicações industriais:** ... | **Casos de uso:** ...
- **Aplicações científicas:** ... | **Problemas reais:** ...

#### G. Conhecimentos relacionados
- **PRE →** ... | **DEP →** ... | **APLICA-SE-EM →** ...
- **IMPLEMENTADO-POR →** ... | **USA →** ... | **VER →** ... | **SOBREPÕE →** ...

#### H. Aprofundamento
- **Conhecimentos avançados:** ... | **Especializações:** ...
- **Pesquisa acadêmica:** ... | **Problemas em aberto:** ...
- **Fronteiras tecnológicas:** ...

#### I. Recursos
- **Livros:** ... | **Cursos:** ... | **Artigos científicos:** ...
- **Documentação oficial:** ... | **Repositórios:** ... | **Projetos práticos:** ...

#### J. Avaliação de domínio
- **Deve saber explicar:** ...
- **Deve conseguir implementar:** ...
- **Deve conseguir projetar:** ...
- **Deve conseguir diagnosticar:** ...
- **Critérios de domínio avançado:** ...

#### Histórico da ficha
- <data> — <mudança> — <DEC/AUD, se houver>
```

### 9.3. Tabela de aplicabilidade por tipo de nó

Legenda: **O** = obrigatória; **C** = condicional (presente se aplicável, senão omissão justificada, ver 9.4); **N** = não se aplica a este tipo, sem necessidade de justificar.

| Seção | `ORG` (FK) | `CNC` | `MTD` | `TCN` (FT) | `CSU` | `CMT` |
|---|---|---|---|---|---|---|
| A. Identificação | O | O | O | O | O | O |
| B. Fundamentos | C (definição, objetivos, relação) | O | O | C (o que é, por que importa) | O | O |
| C. Estrutura conceitual | N (usa-se o **mapa de filhos**) | O | C | C | C | C |
| D. Fundamentos técnicos | N | C | O | C (arquitetura, limites) | C | N |
| E. Implementação | N | C | O | O | O | C |
| F. Aplicações | N | O | O | O | O | C |
| G. Relacionados | O | O | O | O | O | O |
| H. Aprofundamento | N | O | O | C | C | C |
| I. Recursos | C | O | O | O | C | O |
| J. Avaliação de domínio | C (resumo) | O | O | O | O | O |

### 9.4. Critérios para justificar omissões

Toda seção ou campo omitido (**C** não preenchido) usa o formato `*Omitida: [Ox] <motivo curto>*`.

| Código | Justificativa válida | Exemplo |
|---|---|---|
| O1 | **Inaplicável à natureza do tópico.** | "Complexidade computacional" em um conceito que não é algoritmo. |
| O2 | **Coberto no lar canônico**, com referência. | "Hipóteses: ver `[→ ID do lar]`." |
| O3 | **Inexistência verificada:** foi feita busca e não há conteúdo ou fonte de qualidade. A busca é registrada. | "Teoremas relevantes: nenhum conhecido; busca em ... em AAAA-MM-DD." |
| O4 | **Fora do alcance do nível:** o conteúdo pertence a filhos mais específicos, referenciados. | "Implementação: ver filhos `[→ ID]`." |

**Justificativas inválidas:** falta de espaço, de tokens ou de tempo; dificuldade; "óbvio"; "a ser feito depois" (isso é `ADI-xxxx`, ver 10.4). Uma omissão sem justificativa válida torna a ficha **não desenvolvida** (13).

### 9.5. Padrões de redação e de formatação

1. **Precisão.** Cada afirmação técnica é verificável e livre de vagueza. Evitam-se expressões como "muito usado" sem critério.
2. **Atomicidade.** Cada item é uma afirmação, ou um par termo–definição, e não parágrafos longos.
3. **Tabelas** para comparações. **Listas** para regras e procedimentos. **Código** em blocos delimitados com a linguagem.
4. **Matemática** em LaTeX (`$...$` ou `$$...$$`).
5. **Sem `etc.` nem `e outros`** em listas de tecnologias ou conceitos de fichas desenvolvidas. Famílias abertas são sinalizadas como **"família aberta"** com o critério de pertença (13.3).
6. **Estatuto epistêmico** (`[V]`, `[I]`, `[N]`) em dados que o exijam (11.2).
7. **Idioma:** nomes conforme 3.4. Texto em português do Brasil.

### 9.6. Padrão de recursos (seção I)

Cada recurso é uma entrada com os campos:

`<tipo> — <autor(es)/organização>. <título>. <ano/edição/versão>. <URL ou DOI>. [nível: BAS|INT|AVA|EXP|FRO] [papel: Essencial|Recomendado|Complementar] [verificado: AAAA-MM-DD|NV]`

Regras:

1. **Nunca inventar** dados bibliográficos (autores, títulos, anos, DOI, identificadores arXiv, URLs). Se um dado não puder ser confirmado, o recurso recebe `[a verificar]`, ou é omitido.
2. Prefere-se **poucos** recursos de **alta qualidade** a listas extensas. A qualidade pesa mais que a quantidade.
3. Recursos de tecnologias de volatilidade `ALT` e `MED` **DEVEM** ter `verificado` dentro da janela (6.5).
4. Os recursos **não são** uma trilha. Eles indicam onde aprofundar, e não em que ordem estudar.

### 9.7. Padrão da avaliação de domínio (seção J)

Cada item de J **DEVE** ser **verificável** e iniciar com um verbo observável.

| Campo | Natureza dos itens | Exemplos de verbos |
|---|---|---|
| Explicar | Compreensão conceitual e justificativa. | definir, distinguir, justificar, comparar |
| Implementar | Produção de artefato funcional. | implementar, configurar, reproduzir |
| Projetar | Decisão estrutural em problema novo. | projetar, dimensionar, selecionar |
| Diagnosticar | Identificar e corrigir falhas. | diagnosticar, depurar, localizar a causa |
| Critérios de domínio avançado | Indicadores de excelência. | otimizar, demonstrar, estender, criticar |

**Regras:**

1. Cada item corresponde ao **nível de domínio** do tópico (5.1).
2. Os itens do nível `BAS` **NÃO DEVEM** exigir capacidades de nível `AVA` ou superior.
3. Nós `ORG` apresentam um **resumo** que remete aos filhos.

---

## 10. Controle de progresso

### 10.1. Estados

Cada nó tem **um** estado próprio por vez.

| Estado | Código | Critérios de entrada (todos devem valer) | Evidência exigida |
|---|---|---|---|
| **Não iniciada** | `ND` | O nó existe no índice. Nenhuma ficha foi escrita. | Entrada no índice. |
| **Em desenvolvimento** | `DV` | A ficha foi iniciada, mas **alguma** seção obrigatória (9.3) está ausente ou incompleta. | Ficha parcial e marcador da **última seção completa** (14.4). |
| **Desenvolvida** | `DS` | **Todas** as seções obrigatórias estão preenchidas ou com omissão válida (9.4). Os critérios mínimos de qualidade (13) foram cumpridos. Não há `⚠ VENCIDA`. As relações (G) estão registradas. | Autoverificação com a lista de 13.1, marcada pelo autor. |
| **Auditada** | `AU` | Passou nas auditorias aplicáveis ao seu escopo (12) com **zero** defeitos críticos ou maiores abertos. | Relatório `AUD-xxxx` com resultado e escopo. |
| **Aprovada** | `AP` | Está `Auditada` **e** recebeu **aprovação formal** do responsável pelo projeto. | `DEC-xxxx` com `APROVO <ID ou escopo> v<ficha>`. |

### 10.2. Transições

```
ND ──► DV ──► DS ──► AU ──► AP
        ▲      │      │      │
        └──────┴──────┴──────┘   (regressão por mudança material)
```

Regras:

| # | Regra |
|---|---|
| P1 | Avança-se **um estado por vez**. Saltos são proibidos. |
| P2 | **Regressão.** Uma mudança material (nova seção, correção de conteúdo, alteração de classificação, vencimento de verificação, mudança de pré-requisito) reduz o estado a `DV` ou `DS`, conforme o impacto. O estado anterior e o motivo vão ao histórico. |
| P3 | Correções **editoriais** (ortografia, formatação) não regridem o estado. |
| P4 | Só o **responsável pelo projeto** promove para `AP`. |
| P5 | A promoção para `AU` exige que o auditor **não seja** o autor da última versão da ficha (12.1). |

**Flags auxiliares** (não são estados): `ADIADO` (ADI), `BLOQUEADO` (depende de decisão ou de fonte), `VENCIDA` (verificação expirada, 6.5), `REABERTO` (retornou de `AU` ou `AP`).

### 10.3. Status próprio versus status agregado

O status de uma categoria **NÃO** é confundido com o status da área superior. Cada nó tem dois campos:

- `status_próprio`: o estado da **própria ficha** do nó (para `ORG`, a ficha FK).
- `status_agregado`: calculado a partir do próprio e dos descendentes **relevantes**.

**Descendentes relevantes** são todos os descendentes não retirados, exceto os explicitamente excluídos do **escopo da versão** por `DEC-xxxx`. Tópicos `ADIADO` **são relevantes** e **bloqueiam** a aprovação, a menos que haja um `DEC` que os exclua da versão.

| Status agregado | Condição |
|---|---|
| `ND` | O próprio e **todos** os descendentes relevantes estão `ND`. |
| `DV` | Qualquer outro caso que não satisfaça as linhas abaixo (há trabalho em andamento ou desigual). |
| `DS` | O próprio e **todos** os descendentes relevantes estão, no mínimo, `DS`. |
| `AU` | O próprio e **todos** os descendentes relevantes estão, no mínimo, `AU`, **e** a auditoria de completude, a de deduplicação e a de consistência hierárquica foram aprovadas no **escopo do nó**. |
| `AP` | O próprio e **todos** os descendentes relevantes estão `AP`, e há `DEC` de aprovação do nó. |

**Regras:**

- Uma grande área só pode ser `AP` quando **suas subdivisões relevantes** tiverem sido verificadas (ou seja, auditadas e aprovadas).
- O agregado é **sempre o mínimo** do conjunto. Ele nunca é editado à mão.
- O **percentual de cobertura** (quantos nós por estado) acompanha o agregado, para dar visibilidade ao progresso intermediário.

### 10.4. Tópicos adiados

Um tópico só é adiado por **registro** `ADI-xxxx`, contendo: ID, motivo, condição de retomada e responsável. Adiar **não** é omitir: o tópico mantém o estado `ND` ou `DV` com a flag `ADIADO` e permanece visível nos checkpoints (14).

### 10.5. Registro de progresso

- O **status próprio** de cada nó é o campo `st=` da sua linha no índice. Ele é a **fonte de verdade** do progresso e nunca é inferido do conteúdo de uma conversa.
- O **status agregado** (10.3) é calculado, e não armazenado.
- Versão da ficha, última auditoria e flags ficam no cabeçalho de cada ficha; adiamentos continuam registrados como `ADI` (10.4).
- Não há arquivo de progresso separado.

---

## 11. Fontes, verificação e atualização

### 11.1. Hierarquia de fontes

| Prioridade | Tipo de fonte | Uso |
|---|---|---|
| 1 | **Documentação oficial** | Comportamento, API, versões, limites, licenças de tecnologias. |
| 2 | **Repositórios oficiais** | Código, versões, histórico de mudanças, issues, licenças. |
| 3 | **Artigos científicos originais** | Resultados, algoritmos, provas, estado da arte. |
| 4 | **Padrões e especificações** | Definições normativas e interoperabilidade. |
| 5 | **Publicações técnicas de organizações reconhecidas** | Relatórios, livros brancos, blogs técnicos de equipes de engenharia, livros-texto. |
| 6 | **Outras fontes especializadas** | Apoio, nunca fonte única de uma afirmação crítica. |

**Regras de uso:**

1. Dentre as fontes disponíveis, usa-se a de **maior prioridade** que cubra a afirmação.
2. Afirmações só presentes em fontes de prioridade 5 ou 6 exigem **confirmação cruzada** em **ao menos duas** fontes independentes, ou recebem `[I]` ou `[N]`.
3. Conflitos entre fontes são **registrados** na ficha, com as fontes e a decisão.

### 11.2. Estatuto epistêmico

| Marca | Significado | Quando usar |
|---|---|---|
| *(sem marca)* | **Conhecimento consolidado:** estável e amplamente aceito (definições, teoremas, algoritmos clássicos, história bem estabelecida). | Padrão para conteúdo estável. Dispensa verificação por ciclo. |
| `[V]` | **Verificado:** confirmado em fonte consultada, com a fonte e a data. | **Obrigatório** para versões, APIs, limites, preços, datas de lançamento, recursos de produtos, resultados numéricos de benchmarks, estado da arte, licenças, existência de ferramentas recentes. |
| `[I]` | **Inferência:** conclusão derivada, que **DEVE** declarar a base. | Quando o conteúdo é uma dedução, uma síntese ou uma estimativa. |
| `[N]` | **Não verificado:** não foi possível confirmar na data. | Quando a sessão não consegue consultar fontes (11.6) ou a fonte é insuficiente. |
| `[?]` | **Incerto ou disputado:** há desacordo ou dúvida sobre a existência ou a natureza. | Itens incluídos por precaução (1.4) ou com consenso ausente. |

**Regras:**

1. **Todo** conteúdo `[V]`, `[I]`, `[N]` ou `[?]` é marcado **explicitamente**. O restante é lido como consolidado.
2. Uma ficha com `[N]` em **campo obrigatório** de uma tecnologia **NÃO PODE** ser `Auditada`.
3. Resultados numéricos (benchmarks, tamanhos, custos) são sempre `[V]` com fonte e data, ou ficam de fora.
4. **Nunca** se apresenta uma inferência ou uma lembrança como verificada.

### 11.3. Política de pesquisa

1. **Quando pesquisar:** (a) ao desenvolver qualquer tecnologia de volatilidade `ALT` ou `MED`; (b) ao desenvolver qualquer tópico `FRO` ou de importância `EME`; (c) ao incluir um item de nicho ou desconhecido; (d) ao atualizar dados vencidos; (e) ao citar recursos; (f) sempre que uma afirmação específica e checável não puder ser dada com certeza.
2. **Como pesquisar:** consultas curtas e específicas; priorizar as fontes de 11.1; abrir a fonte original em vez de se limitar a trechos de resultados; registrar a data de acesso.
3. **Como registrar:** cada verificação grava `fonte_verificacao`, `verificado_em` e `versao_ref` (6.5).
4. **Dados ambíguos ou conflitantes:** registrar o conflito e adotar a fonte de maior prioridade, indicando a incerteza.
5. **Direitos autorais:** parafrasear, citar trechos curtos apenas quando indispensável, e **nunca** reproduzir documentação extensa ou textos protegidos (6.3, regra anticópia).
6. **Proibido:** inventar fontes, DOI, identificadores, URLs, nomes de produtos, funcionalidades ou versões.

### 11.4. Formato de citação de fonte

```
SRC-0000 | <tipo: DOC|REPO|ART|PAD|PUB|OUT> | <autor/org> | <título> | <ano/versão> | <URL/DOI> | acessado: AAAA-MM-DD
```

Fichas citam a fonte por `SRC-xxxx` (opcional) ou em linha com o mesmo conjunto de campos. O `Registro de Fontes` (15) é opcional, mas **recomendado** quando uma fonte é reutilizada em muitas fichas.

### 11.5. Atualização contínua

- A janela de validade por volatilidade está em 6.5.
- O **Registro de Tecnologias** indica as fichas vencidas. Cada sessão de desenvolvimento **DEVERIA** começar listando as vencidas da subárvore que possui.
- A auditoria de atualização tecnológica (12.4) é o mecanismo formal de revalidação.

### 11.6. Declaração de limitações de verificação

Quando uma sessão **não** puder consultar fontes (sem acesso à internet ou a ferramentas), ela **DEVE**:

1. declarar a limitação no cabeçalho da entrega e no checkpoint;
2. marcar como `[N]` ou `NV` tudo que dependa de verificação (11.2);
3. **NÃO** preencher com valores lembrados dados que a política exige verificar (versões, limites, preços, benchmarks, recursos recentes);
4. registrar um `LAC-xxxx` por lote de itens não verificados, para posterior verificação.

O conhecimento de um modelo tem uma data de corte e **pode conter imprecisões**. Isso é especialmente verdadeiro para tecnologias de volatilidade `ALT` e para tópicos `FRO`.

---

## 12. Auditorias

### 12.1. Regras gerais

| # | Regra |
|---|---|
| A1 | Há **cinco modalidades obrigatórias**: completude disciplinar, deduplicação, consistência hierárquica, atualização tecnológica e auditoria global. |
| A2 | Toda auditoria gera um relatório `AUD-xxxx` com: escopo (IDs), modalidade, data, auditor, método, achados (com severidade), resultado e ações. O relatório fica em `estado.md` enquanto tiver ações abertas; depois, no histórico do git. |
| A3 | **Independência.** O auditor **DEVERIA** ser uma **sessão distinta** da do autor, sem acesso ao raciocínio de desenvolvimento, e operando só sobre os artefatos escritos, em modo de revisão adversarial. Se isso for impossível, a auditoria é rotulada `não-independente`: ela pode levar o escopo a `AU`, mas a promoção a `AP` exige revisão adicional do responsável pelo projeto. |
| A4 | **Severidades** na tabela abaixo. |
| A5 | **Aprovação padrão:** zero defeitos **críticos**, zero **maiores** sem `DEC` ou `ADI`, e defeitos **menores** registrados com ação. Cada modalidade acrescenta critérios próprios. |
| A6 | **Amostragem.** As verificações **estruturais** (IDs, tipos, campos obrigatórios, ciclos) são feitas sobre **100%** do escopo. As verificações **qualitativas** usam amostra estratificada de **no mínimo 25%** dos tópicos, incluindo **todos** os tópicos `FRO`, `EME`, os com defeito anterior e os recém-alterados. |
| A7 | Todo defeito é corrigido e **reauditado** no mesmo escopo antes da aprovação. |

| Severidade | Definição | Exemplos |
|---|---|---|
| **Crítico** | Compromete a integridade do projeto. | ID duplicado ou reutilizado; ciclo em `PRE`; tecnologia inexistente; referência bibliográfica fabricada; órfão; classificação ausente. |
| **Maior** | Compromete a utilidade ou a precisão do conteúdo. | Lacuna relevante; duplicação não justificada; classificação incoerente; verificação vencida; omissão sem justificativa válida. |
| **Menor** | Não compromete o conteúdo. | Formatação, terminologia, grafia, ordem. |

### 12.2. Auditoria de completude disciplinar (`AUD-COMP`)

| Item | Definição |
|---|---|
| **Objetivo** | Verificar se uma área ou subárea cobre o seu escopo, sem lacunas relevantes. |
| **Gatilho** | Ao concluir a subárea em `DS`; antes de `AU`; a cada versão do índice. |
| **Procedimento** | (1) Montar o **UR** da área (1.5) com ao menos **cinco fontes independentes** de naturezas distintas (por exemplo, dois livros-texto ou handbooks, uma ementa de curso, uma documentação ou padrão, um survey ou taxonomia de conferência). Se a área tiver menos fontes, documentar. (2) **Mapear** cada item do UR a um nó ou a um `EXC-xxxx`. (3) Percorrer as **dimensões de verificação** abaixo. (4) Executar o **teste de ponta a ponta**. (5) Registrar `LAC-xxxx` para cada lacuna. |
| **Dimensões** | Conceitos; técnicas e métodos; tecnologias; aplicações; limitações e modos de falha; diagnóstico; desempenho e custo; segurança, privacidade e ética; fronteira e problemas em aberto; competências humanas relacionadas; pré-requisitos; interdisciplinaridade. |
| **Teste de ponta a ponta** | Formular **cinco cenários-problema** representativos do escopo. Para cada um, verificar se **todo conhecimento necessário** à solução está rastreável a nós da área ou referenciado. |
| **Critérios de aprovação** | (a) Cobertura do UR **≥ 95%**, e **100%** dos itens nucleares. (b) Nenhuma dimensão vazia sem justificativa válida. (c) Os cinco cenários-problema são rastreáveis. (d) **Zero** `LAC` críticas abertas, e maiores só com `ADI` ou `DEC`. |

### 12.3. Auditoria de deduplicação (`AUD-DUP`) e de consistência hierárquica (`AUD-HIE`)

As duas partes são modalidades **distintas**. Elas aparecem juntas apenas por proximidade de método.

**Deduplicação (`AUD-DUP`)**

| Item | Definição |
|---|---|
| **Objetivo** | Garantir que cada conhecimento tenha um único lar e que as sobreposições sejam legítimas e registradas. |
| **Procedimento** | (1) Listar nomes, aliases e grafias em inglês e detectar colisões. (2) Comparar definições de nós de mesma natureza e de áreas distintas. (3) Aplicar o teste da substituição (7.3) aos pares suspeitos. (4) Verificar que cada nó tem **um** lar. (5) Verificar que o conteúdo geral **não** foi desenvolvido fora do lar. (6) Conferir o registro `SOB`. |
| **Critérios de aprovação** | **Zero** duplicações não justificadas; **100%** das sobreposições legítimas com `SOB-xxxx`; nenhum nó `TCN` duplicado; homônimos todos desambiguados. |

**Consistência hierárquica (`AUD-HIE`)**

| Item | Definição |
|---|---|
| **Objetivo** | Garantir a integridade formal da estrutura, dos IDs, das classificações e das relações. |
| **Procedimento (100% do escopo)** | (1) **IDs** válidos pelos validadores do Anexo A, únicos, sem reuso de retirados. (2) **Pai existente** para todo nó. (3) **Contadores** `prox_filho` coerentes. (4) **Campos obrigatórios** presentes (tipo, classificações, lar, status). (5) **Coerência de tipo** (`ORG` sem classificação própria; `TCN` com campos de FT; `CSU` com `APLICA-SE-EM`). (6) **Nomenclatura** (3.4). (7) **Ciclos** no grafo `PRE`. (8) **Referências**: todo destino existe ou está em `XR`; nenhuma aponta para ID retirado sem redirecionamento. (9) **Relações simétricas** geradas corretamente. (10) **Agregados** de status consistentes (10.3). (11) **Nós proibidos** ausentes (N10). (12) **Largura** dos nós (3.3). |
| **Critérios de aprovação** | **Zero** violações críticas ou maiores; menores registrados. |

### 12.4. Auditoria de atualização tecnológica (`AUD-TEC`)

| Item | Definição |
|---|---|
| **Objetivo** | Garantir que as tecnologias catalogadas existam, estejam classificadas corretamente e tenham informação vigente. |
| **Gatilho** | No desenvolvimento de tecnologias; periodicamente, conforme a volatilidade (6.5); antes de `AU` e de `AP`; a cada versão do índice. |
| **Procedimento** | (1) Selecionar as fichas `TCN` do escopo. (2) **Verificar existência** e nome oficial em fonte primária. (3) **Reconferir** versão, licença, maturidade e estado (ativa, legada, descontinuada). (4) **Checar janelas** de validade (6.5). (5) Conferir que dados exigidos como `[V]` têm fonte e data. (6) Identificar **substituições** e tecnologias novas relevantes não catalogadas (e abrir `LAC`). (7) Verificar `ALTERNATIVA-A` e `substituida_por`. |
| **Amostragem** | **100%** das tecnologias `ALT` e `MED` no escopo; amostra estratificada de **no mínimo 25%** das `BAI`. |
| **Critérios de aprovação** | (a) **100%** das fichas `ALT` e `MED` dentro da janela de validade. (b) **Zero** tecnologias inexistentes ou com nome incorreto. (c) **Zero** campos obrigatórios `[N]` ou `NV`. (d) Maturidade coerente com 6.4. (e) Fontes de prioridade 1 a 4 para os dados críticos. |

### 12.5. Auditoria global (`AUD-GLB`)

| Item | Definição |
|---|---|
| **Objetivo** | Verificar a coerência do conjunto, entre áreas e ao longo do tempo. |
| **Gatilho** | Antes de cada **versão do índice** ser promovida; ao fim de cada bloco de áreas; antes da consolidação final (marco). |
| **Procedimento** | (1) Reexecutar as quatro auditorias anteriores sobre o escopo global. (2) Examinar **lacunas interáreas** (interdisciplinaridade, tecnologias transversais, fluxos de ponta a ponta). (3) Comparar a **classificação do mesmo conceito** em áreas distintas. (4) Conferir a **consistência terminológica** com o glossário. (5) Verificar a **proporção** e a profundidade entre áreas, para evitar deriva (17). (6) Verificar a **aderência aos 12 princípios**. (7) Executar o **teste de continuidade a frio**: fornecer a especificação, o índice, os registros e o último checkpoint a uma sessão nova, e conferir se ela consegue retomar sem perguntas e sem inconsistências. |
| **Critérios de aprovação** | (a) As quatro auditorias anteriores aprovadas no escopo global. (b) **Zero** inconsistências de classificação do mesmo conceito sem justificativa. (c) **Zero** lacunas interáreas críticas. (d) Teste de continuidade a frio **aprovado**, ou seja, retomada sem perda e com os mesmos IDs, estados e decisões. |

### 12.6. Relação entre auditorias e estados

| Para chegar a | São necessárias |
|---|---|
| `AU` de uma **ficha** | `AUD-HIE` (estrutural) e `AUD-DUP` sobre a ficha; `AUD-TEC` se `TCN`, `FRO` ou `EME`. |
| `AU` de uma **subárea ou área** | `AUD-COMP`, `AUD-DUP` e `AUD-HIE` no escopo; `AUD-TEC` para as tecnologias do escopo. |
| `AP` | `AU` + aprovação formal (10.1, P4). |
| **Promoção de versão do índice** | `AUD-GLB`. |

---

## 13. Critérios mínimos de qualidade

### 13.1. Definição de "desenvolvida" (lista de verificação)

Uma subárea somente é considerada **desenvolvida** (`DS`) quando **todos** os dez critérios abaixo forem satisfeitos. Cada critério tem um **teste verificável**.

| # | Critério | Teste verificável |
|---|---|---|
| Q1 | Os conceitos relevantes estão **identificados**. | Cada conceito do escopo tem nó (ou referência ao lar). O UR da área não deixa itens nucleares sem mapeamento. |
| Q2 | As subdivisões importantes estão **contempladas**. | Nenhum nó que viole os critérios de subdivisão (3.3) permanece não subdividido. |
| Q3 | Os fundamentos estão **explicados**. | Seções B e C preenchidas ou com omissão válida. |
| Q4 | As técnicas e os métodos relevantes estão **mapeados**. | Nós `MTD` para cada técnica do UR, com D preenchida. |
| Q5 | As aplicações estão **identificadas**. | Seção F preenchida; nós `CSU` quando houver peso próprio. |
| Q6 | As tecnologias pertinentes estão **catalogadas**. | Nós `TCN` com FT completa, ou referências `USA` ao lar. |
| Q7 | Os pré-requisitos estão **registrados**. | Relações `PRE` presentes e **sem ciclo**. |
| Q8 | As relações com outras áreas estão **documentadas**. | Seção G preenchida; `XR` abertos, se houver, registrados. |
| Q9 | As limitações e os conhecimentos avançados estão **contemplados**. | Hipóteses e limitações (D) e aprofundamento (H) preenchidos ou com omissão válida. |
| Q10 | **Não há duplicações** estruturais injustificadas. | `AUD-DUP` autoverificada: nenhum par suspeito sem `SOB` ou fusão. |

**A aprovação depende também de auditoria** (10.1, 12).

### 13.2. Requisitos mínimos por tipo de nó

| Tipo | Requisitos mínimos adicionais |
|---|---|
| `CNC` | Definição precisa; ao menos um exemplo; propriedades ou resultados centrais; limites de validade; relação com ML Engineering; ao menos um item em cada campo de J. |
| `MTD` | Formulação; hipóteses; complexidade (ou justificativa de omissão); modos de falha; condições de aplicabilidade; alternativas; ao menos uma implementação referenciada. |
| `TCN` | A FT completa (6.3), com `verificado_em` válido ou `NV` declarado. |
| `CSU` | Problema, restrições do contexto, relação `APLICA-SE-EM` com o lar, riscos e métricas de sucesso. |
| `CMT` | Critérios de desempenho observáveis; contextos de uso; indicadores de domínio. |
| `ORG` | Definição do escopo; **mapa completo dos filhos**; critério de pertença; relações com áreas vizinhas. |

### 13.3. Padrões de listagem e de redação

1. Listas de conceitos e tecnologias são **explícitas**. `etc.` e `e outros` **NÃO** são aceitos em fichas `DS` ou superiores.
2. Quando um conjunto é genuinamente **aberto** (novos membros surgem regularmente), a ficha o declara como **família aberta**, com o **critério de pertença** e a **data** da última enumeração.
3. Não se usam adjetivos de valor sem critério ("melhor", "moderno", "poderoso").
4. Todo termo técnico usado em uma ficha está no glossário ou é definido no seu lar.

### 13.4. Proibição de reduzir profundidade por restrições de execução

Restrições de **espaço, de tokens, de tempo ou de contexto** **NÃO** são motivo válido para reduzir a profundidade, omitir seções ou agrupar tópicos. Nessas situações, aplica-se 16.3 (parada limpa e continuação).

### 13.5. Antipadrões (defeitos recorrentes)

| Antipadrão | Defeito |
|---|---|
| Lista de "principais" sem critério | Viés de popularidade (1.3). |
| Nó que mistura teoria e ferramenta | Violação de 3.2, regra 1. |
| "Ver documentação oficial" no lugar de conteúdo | Omissão sem justificativa válida (9.4). |
| Repetição do mesmo conteúdo em duas áreas | Duplicação (7). |
| Versões, preços ou limites citados de memória | Violação de 6.5, item 5, e de 11.2. |
| Referência bibliográfica "plausível" não verificada | Defeito crítico (12.1). |
| Aumento de profundidade desigual entre áreas | Deriva de profundidade (17). |
| Nó `Outros` | Defeito maior (N10 e 7.8). |

---

## 14. Checkpoints e continuidade

### 14.1. Finalidade e regras gerais

O **checkpoint** preserva o estado do projeto entre conversas, sessões e diferentes LLMs. Ele **DEVE** ser suficientemente completo para que **outra LLM**, recebendo apenas os artefatos do projeto (15) e o checkpoint, continue o trabalho **sem perda de contexto** e **sem depender de nenhum raciocínio interno** de sessões anteriores.

O checkpoint é o conteúdo de `estado.md`, que também reúne as pendências, as lacunas (`LAC`), os adiados (`ADI`) e as referências cruzadas pendentes (`XR`). O arquivo descreve só o estado atual; as versões anteriores ficam no git, com tags `CP-xxxx` (DEC-0026 e DEC-0028).

| # | Regra |
|---|---|
| K1 | Todo trabalho que altera o estado do projeto **termina** com um checkpoint. |
| K2 | O checkpoint é **autossuficiente**: usa IDs, nunca referências do tipo "como discutido acima". |
| K3 | Cada checkpoint recebe um número sequencial `CP-xxxx` e aponta para o anterior. |
| K4 | O checkpoint descreve o **estado**, e **não** o raciocínio. Decisões e razões vão em `DEC-xxxx`. |
| K5 | O checkpoint **não contém conteúdo de fichas**. Ele aponta para os artefatos. |
| K6 | O checkpoint é emitido também **sob pedido** e **antes** de qualquer interrupção previsível. |
| K7 | Um checkpoint **incompleto ou inconsistente** é um defeito maior. A sessão seguinte **DEVE** começar validando-o (14.5). |

### 14.2. Campos obrigatórios

Os campos sobre fichas (**Áreas concluídas**, **Subáreas concluídas**, **Último ID desenvolvido** e **Próximo ID**) só são obrigatórios a partir da Parte 3.

| Campo | Conteúdo |
|---|---|
| **Projeto** | Nome do projeto. |
| **Checkpoint** | `CP-xxxx` e `CP` anterior. |
| **Data e sessão** | Data `AAAA-MM-DD`; identificação da sessão ou do modelo, se conhecida. |
| **Versão da especificação** | Por exemplo, `1.0.0`. |
| **Versão do índice** | Por exemplo, `0.3` (rascunho), `1.0-rc.1` ou `1.0.2`. |
| **Estado da numeração** | `Rascunho`, `Candidata` ou `Congelada` (com o `DEC` de congelamento). |
| **Áreas concluídas** | IDs de nível 1 cujo `status_agregado` é, no mínimo, `AU`, com o estado de cada uma. |
| **Subáreas concluídas** | IDs com `status_agregado` de, no mínimo, `DS`, e o estado. |
| **Último ID desenvolvido** | O último ID **cuja ficha está completa** na ordem de percurso (14.4). |
| **Próximo ID** | O próximo ID na ordem de percurso. |
| **Status** | Contagem de nós por estado (`ND`, `DV`, `DS`, `AU`, `AP`) e a subárvore em curso. |
| **Tópicos adiados** | Lista de `ADI-xxxx` abertos (ID, motivo, condição de retomada). |
| **Lacunas identificadas** | Lista de `LAC-xxxx` abertas, com severidade. |
| **Referências cruzadas pendentes** | Lista de `XR-xxxx` abertos. |
| **Decisões tomadas** | Os `DEC-xxxx` **desta sessão** (síntese) e o ponteiro para o registro completo. |
| **Próxima ação** | Uma ação **única, específica e executável** (por exemplo, "desenvolver a ficha 1.2.3 a partir da seção E"). |

### 14.3. Campos complementares recomendados

Eles aumentam a robustez da continuidade e a detecção de perdas.

| Campo | Conteúdo |
|---|---|
| **Subárvore possuída** | IDs que esta sessão pode editar (4.9). |
| **Propostas de tópico** | Novos nós propostos, aguardando alocação de ID. |
| **Fila de triagem** | Conhecimentos sem lar definido (7.8). |
| **Fichas vencidas** | Tecnologias com verificação expirada na subárvore. |
| **Sobreposições novas** | `SOB-xxxx` criados. |
| **Auditorias** | `AUD-xxxx` realizadas e seus resultados. |
| **Mudanças estruturais** | Lista de operações (4.5) com IDs, e tombstones criados. |
| **Contagens de controle** | Total de nós por nível, número de nós `TCN`, maior `prox_filho` por pai alterado. Servem para **detectar perda** de conteúdo. |
| **Limitações da sessão** | Por exemplo, "sem acesso à web", conforme 11.6. |
| **Artefatos necessários** | Lista de arquivos que a próxima sessão deve receber (15.1). |
| **Instruções de retomada** | Texto curto para a próxima sessão (14.5). |

### 14.4. Ordem de percurso, "último ID" e interrupção no meio de uma ficha

- A **ordem de percurso** é a **profundidade primeiro, na ordem editorial do índice** (`ord`, ou ordem numérica na ausência dele). O pai precede os filhos.
- **Último ID desenvolvido** = o último nó, nessa ordem, cuja ficha está `DS` ou superior. **Próximo ID** = o nó seguinte.
- Se a interrupção ocorrer **no meio** de uma ficha, o checkpoint registra o nó como `DV` e o **marcador de progresso**: `ficha <ID>: seções A–D completas; próxima: E`. A **última seção completa** é a unidade de retomada.
- Uma saída **truncada** (cortada pelo limite) é sinalizada e **a última seção incompleta é descartada e refeita**, e nunca continuada "de onde parou" no meio de uma frase.

### 14.5. Protocolo de retomada (nova sessão ou outra LLM)

A sessão que retoma **DEVE**:

1. **Receber** o pacote mínimo de continuidade (15.1).
2. **Validar** o pacote: versão da especificação e do índice compatíveis; o `CP` é o mais recente; as contagens de controle batem com o índice.
3. **Confirmar** ao responsável: o `CP` lido, a versão da especificação, o último ID e a próxima ação (em poucas linhas).
4. **Declarar** inconsistências e **parar** se houver conflito entre o checkpoint e os registros, sem "resolver" por palpite.
5. **Executar** a próxima ação, mantendo a profundidade e o formato do **trecho-âncora** (15.1).
6. **Encerrar** com um novo checkpoint.

Esse protocolo **não** depende de nenhum raciocínio interno de sessões anteriores. Distingue-se o **histórico escrito** (que é preservado e fornecido) de qualquer **estado interno** de raciocínio (que não é preservado nem recuperável).

### 14.6. Variantes

| Variante | Uso |
|---|---|
| **Checkpoint completo** | Todos os campos de 14.2 e 14.3. Obrigatório ao fim de cada etapa e de cada bloco de trabalho. |
| **Checkpoint compacto** | Apenas os campos de 14.2, com as listas resumidas a **contagens e IDs**. Permitido entre unidades de trabalho pequenas dentro de uma mesma sessão. |

### 14.7. Exemplo ilustrativo de checkpoint

> Os IDs e os valores abaixo são **fictícios** e servem apenas para mostrar o formato (0.4).

```markdown
## CHECKPOINT CP-0007  (anterior: CP-0006)
- **Projeto:** ML Engineering Encyclopedia
- **Data / sessão:** 2026-12-02 / sessão de desenvolvimento
- **Versão da especificação:** 1.0.0
- **Versão do índice:** 1.0.0 | **Numeração:** Congelada (DEC-0021)
- **Subárvore possuída:** 4.0 e descendentes
- **Áreas concluídas (≥ AU):** nenhuma
- **Subáreas concluídas (≥ DS):** 1.1 (DS), 1.2 (DS)
- **Último ID desenvolvido:** 1.2.5 (DS)
- **Próximo ID:** 1.2.6
- **Status (contagem de nós):** ND=830 | DV=1 | DS=41 | AU=0 | AP=0
- **Em andamento:** ficha 1.2.6: seções A–D completas; próxima: E (DV)
- **Tópicos adiados:** ADI-0004 (1.2.9: aguarda fonte; retomar após 1.2.8)
- **Lacunas abertas:** LAC-0017 (maior: dimensão "diagnóstico" vazia em 1.2)
- **XR pendentes:** XR-0031 (1.2.3 → ? [nome: ...], relação PRE)
- **Decisões desta sessão:** DEC-0022 (lar de <conhecimento> definido em 1.1.4)
- **Mudanças estruturais:** nenhuma
- **Contagens de controle:** nível1=15 | nível2=… | nível3=… | TCN=… (conferir com o índice)
- **Limitações da sessão:** sem acesso à web; tecnologias ALT marcadas NV
- **Artefatos necessários:** Especificação v1.0.0; Índice v1.0.0; Registro de Progresso; Registro de IDs Retirados; Registro de Decisões; Registro de Lacunas/Adiados/XR; Registro de Tecnologias; Glossário; trecho-âncora 1.1.3
- **Próxima ação:** concluir a ficha 1.2.6 a partir da seção E; depois 1.2.7
```

---

## 15. Registros e artefatos do projeto

### 15.1. Pacote mínimo de continuidade

Para continuar o projeto em qualquer sessão, ou com qualquer LLM, o pacote são os **arquivos do repositório** (15.2) e, quando houver fichas, **um trecho-âncora**: uma ficha já aprovada ou de referência, que fixa a **profundidade e o formato esperados**, para evitar deriva de profundidade (17).

### 15.2. Registros

Os nomes de registro usados nesta especificação são nomes lógicos. Esta tabela indica onde cada um fica.

| Registro | Conteúdo mínimo por entrada | Onde fica |
|---|---|---|
| **Índice mestre** | Linha do índice (4.10) e `prox_filho` por pai. | `indice.md` |
| **Registro de IDs Retirados** | ID, último nome, data, motivo, destino, `DEC` (4.6). | `indice.md` (seção própria) |
| **Registro de Decisões** | `DEC-xxxx`, data, decisão, motivo, alternativas, impacto, autor, aprovador. | `decisoes.md` |
| **Registro de Relações** | Origem, relação, destino (7.2). | `relacoes.md` |
| **Registro de Sobreposições** | `SOB-xxxx`, IDs, critério (S1–S4), justificativa. | `relacoes.md` |
| **Registro de Tecnologias** | ID, nome, `classe_tec`, volatilidade (6.5). | `tecnologias.md` |
| **Glossário** | Termo, definição curta, ID do lar, aliases. | `glossario.md` |
| **Glossário de Desambiguação** | Termo homônimo, sentidos, ID de cada sentido. | `glossario.md` |
| **Registro de Fontes** (opcional) | `SRC-xxxx` e campos de 11.4; verificações de tecnologia. | `fontes.md` |
| **Universo de Referência e Exclusões do UR** | Item do UR e nós; `EXC-xxxx`, item, motivo. | `fontes.md` |
| **Registro de Lacunas** | `LAC-xxxx`, ID, descrição, severidade, plano, estado. | `estado.md` |
| **Registro de Adiados** | `ADI-xxxx`, ID, motivo, condição de retomada. | `estado.md` |
| **Registro de XR** | `XR-xxxx`, origem, destino pretendido, relação, motivo, estado. | `estado.md` |
| **Auditorias com ações abertas** | `AUD-xxxx` (12.1). | `estado.md` |

O progresso (10.5) é registrado no índice, e o histórico de checkpoints, no git: nenhum dos dois tem registro separado.

### 15.3. Organização física dos arquivos

- **Um arquivo para cada coisa**, atualizado no lugar, **sem versão no nome**. Os arquivos de 15.2 ficam na raiz.
- **Um arquivo por grande área** para as fichas (ficha FK e fichas descendentes), nomeado `AREA_<ID>_<slug>.md`.
- O **índice mestre** fica em arquivo próprio e é a única fonte de IDs.
- **Nenhum** arquivo de conteúdo **DEVERIA** ultrapassar um tamanho que uma sessão consiga reler integralmente. Quando ultrapassar, divide-se por subárea, e o nome do arquivo reflete o ID da subárvore.

---

## 16. Operação: fluxos, comandos e regras de sessão

### 16.1. Fluxo de desenvolvimento de um tópico

1. **Ler** o pacote mínimo (15.1), validar o checkpoint (14.5) e confirmar a subárvore possuída.
2. **Selecionar** o nó pela ordem de percurso (14.4).
3. **Aplicar** a árvore de decisão (7.7) e conferir o lar, o tipo e as classificações no índice.
4. **Pesquisar** conforme a política (11.3) quando exigido.
5. **Redigir** a ficha pelo formato (9.2, 9.3), registrando omissões (9.4).
6. **Registrar** relações, `XR`, `SOB`, `LAC` e `ADI`.
7. **Autoverificar** com a lista de 13.1.
8. **Atualizar** o status (`DS` se aprovado na autoverificação) e o Registro de Progresso.
9. **Emitir** o checkpoint (14).

### 16.2. Unidade de trabalho

- A unidade padrão é **uma subárea**, ou um **pequeno conjunto de subáreas**, por mensagem.
- Se a unidade for grande demais para uma saída, **divide-se por nós** e nunca se reduz a profundidade (13.4).
- **Esforço de raciocínio.** `DEC-0002` fixa **High** como padrão para as expansões e **Max** para a construção do índice mestre.

### 16.3. Parada limpa e continuação

Se o limite de saída ou de contexto estiver próximo:

1. **Pára-se ao final de uma seção completa**, de preferência ao final de uma ficha.
2. **Emite-se** um checkpoint (completo se possível, compacto se necessário) com o marcador de progresso (14.4).
3. **Informa-se** exatamente o ponto de parada e o que falta.
4. Na continuação, **retoma-se** do último marco completo, **sem repetir** o que está pronto e **mantendo** o formato e a numeração.

### 16.4. Comandos de controle

Comandos em letras maiúsculas, para uso entre o responsável e a sessão:

| Comando | Efeito |
|---|---|
| `CONTINUAR` | Retoma a partir do último marco completo (16.3). |
| `RETOMAR <CP>` | Executa o protocolo de retomada (14.5) com o checkpoint indicado. |
| `CHECKPOINT` | Emite imediatamente o checkpoint completo. |
| `STATUS [ID]` | Mostra o status próprio e agregado, com a cobertura. |
| `DESENVOLVER <ID>` | Executa o fluxo de 16.1 para o nó. |
| `VERIFICAR <ID>` | Executa a verificação tecnológica (11.3) para o nó e atualiza `verificado_em`. |
| `AUDITAR <modalidade> <escopo>` | Executa a auditoria indicada (12). |
| `PROPOR <pai> <nome>` | Registra uma proposta de tópico (4.9). |
| `APROVO <ID ou escopo>` | Aprovação formal (4.4, 10.1). Apenas o responsável pelo projeto. |

### 16.5. Fluxo de mudança estrutural

1. Registrar a **proposta** (qual operação, 4.5; quais IDs; motivo).
2. Verificar o impacto: relações, fichas, `XR`, agregados.
3. Registrar `DEC-xxxx`.
4. Aplicar no **índice** (o Guardião, 4.9), criando os tombstones.
5. Redirecionar as referências.
6. Reexecutar a verificação estrutural (`AUD-HIE`) no escopo afetado.
7. Registrar no checkpoint.

---

## 17. Riscos de escala e mitigações

A enciclopédia pode chegar a **milhares de tópicos**. Os riscos abaixo são conhecidos, e cada um tem a mitigação nas regras indicadas.

| Risco | Descrição | Mitigação |
|---|---|---|
| **Duplicação** | O mesmo conhecimento aparece em áreas diferentes, com nomes ou definições distintas. | Lar canônico (7.1), teste da substituição (7.3), aliases e glossário de desambiguação (7.6), `AUD-DUP`. |
| **Inconsistência de IDs** | Colisões, reuso, renumeração, IDs inventados por fichas. | Autoridade única do índice (4.9), contadores `prox_filho` (4.2), tombstones (4.6), validadores (Anexo A), `AUD-HIE`. |
| **Concorrência** | Sessões paralelas criando IDs ou editando o mesmo nó. | Regra de partição por subárvore (4.9), propostas pelo checkpoint (14.3). |
| **Lacunas** | Omissões silenciosas. | UR e cobertura mensurável (1.5), `AUD-COMP`, teste de ponta a ponta, `LAC`. |
| **Conflitos de classificação** | A mesma coisa classificada de modos distintos. | Regras D1–D5, T1–T5, 5.2 e 5.4; `AUD-GLB` (comparação entre áreas). |
| **Perda de contexto** | A conversa se alonga e partes são perdidas, ou muda a LLM. | Estado externo em registros e checkpoints (14, 15), pacote mínimo, protocolo de retomada. |
| **Deriva de profundidade** | Cada sessão aprofunda de modo diferente ao longo do tempo. | Trecho-âncora (15.1), tabela de aplicabilidade (9.3), critérios mínimos (13), amostragem de `AUD-COMP`. |
| **Deriva terminológica** | Sinônimos e grafias divergentes. | Nome canônico e aliases (3.4), glossário, `AUD-GLB`. |
| **Deriva de formato** | Fichas fora do padrão. | Modelo único (9.2), `AUD-HIE`. |
| **Alucinação** | Ferramentas, versões, referências ou fatos inventados. | E2 (1.4), 11.2 a 11.6, 9.6 (recursos), `AUD-TEC`. |
| **Truncamento silencioso** | A saída é cortada e o corte passa despercebido. | Marcador de progresso (14.4), contagens de controle (14.3), parada limpa (16.3). |
| **Obsolescência** | Informação de tecnologia vencida. | Volatilidade e janelas (6.5), `⚠ VENCIDA`, `AUD-TEC`. |
| **Crescimento de tamanho** | Arquivos grandes demais para reler. | Divisão por subárvore (15.3). |
| **Viés de popularidade** | Foco em ferramentas na moda. | 1.3, 6.2 (T-B a T-F), `AUD-COMP`. |
| **Aprovações indevidas** | Estados promovidos sem evidência. | 10.1 (evidências), 12.1 (independência), P4 e P5. |
| **Gaveta** | Nós `Outros` acumulando conteúdo sem lar. | N10, 7.8, fila de triagem. |
| **Referências quebradas** | Destinos inexistentes ou retirados. | `XR` (7.9), redirecionamento (4.6), `AUD-HIE`. |

---

## 18. Governança da especificação e decisões iniciais

### 18.1. Versionamento da especificação

| Parte da versão | Quando muda | Exemplo |
|---|---|---|
| **MAJOR** (`X.0.0`) | Mudança que invalida artefatos existentes (formato de ID, de ficha, de estados). | `2.0.0` |
| **MINOR** (`1.X.0`) | Acréscimo compatível (novo campo opcional, nova tag, novo perfil). | `1.1.0` |
| **PATCH** (`1.0.X`) | Esclarecimento ou correção que não muda o comportamento. | `1.0.1` |

### 18.2. Como alterar a especificação

1. Registrar `DEC-xxxx` com a mudança, o motivo, o **impacto** sobre artefatos existentes e a **migração** necessária.
2. Obter **aprovação formal** do responsável pelo projeto.
3. Atualizar a versão e o **Histórico da especificação** (18.4).
4. Informar a nova versão no próximo checkpoint.

**Restrições.** Mesmo após uma mudança **MAJOR**, valem as regras R1 a R6 para os IDs **já congelados**. Uma mudança nunca autoriza a renumeração ou o reuso de IDs.

### 18.3. Registro inicial de decisões

Decisões extraídas do documento de continuidade e da Parte 1. Estas entradas **inauguram** o Registro de Decisões.

| ID | Decisão | Origem |
|---|---|---|
| `DEC-0001` | O projeto é executado em **múltiplas etapas**, e não em uma única solicitação. | Histórico, estratégia de execução |
| `DEC-0002` | **High** é o esforço padrão das expansões. **Max** é usado na construção inicial do índice mestre. | Histórico, avaliação da LLM |
| `DEC-0003` | A **especificação mestra** é produzida **antes** do índice. A construção foi separada em **Parte 1** (especificação) e **Parte 2** (índice). | Histórico e Parte 1 |
| `DEC-0004` | IDs numéricos, **únicos e estáveis**. | Histórico e Parte 1 |
| `DEC-0005` | Profundidade **sem limite artificial**. O índice mestre mira os **níveis 1, 2 e 3** como piso, sempre que aplicável. | Histórico, melhoria 8.1 |
| `DEC-0006` | Cada tópico tem **um lar canônico**, e as demais áreas o referenciam. | Histórico e Parte 1 |
| `DEC-0007` | Cada etapa termina com um **checkpoint**. | Histórico |
| `DEC-0008` | O progresso é preservado em **documentos externos**, e não na memória da conversa. | Histórico, continuidade |
| `DEC-0009` | O inventário é submetido a **auditorias** (cinco modalidades). | Histórico e Parte 1 |
| `DEC-0010` | O resultado final é **consolidado em Markdown**. | Histórico |
| `DEC-0011` | O conjunto de tags de natureza da Parte 1 **substitui** a lista de rótulos do histórico (mapeamento em 5.3, T5). | Parte 1 |
| `DEC-0012` | A enciclopédia é **descritiva**. Trilhas, cronogramas e matrizes de competências são artefatos **derivados** e posteriores. | Parte 1, restrições |

### 18.4. Histórico da especificação

| Versão | Data | Mudança |
|---|---|---|
| 1.0.0 | 2026-11-06 | Emissão inicial (Parte 1). |
| 1.1.0 | 2026-11-09 | **MINOR.** Incorpora a DEC-0019 (aprovada pelo responsável; data de aprovação informada por ele: 2026-11-10). 4.10 passa a definir o formato `- ↪ [→ ID-alvo] Nome-alvo · relação=REL · motivo=texto`, com o ID do nó-alvo (não um ID próprio), campo `relação` obrigatório e linha sem ID próprio; 4.8 esclarece o ID nas referências; A.3 acrescenta V15. Impacto: nenhum artefato existente usava o formato literal anterior (`- ↪ <ID da referência> → lar <ID do lar> · motivo=…`); o índice v0.1 já usava o formato adotado, portanto não há migração de dados. Classificada como MINOR (acréscimo do campo `relação` e formalização compatível). Alternativa considerada: PATCH 1.0.1 (esclarecimento). |
| 2.0.0 | 2026-12-01 | **MAJOR.** DEC-0028: estrutura de arquivos enxuta. 4.6 (IDs retirados no índice), 6.5 e C.6 (colunas do Registro de Tecnologias), 10.5 (progresso no `st=`, sem registro separado), 12.1 A2 (onde ficam os relatórios), 14.1 e 14.2 (checkpoint em `estado.md`; campos de ficha a partir da Parte 3) e 15 (pacote, localização dos registros e arquivos). Regras de IDs, modalidades de auditoria e critérios de qualidade inalterados. Nenhum ID ou nó muda. |

---

## Anexo A — Dicionário de códigos e validadores

### A.1. Dicionário de códigos

| Campo | Códigos |
|---|---|
| `tipo` | `ORG` Organizador · `CNC` Conceito · `MTD` Método · `TCN` Tecnologia · `CSU` Caso de uso/Aplicação · `CMT` Competência |
| `dom` | `BAS` Básico · `INT` Intermediário · `AVA` Avançado · `EXP` Especialista · `FRO` Fronteira da pesquisa |
| `imp` | `FUN` Fundamental · `CPL` Complementar · `ESP` Especializado · `EME` Emergente |
| `nat` | `MAT` · `EST` · `TEO` · `CMP` · `PRG` · `ENG` · `PRT` · `PSQ` · `ARQ` · `OPS` · `SEG` · `NEG` · `HUM` · `ITD` |
| `st` | `ND` Não iniciada · `DV` Em desenvolvimento · `DS` Desenvolvida · `AU` Auditada · `AP` Aprovada |
| `mat` (tecnologia) | `CON` Consolidada · `EME` Emergente · `EXP` Experimental · `LEG` Legada (com subflag `EOL`) |
| `volatilidade` | `ALT` · `MED` · `BAI` |
| `classe_tec` | `LNG` `BIB` `FWK` `API` `PRO` `FDV` `AMB` `SOP` `PEX` `TRI` `HWD` `CLD` `BDD` `ARM` `ORQ` `OBS` `DPL` `PAD` |
| `perfil` | `P-GEN` `P-PSQ` `P-OPS` `P-INF` `P-DAD` `P-GEA` `P-ARQ` `P-VRT:<setor>` |
| Relações | `PRE` `DEP` `APLICA-SE-EM` `IMPLEMENTADO-POR` `USA` `ALTERNATIVA-A` `ESPECIALIZA` `VER` `SOBREPÕE` |
| Estatuto epistêmico | *(sem marca)* consolidado · `[V]` verificado · `[I]` inferência · `[N]` não verificado · `[?]` incerto ou disputado |

Observação: o mesmo código pode aparecer em campos diferentes (por exemplo, `EME` em `imp` e em `mat`, `EXP` em `dom` e em `mat`). O **nome do campo** (`imp=`, `mat=`, `dom=`) desambigua.

### A.2. Expressões regulares dos IDs

```
ID de grande área (nível 1):   ^[1-9][0-9]*\.0$
ID de nível 2 em diante:       ^[1-9][0-9]*(\.[1-9][0-9]*)+$
ID de qualquer tópico:         ^([1-9][0-9]*\.0|[1-9][0-9]*(\.[1-9][0-9]*)+)$
DEC / LAC / ADI / XR / SOB / AUD / CP / SRC / EXC:   ^(DEC|LAC|ADI|XR|SOB|AUD|CP|SRC|EXC)-[0-9]{4,}$
```

Notas: os identificadores com prefixo usam **no mínimo quatro dígitos** e podem crescer (`DEC-10000`). A condição `.0` apenas no nível 1 é garantida pela segunda expressão, que exige segmentos ≥ 1.

### A.3. Regras de validação (verificáveis sem interpretação)

| # | Validação |
|---|---|
| V1 | Todo ID casa com a expressão do nível correspondente. |
| V2 | Nenhum ID aparece duas vezes no índice. |
| V3 | Todo nó de nível ≥ 2 tem o pai presente (ID sem o último segmento, ou `N.0` para o nível 2). |
| V4 | Nenhum ID do índice consta do Registro de IDs Retirados. |
| V5 | Para cada pai, `prox_filho` ≥ maior segmento final entre seus filhos (ativos e retirados). |
| V6 | Todo nó tem `tipo` válido. Nós `ORG` não têm `dom` nem `imp`. |
| V7 | Todo nó não `ORG` tem `dom`, `imp`, `nat` (com ao menos uma tag primária) e `lar`. |
| V8 | Todo `lar` aponta para um nó existente que seja o lar do próprio conhecimento (um conhecimento tem um só lar). |
| V9 | Todo destino de relação existe, ou consta de um `XR` aberto. |
| V10 | O grafo `PRE` é acíclico. |
| V11 | Nenhuma relação aponta para ID retirado sem redirecionamento. |
| V12 | Todo `TCN` tem `classe_tec`, `maturidade`, `volatilidade` e `verificado_em` (data ou `NV`). |
| V13 | Nenhum nome proibido (N10) e nenhum par de irmãos com o mesmo nome. |
| V14 | Status agregados coerentes com 10.3. |
| V15 | Toda linha de referência do índice segue o formato de 4.10 (DEC-0019): ID-alvo existente, nome igual ao do índice, `relação` com código de A.1 e `motivo` não vazio. *(acrescentada na v1.1.0)* |

---

## Anexo B — Glossário da especificação

| Termo | Definição |
|---|---|
| **Atômico (tópico)** | Nó que não deve ser subdividido por tratar de uma única unidade avaliável (3.3). |
| **Checkpoint** | Registro de estado que permite retomar o projeto sem perda (14). |
| **Congelamento** | Passagem da numeração ao regime append-only após aprovação formal (4.4). |
| **Contêiner** | Nó `ORG` que apenas organiza filhos. |
| **Guardião do índice** | Autoridade exclusiva de criação de IDs (4.9). |
| **Lar canônico** | Localização oficial única de um conhecimento (7.1). |
| **Maturidade tecnológica** | Estado de uma tecnologia: Consolidada, Emergente, Experimental ou Legada (6.4). |
| **Nível de domínio** | Exigência do conteúdo central do tópico (5.1). |
| **Importância profissional** | Papel do conhecimento na profissão (5.2). |
| **Perfil de referência** | Especialização profissional contra a qual a importância é avaliada (5.2). |
| **Sobreposição legítima** | Presença justificada e registrada de conteúdo semelhante em dois nós (7.4). |
| **Status próprio / agregado** | Estado da ficha do nó / estado calculado com os descendentes (10.3). |
| **Tombstone** | Registro permanente de um ID retirado (4.6). |
| **Trecho-âncora** | Ficha de referência que fixa o nível de profundidade esperado (15.1). |
| **Universo de Referência (UR)** | Conjunto de fontes usadas para aferir a cobertura de uma área (1.5). |
| **Volatilidade** | Velocidade de mudança de uma informação, que define a janela de validade (6.5). |

---

## Anexo C — Modelos de registro

### C.1. Entrada do Registro de IDs Retirados

```
| ID | Último nome | Data | Motivo | Destino | DEC |
|----|-------------|------|--------|---------|-----|
| 0.0.0 | <nome> | AAAA-MM-DD | MOVIDO | 0.0.0 | DEC-0000 |
```

### C.2. Entrada do Registro de Decisões

```
DEC-0000 | AAAA-MM-DD | <decisão> | <motivo> | <alternativas consideradas> | <impacto> | autor: <...> | aprovador: <...>
```

### C.3. Entrada do Registro de Lacunas, Adiados e Referências Pendentes

```
LAC-0000 | <ID ou área> | <descrição> | severidade: Crítica|Maior|Menor | plano: <...> | estado: aberta|em andamento|fechada
ADI-0000 | <ID> | <motivo> | condição de retomada: <...> | estado: aberto|retomado
XR-0000  | origem: <ID> | destino: <ID ou nome> | relação: <PRE|DEP|...> | motivo: <...> | estado: aberta|resolvida
```

### C.4. Entrada do Registro de Sobreposições

```
SOB-0000 | <ID A> ↔ <ID B> | critério: S1|S2|S3|S4 | justificativa: <...> | DEC: <opcional>
```

### C.5. Relatório de auditoria

```
AUD-0000 | modalidade: COMP|DUP|HIE|TEC|GLB | escopo: <IDs> | data: AAAA-MM-DD | auditor: <...> | independente: sim|não
Método: <resumo>
Achados: (severidade, ID, descrição, ação)
Resultado: APROVADA | REPROVADA | APROVADA COM RESSALVAS (registrar DEC/ADI)
Reauditoria necessária: sim|não
```

### C.6. Entrada do Registro de Tecnologias

```
| ID | Nome | classe_tec | Volatilidade |
|----|------|-----------|--------------|
```

### C.7. Proposta de tópico

```
PROPOSTA | pai: <ID> | nome: <...> | tipo: <...> | motivo: <...> | proponente: <sessão> | estado: pendente|aceita (ID alocado)|rejeitada
```

---

*Fim da Especificação Mestra v2.0.0.*
