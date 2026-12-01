# Checkpoint CP-0005 (anterior: CP-0004)

> Arquivo único: descreve só o checkpoint mais recente (DEC-0026). Os anteriores, a partir do CP-0004, estão no git, sob a tag de mesmo nome (`git show CP-0004:checkpoints/ML_Engineering_Encyclopedia_Checkpoint_CP-0004.md`).

- **Projeto:** ML Engineering Encyclopedia
- **Data / sessão:** 2026-12-01 / manutenção do repositório (git, nomes de arquivo, validador, checkpoint único)
- **Versão da especificação:** 1.1.0 (inalterada)
- **Versão do índice:** 0.3 (candidata consolidada, NÃO aprovada), conteúdo inalterado
- **Estado da numeração:** Candidata, NÃO congelada
- **Subárvore possuída:** todas (sessão única)
- **Áreas concluídas (≥ AU):** nenhuma
- **Subáreas concluídas (≥ DS):** nenhuma. Não há fichas
- **Último ID desenvolvido:** nenhum
- **Próximo ID:** 1.0, só depois da aprovação do índice e da autorização da Parte 3
- **Status (contagem de nós):** ND=3688 | DV=0 | DS=0 | AU=0 | AP=0. Nenhuma subárvore em curso
- **Tópicos adiados (ADI):** nenhum
- **Lacunas abertas (LAC):** 17. Maior (7): LAC-0001, 0002, 0003, 0004, 0010, 0013, 0016. Menor (10): LAC-0005, 0006, 0007, 0009, 0011, 0012, 0014, 0015, 0017, 0018
- **Referências cruzadas pendentes (XR):** nenhuma
- **Decisões desta sessão:** DEC-0026 aprovada (checkpoint único, versões no git). DEC-0027 proposta (nome do arquivo no cabeçalho da especificação). Registro completo: `registros/ML_Engineering_Encyclopedia_Registro_de_Decisoes.md`
- **Aprovações registradas:** só DEC-0026. Nenhuma aprovação do índice, de congelamento de IDs ou de outra DEC. DEC-0013 a DEC-0018, DEC-0020 a DEC-0025 e DEC-0027 permanecem propostas

## Mudanças desta sessão

- Repositório git local criado; o primeiro commit é o estado do CP-0004 (tag `CP-0004`). Sem remoto.
- Nomes de arquivo sem versão: um arquivo por coisa, atualizado no lugar.

| Antes | Depois |
|---|---|
| `scripts/validate_indice_v03.py` | `scripts/validate_indice.py` |
| `scripts/esperado_v03.json` | `scripts/esperado.json` |
| `scripts/historico/consistencia_v03.py` | `scripts/historico/consistencia.py` |
| `relatorios/validacao/validador_resultados_v03.json` | `relatorios/validacao/validador_resultados.json` |
| `relatorios/validacao/consistencia_resultados_v03.json` | `relatorios/validacao/consistencia_resultados.json` |
| `checkpoints/..._Checkpoint_CP-0004.md` | `ML_Engineering_Encyclopedia_Checkpoint.md` (este arquivo) |

- Validador: removida a dependência do CP-0002 (o arquivo só entrava no cálculo de hashes) e a resolução de nomes com sufixo de versão. Nenhuma regra mudou. O checkpoint não é lido pelo validador.
- `consistencia.py` (checagem histórica de migração v0.2 → v0.3): nomes e caminhos atualizados. Não foi executado: exige as árvores v0.1 e v0.2, que não estão no repositório. `consistencia_resultados.json` guarda o resultado antigo, não regenerado.
- Relatórios antigos não foram editados e citam os nomes anteriores.
- Nenhum ID criado, retirado, renumerado ou reutilizado.

## Controle

- **Contagens de controle:** nós=3688 | por nível: N1=34, N2=209, N3=858, N4=2092, N5=493, N6=2 | por tipo: CMT=44, CNC=2186, CSU=58, MTD=615, ORG=253, TCN=532 | relações=234 | referências ↪=55 | sobreposições=37 | itens do UR=182
- **Validador:** 0 críticos, 1 maior (`X-HIE5-CSU`, 35 de 58 CSU), 8 menores (`V13-ALERTA`). Contagens, achados e indicadores iguais aos da execução do CP-0004. Saída: `relatorios/validacao/validador_resultados.json`
- **Comando:** `python3 scripts/validate_indice.py --dir . registros relatorios --out relatorios/validacao --esperado scripts/esperado.json`
- **Pendências:** `relatorios/Fase2B_Relatorio_de_Pendencias.md` (OP-01 a OP-09; DA-01 a DA-11). Bloqueiam a aprovação formal: ratificação das DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025; 5 fusões, 3 reposicionamentos e 22.1.2.1 a 22.1.2.4; DEC sobre a direção de APLICA-SE-EM. A DEC-0027 não bloqueia
- **Limitações da sessão:** sem consulta web; validação interna, não independente; o validador não comprova atomicidade nem completude semântica. Os arquivos do CP-0002, do CP-0003 e dos índices v0.1 e v0.2 não estão no repositório

## Retomada

- **Artefatos necessários:** Especificação Mestra; Índice Mestre; os arquivos de `registros/`; `relatorios/Fase2B_Relatorio_de_Pendencias.md`; `scripts/validate_indice.py` e `scripts/esperado.json`; este checkpoint. Não há trecho-âncora (não há fichas)
- **Instruções de retomada:** (1) Ler a especificação, o índice e o relatório de pendências. (2) Rodar o comando de validação e conferir as contagens acima. (3) Aguardar a decisão do responsável. (4) Não avançar para subdivisões adiadas, fusões, reposicionamentos, SOB, classificações, tecnologias nem Parte 3 sem autorização explícita; não congelar IDs
- **Forma de aprovação:** `APROVO <ID ou escopo>` (16.4); congelamento da numeração: `APROVO O ÍNDICE vX.Y.Z` (4.4)
- **Próxima ação:** o responsável ratifica ou rejeita as DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025
