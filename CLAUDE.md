# ML Engineering Encyclopedia

Projeto pessoal, feito por curiosidade: simples e pronto vale mais que completo e inacabado. As regras estão em `especificacao.md`.

## Estado

**Projeto pronto.** Índice **1.0.0 aprovado** em 2026-12-01; **IDs congelados**: nunca renumerar nem reutilizar. Nenhuma ficha. Interface visual em `index.html`, para o GitHub Pages.
Não há pendências nem próximo passo obrigatório. Fichas e mudanças no índice, só quando o responsável pedir.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `README.md` | apresentação pública no GitHub (atualize se os números ou os arquivos mudarem) |
| `especificacao.md` | regras do projeto |
| `indice.md` | o índice, produto principal; única fonte de IDs (grande: busque por trechos) |
| `relacoes.md` | ligações entre nós |
| `validar.py` | confere a integridade do índice e das relações, e se `dados.js` está em dia |
| `index.html` | interface visual; as marcações do responsável ficam só no navegador e nunca vão para o repositório |
| `gerar.py`, `dados.js` | `dados.js` é gerado do índice: não editar; rodar `python3 gerar.py` quando o índice mudar |

## Como trabalhar

- Apresente um plano e espere avaliação antes de mudar a especificação, remover conteúdo ou fazer mudanças grandes no índice. Mudanças pequenas e pedidas podem ser feitas direto.
- Aprovação da especificação e do índice é só do responsável. Nunca presuma.
- Não crie arquivo, registro, relatório ou regra sem um problema concreto que o justifique. Um arquivo para cada coisa, sem versão no nome.
- Antes de commit que altere o índice ou as relações: `python3 validar.py`.
- Remoto: `github.com/jmsrezende/ml-encyclopedia`, **público**. Commit e push só quando o responsável pedir ou autorizar; nunca `push --force`. Fim de linha LF.
- O processo anterior (decisões, pendências, lacunas, auditorias, fontes) foi encerrado, não resolvido. Está na tag `CP-0006`: `git show CP-0006:<arquivo>`.

## Quando este estado mudar

Atualize a seção "Estado" acima; não crie arquivo de checkpoint.
