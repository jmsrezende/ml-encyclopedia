# ML Engineering Encyclopedia

Enciclopédia hierárquica de conhecimentos de ML Engineering, em Markdown, construída em etapas:
Parte 1 (especificação mestra) e Parte 2 (índice mestre). A Parte 3 (fichas) **só com autorização explícita**.

## Estado (checkpoint CP-0005, 2026-12-01)

- Especificação **1.1.0**. Índice **0.3, candidato, NÃO aprovado**; numeração **não congelada**.
- 3688 nós, 532 TCN, 234 relações, 55 referências ↪, 37 sobreposições. Nenhuma ficha (todos ND).
- Validador na v0.3: 0 críticos, 1 maior (`X-HIE5-CSU`), 8 menores. 17 lacunas abertas.
- Próxima ação: decidir as DEC restantes e os bloqueios abaixo; só então considerar `1.0-rc.1`.

## Arquivos (prefixo `ML_Engineering_Encyclopedia_`)

| Caminho | Conteúdo |
|---|---|
| `*Especificacao_Mestra.md` | norma do projeto |
| `*Indice_Mestre.md` | índice; única fonte de IDs (grande: busque por trechos) |
| `registros/` | progresso, relações, decisões, lacunas, tecnologias, IDs retirados, sobreposições, fontes, exclusões e UR, auditorias, glossário, visões derivadas, histórico de checkpoints |
| `*Checkpoint.md` | checkpoint mais recente (único; anteriores no git) |
| `relatorios/` | relatórios da Parte 2 e da Fase 2B e saídas do validador (`validacao/`) |
| `scripts/` | validador; `historico/` guarda a checagem de migração v0.2 → v0.3 |

## Regras

- Precedência (spec 0.2): DEC do responsável > especificação > índice aprovado > registros e checkpoints > histórico.
- Antes de alterar arquivos, apresente diagnóstico e plano e espere a avaliação do responsável.
- Aprovações só pelo responsável (`APROVO <ID ou escopo>`; índice: `APROVO O ÍNDICE vX.Y.Z`). Nunca presuma.
- Não congele IDs, não expanda disciplinas e não execute itens adiados sem autorização.
- Só o índice cria IDs (4.9). IDs retirados não são reutilizados.
- Todo trabalho que altera o estado termina com um checkpoint novo (14.1): atualize `*Checkpoint.md` e acrescente a linha no histórico.
- Foco: chegar a uma primeira versão final funcional do índice, sem auditorias repetitivas; registre as pendências com transparência.

## Versionamento

- Um arquivo para cada coisa, atualizado no lugar. **Nenhum** nome de arquivo leva versão (nem documentos, scripts ou saídas); não crie arquivo novo para uma nova versão. A versão fica no cabeçalho (quando houver) e no git.
- Mantenha os nomes dos arquivos: o validador os localiza por prefixo + nome.
- Checkpoint em arquivo único (DEC-0026). Cada checkpoint fechado vira um commit com a tag `CP-xxxx`.
- Git só local (sem remoto). Commit só quando o responsável pedir ou autorizar.
- Relatórios antigos citam nomes com sufixo de versão; correspondem aos arquivos atuais sem o sufixo.

## Decisão pendente (não bloqueia o índice)

- DEC-0027: corrigir o nome de arquivo no cabeçalho da especificação (PATCH 1.1.1).

## Decisões pendentes (bloqueiam a aprovação do índice)

- Ratificar ou rejeitar DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025 (só a DEC-0019 foi aprovada).
- 5 fusões, 3 reposicionamentos e os nós 22.1.2.1 a 22.1.2.4.
- Nova DEC sobre a direção de APLICA-SE-EM (conflito entre 7.2 e 12.3).
- Detalhes: `relatorios/Fase2B_Relatorio_de_Pendencias.md`.

## Validação

```
python3 scripts/validate_indice.py --dir . registros relatorios --out relatorios/validacao --esperado scripts/esperado.json
```

`scripts/historico/consistencia.py` não faz parte da validação (exige as árvores v0.1 e v0.2, ausentes).
