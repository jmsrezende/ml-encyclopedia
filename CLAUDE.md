# ML Engineering Encyclopedia

Enciclopédia hierárquica de conhecimentos de ML Engineering, em Markdown, construída em etapas:
Parte 1 (especificação mestra) e Parte 2 (índice mestre). A Parte 3 (fichas) **só com autorização explícita**.

**Estado atual, pendências e próxima ação:** `estado.md` (não repita esse conteúdo aqui).

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `especificacao.md` | norma do projeto |
| `indice.md` | índice; única fonte de IDs, com IDs retirados e status (`st=`). Grande: busque por trechos |
| `estado.md` | checkpoint atual, pendências, lacunas, adiados, auditorias abertas |
| `decisoes.md` | decisões (`DEC`) e premissas |
| `relacoes.md` | relações e sobreposições |
| `tecnologias.md` | classe e volatilidade dos nós `TCN` |
| `glossario.md` | homônimos e nomes anteriores |
| `fontes.md` | fontes, verificações, exclusões e mapeamento do UR |
| `validar.py`, `esperado.json` | validador e contagens esperadas |

## Regras

- Precedência (spec 0.2): DEC do responsável > especificação > índice aprovado > registros e checkpoint > histórico.
- Antes de alterar arquivos, apresente diagnóstico e plano e espere a avaliação do responsável.
- Aprovações só pelo responsável (`APROVO <ID ou escopo>`; índice: `APROVO O ÍNDICE vX.Y.Z`). Nunca presuma.
- Não congele IDs, não expanda disciplinas e não execute itens adiados sem autorização.
- Só o índice cria IDs (4.9). IDs retirados não são reutilizados.
- Todo trabalho que altera o estado termina atualizando `estado.md` com um novo número `CP-xxxx` (14.1).
- Foco: chegar a uma primeira versão final funcional do índice, sem auditorias repetitivas; registre as pendências com transparência.
- Evite overengineering: não crie arquivo, registro ou relatório que repita outro ou que ainda não tenha uso.

## Versionamento

- Um arquivo para cada coisa, atualizado no lugar. **Nenhum** nome de arquivo leva versão; a versão fica no cabeçalho (quando houver) e no git.
- Cada checkpoint fechado vira um commit com a tag `CP-xxxx`. Estados anteriores: `git show CP-xxxx:<arquivo>`.
- Git só local (sem remoto). Commit só quando o responsável pedir ou autorizar.
- Os arquivos de texto usam fim de linha LF.

## Validação

```
python3 validar.py
```

Se uma mudança autorizada alterar contagens, atualize `esperado.json` a partir do que foi planejado, e não da saída do validador.
