# ML Engineering Encyclopedia

Um mapa hierárquico dos conhecimentos de **Machine Learning Engineering**, dos fundamentos à fronteira da pesquisa.

É um projeto pessoal, feito por curiosidade e com ajuda de um assistente de IA. O produto principal é o [índice](indice.md): **3.688 tópicos** em 34 grandes áreas, com 234 relações entre eles.

**Estado:** índice **1.0.0**, com IDs congelados. Ainda não há textos sobre os tópicos (fichas); eles são opcionais e serão escritos sob demanda.

## Interface visual

**[Abrir no navegador](https://jmsrezende.github.io/ml-encyclopedia/)**: navegue pelo índice, busque tópicos e marque aqueles com que já está familiarizado. Cada marcação vale só para o próprio tópico. Também é possível baixar o repositório e abrir `index.html`.

As marcações ficam apenas no seu navegador: a página não as envia a lugar nenhum. O site e o arquivo local guardam marcações separadas, então use sempre o mesmo. Limpar os dados do site pode apagá-las; para fazer backup ou levá-las a outro lugar, use **Exportar** e **Importar**. O `.gitignore` bloqueia o backup pelo nome padrão (`ml-encyclopedia-marcacoes*.json`); se renomeá-lo, guarde-o fora do repositório. A página foi feita para uso em computador.

## Antes de usar: limites

- O índice foi construído e conferido pelo mesmo assistente de IA, **sem revisão independente nem de especialista**.
- Não há garantia de cobertura nem de precisão.
- Quase nenhuma tecnologia foi verificada em fonte.
- As classificações de nível, importância, natureza e maturidade são indicativas e não foram revisadas tópico a tópico.

Use como ponto de partida para explorar, não como referência autoritativa.

## Como ler o índice

Cada tópico é uma linha, e a indentação mostra a hierarquia:

```
- **<ID>** <Nome> · tipo=<tipo> · dom=<nível> · imp=<importância> · nat=<tags>
```

| Campo | Significado | Exemplos de códigos |
|---|---|---|
| `tipo` | o que o tópico é | `ORG` organizador, `CNC` conceito, `MTD` método, `TCN` tecnologia, `CSU` aplicação, `CMT` competência |
| `dom` | nível de domínio exigido | de `BAS` (básico) a `FRO` (fronteira da pesquisa) |
| `imp` | importância profissional | `FUN` fundamental, `CPL` complementar, `ESP` especializado, `EME` emergente |
| `nat` | natureza do conhecimento | `MAT` matemática, `CMP` computação, `ENG` engenharia, entre outros |
| `mat` | maturidade (só tecnologias) | `CON` consolidada, `EME` emergente, `EXP` experimental, `LEG` legada |

Linhas iniciadas por `↪` apontam para o lugar onde um conhecimento está: cada um fica em um só ponto da árvore. A lista completa de códigos está na [especificação](especificacao.md).

## Grandes áreas

| ID | Área | Tópicos |
|---|---|---|
| 1.0 | [Matemática pura e aplicada](indice.md#10-matemática-pura-e-aplicada) | 336 |
| 2.0 | [Probabilidade, estatística e teoria da informação](indice.md#20-probabilidade-estatística-e-teoria-da-informação) | 247 |
| 3.0 | [Fundamentos de ciência da computação](indice.md#30-fundamentos-de-ciência-da-computação) | 142 |
| 4.0 | [Programação e linguagens](indice.md#40-programação-e-linguagens) | 110 |
| 5.0 | [Engenharia de software](indice.md#50-engenharia-de-software) | 111 |
| 6.0 | [Bancos de dados e sistemas de informação](indice.md#60-bancos-de-dados-e-sistemas-de-informação) | 129 |
| 7.0 | [Engenharia de dados](indice.md#70-engenharia-de-dados) | 111 |
| 8.0 | [Análise, visualização e processamento de dados](indice.md#80-análise-visualização-e-processamento-de-dados) | 51 |
| 9.0 | [Machine Learning clássico e teoria da aprendizagem](indice.md#90-machine-learning-clássico-e-teoria-da-aprendizagem) | 234 |
| 10.0 | [Deep Learning](indice.md#100-deep-learning) | 204 |
| 11.0 | [Aprendizagem por reforço e decisão sequencial](indice.md#110-aprendizagem-por-reforço-e-decisão-sequencial) | 95 |
| 12.0 | [IA generativa e modelos fundacionais](indice.md#120-ia-generativa-e-modelos-fundacionais) | 133 |
| 13.0 | [Processamento de linguagem natural](indice.md#130-processamento-de-linguagem-natural) | 76 |
| 14.0 | [Visão computacional](indice.md#140-visão-computacional) | 97 |
| 15.0 | [Áudio, fala e processamento de sinais](indice.md#150-áudio-fala-e-processamento-de-sinais) | 41 |
| 16.0 | [Séries temporais, grafos, dados tabulares e demais modalidades](indice.md#160-séries-temporais-grafos-dados-tabulares-e-demais-modalidades) | 69 |
| 17.0 | [Recuperação de informação, busca, recomendação e ranking](indice.md#170-recuperação-de-informação-busca-recomendação-e-ranking) | 94 |
| 18.0 | [Sistemas baseados em LLMs: prompting, RAG, agentes e ferramentas](indice.md#180-sistemas-baseados-em-llms-prompting-rag-agentes-e-ferramentas) | 97 |
| 19.0 | [Avaliação, experimentação e medição de sistemas de ML](indice.md#190-avaliação-experimentação-e-medição-de-sistemas-de-ml) | 109 |
| 20.0 | [MLOps, LLMOps e operação de sistemas de ML](indice.md#200-mlops-llmops-e-operação-de-sistemas-de-ml) | 106 |
| 21.0 | [Treinamento em escala e engenharia de inferência](indice.md#210-treinamento-em-escala-e-engenharia-de-inferência) | 133 |
| 22.0 | [Hardware, aceleradores e computação de alto desempenho](indice.md#220-hardware-aceleradores-e-computação-de-alto-desempenho) | 77 |
| 23.0 | [Sistemas distribuídos, concorrência e computação paralela](indice.md#230-sistemas-distribuídos-concorrência-e-computação-paralela) | 75 |
| 24.0 | [Cloud computing, infraestrutura, contêineres e orquestração](indice.md#240-cloud-computing-infraestrutura-contêineres-e-orquestração) | 121 |
| 25.0 | [Arquitetura de software e de sistemas de IA](indice.md#250-arquitetura-de-software-e-de-sistemas-de-ia) | 64 |
| 26.0 | [Segurança e privacidade em IA](indice.md#260-segurança-e-privacidade-em-ia) | 111 |
| 27.0 | [IA confiável, responsável e governança](indice.md#270-ia-confiável-responsável-e-governança) | 133 |
| 28.0 | [Pesquisa científica e metodologia](indice.md#280-pesquisa-científica-e-metodologia) | 49 |
| 29.0 | [Robótica, IA incorporada e sistemas autônomos](indice.md#290-robótica-ia-incorporada-e-sistemas-autônomos) | 55 |
| 30.0 | [IA aplicada a domínios científicos e industriais](indice.md#300-ia-aplicada-a-domínios-científicos-e-industriais) | 74 |
| 31.0 | [Negócios, produto e economia de IA](indice.md#310-negócios-produto-e-economia-de-ia) | 49 |
| 32.0 | [Competências profissionais e humanas](indice.md#320-competências-profissionais-e-humanas) | 46 |
| 33.0 | [Fundamentos interdisciplinares](indice.md#330-fundamentos-interdisciplinares) | 52 |
| 34.0 | [IA simbólica, busca e planejamento](indice.md#340-ia-simbólica-busca-e-planejamento) | 57 |

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| [`indice.md`](indice.md) | o índice |
| [`relacoes.md`](relacoes.md) | ligações entre tópicos (pré-requisitos, implementações, alternativas etc.) |
| [`especificacao.md`](especificacao.md) | as regras do projeto |
| [`validar.py`](validar.py) | verificador de integridade |
| [`index.html`](index.html) | a interface visual |
| [`gerar.py`](gerar.py) | gera `dados.js` a partir do índice |
| [`dados.js`](dados.js) | dados da interface (gerado; não editar) |
| [`CLAUDE.md`](CLAUDE.md) | instruções para o assistente de IA que trabalha no repositório |

## Validação

Requer Python 3, sem outras dependências:

```
python3 validar.py
```

O script confere a estrutura: IDs, hierarquia, formato das linhas, referências, relações e ciclos de pré-requisitos, além de verificar se `dados.js` está em dia (depois de mudar o índice, rode `python3 gerar.py`). Ele **não** avalia se o conteúdo está correto ou completo.

## IDs

A partir da versão 1.0.0, um ID nunca é renumerado nem reutilizado. Novos tópicos recebem o próximo número livre sob o pai, e um tópico movido ou fundido tem o ID antigo anotado como retirado.

## Histórico

As primeiras versões do projeto tinham um processo bem mais pesado, que depois foi simplificado. Esse material continua no histórico do git, nas tags `CP-0004` a `CP-0006`.
