# ML Engineering Encyclopedia

Projeto pessoal, feito por curiosidade: simples e pronto vale mais que completo e inacabado. As regras estão em `especificacao.md`.

## Estado

Índice **0.4, não aprovado**; IDs não congelados; nenhuma ficha. Sem pendências bloqueando.
Próximo passo: o responsável aprovar com `APROVO O ÍNDICE v1.0.0`. Com isso o projeto está pronto.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `especificacao.md` | regras do projeto |
| `indice.md` | o índice, produto principal; única fonte de IDs (grande: busque por trechos) |
| `relacoes.md` | ligações entre nós |
| `validar.py` | confere a integridade do índice e das relações |

## Como trabalhar

- Apresente um plano e espere avaliação antes de mudar a especificação, remover conteúdo ou fazer mudanças grandes no índice. Mudanças pequenas e pedidas podem ser feitas direto.
- Aprovação da especificação e do índice é só do responsável. Nunca presuma.
- Não crie arquivo, registro, relatório ou regra sem um problema concreto que o justifique. Um arquivo para cada coisa, sem versão no nome.
- Antes de commit que altere o índice ou as relações: `python3 validar.py`.
- Git só local (sem remoto). Commit só quando o responsável pedir ou autorizar. Fim de linha LF.
- O processo anterior (decisões, pendências, lacunas, auditorias, fontes) foi encerrado, não resolvido. Está na tag `CP-0006`: `git show CP-0006:<arquivo>`.

## Quando este estado mudar

Atualize a seção "Estado" acima; não crie arquivo de checkpoint.
