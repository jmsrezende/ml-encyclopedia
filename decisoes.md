# Registro de Decisões

Versão 0.5 · 2026-12-01 · alterações desta versão: DEC-0028 e DEC-0029 aprovadas; DEC-0027 substituída (detalhes no fim). Nenhuma outra decisão mudou de estado. Nomes de arquivo citados em entradas anteriores são os da época.

## Decisões da Parte 1 (especificação v1.0.0, aprovada)

| ID | Decisão | Origem |
|---|---|---|
| DEC-0001 | Execução em múltiplas etapas | Especificação 18.3 |
| DEC-0002 | Esforço High nas expansões; Max na construção do índice mestre | Especificação 18.3 |
| DEC-0003 | Especificação antes do índice (Parte 1 e Parte 2) | Especificação 18.3 |
| DEC-0004 | IDs numéricos únicos e estáveis | Especificação 18.3 |
| DEC-0005 | Profundidade sem limite artificial; índice mira níveis 1 a 3 como piso | Especificação 18.3 |
| DEC-0006 | Um lar canônico por tópico; demais áreas referenciam | Especificação 18.3 |
| DEC-0007 | Cada etapa termina com checkpoint | Especificação 18.3 |
| DEC-0008 | Progresso em documentos externos | Especificação 18.3 |
| DEC-0009 | Cinco auditorias | Especificação 18.3 |
| DEC-0010 | Consolidação final em Markdown | Especificação 18.3 |
| DEC-0011 | Tags de natureza da Parte 1 substituem rótulos do histórico | Especificação 18.3 |
| DEC-0012 | Enciclopédia descritiva; trilhas e roadmaps são derivados posteriores | Especificação 18.3 |

## Decisões propostas na Parte 2 (aguardam ratificação do responsável pelo projeto)

| ID | Decisão | Motivo | Estado |
|---|---|---|---|
| DEC-0013 | A versão do índice é 0.1 (Rascunho); a numeração não está congelada | O prompt da Parte 2 exige que a numeração permaneça não congelada até a aprovação formal (4.4) | proposta |
| DEC-0014 | Tecnologias e conceitos recebem nós distintos; tecnologias aparecem apenas no lar da disciplina onde seu papel principal é definido, e as demais áreas as referenciam | Aplicação de 3.5, 6.6 e 7.1 | proposta |
| DEC-0015 | Tópicos de fronteira e emergentes são representados por classificação (dom=FRO, imp=EME, mat=EME ou EXP) em seus lares naturais, sem uma grande área própria | Evita lares duplicados; a visão derivada é gerada por filtro | proposta |
| DEC-0016 | IA simbólica, busca e planejamento formam a grande área 34.0, criada por análise de lacunas do UR (Russell e Norvig; CS2023) | Primeira passagem do mapeamento do UR não encontrou lar para busca, planejamento e raciocínio automático | proposta |
| DEC-0017 | Descrições de escopo foram escritas para todos os nós ORG de nível 1 e 2; nós de nível 3 em diante têm nomes autoexplicativos e só recebem descrição quando necessário | Equilíbrio entre clareza de escopo e a restrição desta etapa contra expansão didática | proposta |
| DEC-0018 | A classificação inicial de dom, imp e nat é herdada de grupos e ajustada por exceção; é uma proposta sujeita à revisão ficha a ficha | Escala do índice | proposta |
| DEC-0019 | Formato adotado para a linha de referência: "- ↪ [→ ID-alvo] Nome-alvo · relação=REL · motivo=texto"; linhas de referência não recebem ID próprio. O ID entre colchetes é o **ID do nó-alvo**, não um ID independente; o campo `relação` é mantido e obrigatório. | Interpretação de 4.10 e 4.8; resolve LAC-0008 | **aprovada** pelo responsável do projeto (data informada por ele: 2026-11-10); incorporada na Especificação v1.1.0 |
| DEC-0020 | Nós de família tecnológica são admitidos em categorias de baixa relevância decisória e sinalizados por LAC para refino | Equilíbrio entre abrangência e granularidade (6.3) | proposta |
| DEC-0021 | O Registro de Relações é produzido como registro complementar (relações de 7.2 e referências de 7.9) | Evita relações implícitas e permite validação de ciclos e de destinos | proposta |
| DEC-0022 | As auditorias desta etapa são internas e não independentes (12.1, A3) | O autor do índice executou as auditorias; a independência depende de nova sessão | proposta |
| DEC-0023 | A importância FUN foi calibrada por regra: só nós BAS, ou INT em grupos centrais, a mantêm; nós AVA, EXP e FRO recebem no máximo CPL | A herança por grupo inflava FUN; a regra é uma proposta, sujeita a revisão por ficha | proposta |
| DEC-0024 | Nós ORG que ficariam com um único filho são fundidos ao filho (3.3, heurística de largura); o rótulo do pai passa a apontar para o filho | Evita níveis sem função organizacional; a lista dos nós fundidos está no registro de construção | proposta |
| DEC-0025 | Computação gráfica e renderização (14.x), interação humano-computador (31.x), frameworks de API (25.x), planilhas (8.x) e simulação baseada em agentes (33.x) foram acrescentados após a primeira passagem do mapeamento do UR | Lacunas identificadas em CS2023 e em Szeliski; correção aplicada na versão 0.1 | proposta |

`DEC-0013` e as seguintes são do autor; a aprovação formal da especificação v1.0.0 pelo responsável do projeto consta do prompt da Parte 2 ("APROVO A ESPECIFICAÇÃO v1.0.0").

## Atualizações da Fase 2B

### DEC-0019: aprovada

- **Decisão:** linha de referência `- ↪ [→ ID-alvo] Nome-alvo · relação=REL · motivo=texto`; sem ID próprio; o ID é o do nó-alvo; `relação` mantido e obrigatório.
- **Aprovação:** pelo responsável do projeto, na instrução da Fase 2B, com a data informada por ele de 2026-11-10. A data de execução da sessão é 2026-11-09 (data do sistema): a divergência é registrada, sem alterar a data informada.
- **Efeito normativo:** Especificação Mestra v1.1.0 (MINOR): 4.10, 4.8, A.3 (V15) e 18.4. Justificativa do MINOR: acrescenta o campo obrigatório `relação` e formaliza o formato, de forma compatível; nenhum artefato conforme ao literal anterior existia (o índice v0.1 já usava o formato adotado). PATCH 1.0.1 seria a alternativa de classificação.
- **Impacto e migração (18.2):** Índice (cabeçalho e linhas ↪ revisadas na Fase 2B), Registro de Relações (seção de ↪), validador (`X-REF-FORMATO` passa a verificar a conformidade ao formato aprovado e a consistência entre 4.10 e este registro). Sem renumeração.
- **Limite:** esta aprovação não ratifica nenhuma outra DEC. DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025 permanecem propostas.

## Decisões posteriores à Fase 2B

| ID | Data | Decisão | Motivo | Estado |
|---|---|---|---|---|
| DEC-0026 | 2026-12-01 | Há um único arquivo de checkpoint, que descreve o mais recente; as versões anteriores, a partir do CP-0004, ficam no git. A numeração `CP-xxxx` continua | Versionamento pelo git, sem um arquivo por checkpoint | **aprovada** pelo responsável do projeto (`APROVO DEC-0026`) |
| DEC-0027 | 2026-12-01 | Corrigir o campo "Arquivo" do cabeçalho da especificação para `ML_Engineering_Encyclopedia_Especificacao_Mestra.md`, como PATCH 1.1.1, com entrada em 18.4 | O campo ainda cita o nome com sufixo `_v1.1.0`, que não existe. Alterar a especificação exige DEC e aprovação formal (18.2) | substituída pela DEC-0028 |

- **DEC-0026, impacto e migração:** `checkpoints/ML_Engineering_Encyclopedia_Checkpoint_CP-0004.md` dá lugar a `ML_Engineering_Encyclopedia_Checkpoint.md`; o CP-0004 é recuperável pela tag git `CP-0004`. A especificação não muda: a seção 14 e 15.1 não exigem um arquivo por checkpoint.
- **DEC-0027, impacto e migração:** só o cabeçalho e 18.4 da especificação; nenhum comportamento muda e não há migração.

## Estrutura enxuta (2026-12-01)

Aprovação das duas decisões pelo responsável do projeto: "aprovadas", em resposta ao pedido `APROVO DEC-0028 e DEC-0029`.

### DEC-0028: estrutura enxuta e Especificação 2.0.0 (**aprovada**)

- **Decisão:** o projeto passa a ter `CLAUDE.md`, `especificacao.md`, `indice.md`, `estado.md`, `decisoes.md`, `relacoes.md`, `tecnologias.md`, `glossario.md`, `fontes.md`, `validar.py`, `esperado.json` e `.gitattributes`, todos na raiz e sem versão no nome. `estado.md` substitui o nome de arquivo usado na DEC-0026. A DEC-0027 fica substituída.
- **Motivo:** eliminar cópias, registros vazios e relatórios de etapas encerradas.
- **Alternativas:** manter os 27 arquivos; classificar a emenda como MINOR.
- **Impacto e migração (18.2):** emendas em 4.6, 6.5, 10.5, 12.1, 14.1, 14.2, 15, C.6, cabeçalho, 18.4 e rodapé. O conteúdo útil foi migrado antes das remoções; o anterior está na tag git `CP-0005`. Nenhum ID ou nó muda. MAJOR, porque registros antes exigidos deixam de existir naquele formato (18.1). A pendência DA-11 (classificação da 1.1.0) deixa de precisar de decisão.

### DEC-0029: listas que não existem mais (**aprovada**)

- **Decisão:** encerrar sem execução, mantendo o índice como está: DA-01 (112 subdivisões de confiança média), DA-03 (5 fusões e 3 reposicionamentos), DA-04 (23 conversões em referência), DA-05 (propostas de sobreposições, novas relações e outras mudanças amplas), DA-07 (reorganização das áreas 16 e 34 e refinamentos associados), OP-05 (relações e sobreposições a reposicionar) e OP-08 (linhas novas do glossário de desambiguação).
- **Motivo:** os originais não estão disponíveis e os documentos do repositório não bastam para executar os itens.
- **Impacto:** fusões e reposicionamentos deixam de bloquear a aprovação do índice. Encerrar não significa que o índice foi revisado nesses pontos; granularidade segue em LAC-0016 e classificação em LAC-0003. Proposta futura exige nova análise; após o congelamento vale 4.5.
- **Não decide:** 22.1.2.1 a 22.1.2.4, a direção de APLICA-SE-EM nem as DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025.

## Premissas adotadas

- **P-01** Os nós de nível 4 em diante agregam por vezes uma família de técnicas ou produtos (nome composto ou lista entre parênteses); a subdivisão está registrada como lacuna
- **P-02** A importância (imp) é avaliada no perfil-base P-GEN; exceções por perfil ficam para as fichas
- **P-03** O estado (st) de todos os nós é ND: o índice não contém fichas de conteúdo
- **P-04** As descrições dos nós têm função apenas de delimitação de escopo
- **P-05** Tecnologias com mat e v atribuídos por grupo; apenas as verificadas em fonte nesta sessão têm ver com data, as demais ver=NV
- **P-06** Os IDs refletem a ordem de criação no índice (4.2) e não uma ordem pedagógica nem de importância
- **P-07** Referências bibliográficas marcadas NV foram citadas de memória e servem somente como parte do UR; precisam ser verificadas antes de uso em fichas
