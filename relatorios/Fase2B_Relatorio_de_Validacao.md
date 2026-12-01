# Fase 2B — Relatório de Validação do Índice Mestre v0.3 (candidata)

Validação **interna**, não independente. O validador não comprova atomicidade nem completude semântica; essas avaliações exigem revisão por especialista.

## 1. Como foi executado (comandos exatos)

```
cd /mnt/user-data/outputs/fase2b
python3 validate_indice_v03.py --dir /mnt/user-data/outputs/fase2b /mnt/user-data/outputs/fase2a /mnt/user-data/uploads --out validacao --esperado validacao/esperado_v03.json
python3 consistencia_v03.py --b . --a ../fase2a --u /mnt/user-data/uploads --out validacao
```

- `--dir` recebe as pastas em ordem de prioridade. Para cada registro vale o primeiro arquivo encontrado entre `NOME_v1.1.0`, `NOME_v0.3`, `NOME_v0.2` e `NOME`. Assim o validador lê apenas os arquivos publicados: índice, progresso, relações, visões, decisões, especificação e lacunas em v0.3/v1.1.0; tecnologias em v0.2 (inalterado e válido); os demais registros, no original.
- Saídas: `validacao/validador_resultados_v03.json`, `validacao/consistencia_resultados_v03.json`. `esperado_v03.json` foi escrito **do plano** (3688 nós, TCN 532, 234 relações = 210 − 2 − 1 + 2 + 25, 55 ↪ = 56 − 2 + 1, SOB 37, 35 CSU sem relação = 58 − 23), independentemente do parse do arquivo gerado.
- Prova de não enfraquecimento: o `diff` entre `validate_indice_v02.py` e `validate_indice_v03.py` não toca nenhuma regra V1–V14 nem outra X-*; muda apenas a resolução de arquivos (`--dir` múltiplo), o parse do dono das ↪ e o `X-REF-FORMATO` (agora lê o estado de 4.10 e da DEC-0019). Foram **acrescentadas** verificações (`X-REF-NOME`, `X-REF-POS`, `X-REF-DUP`, `X-REF-CIRC`, dono no `X-REF-REG`, contagem por tipo e de CSU).
- Retrocompatibilidade: o validador v03 executado sobre os arquivos **v0.2** (spec 1.0.0, DEC-0019 proposta) reproduz exatamente o resultado da Fase 2A: 0 críticos, 7 maiores, 14 menores, os mesmos códigos.

## 2. Resultado na v0.3 e comparação com a Fase 2A (v0.2)

| Severidade | v0.1 (Fase 0) | v0.2 (Fase 2A) | **v0.3 (Fase 2B)** |
|---|---|---|---|
| Críticos | 0 | 0 | **0** |
| Maiores | 6 | 7 | **1** |
| Menores | 11 | 14 | **8** |

| Severidade | Código | v0.2 | v0.3 | Situação |
|---|---|---|---|---|
| Maior | X-HIE5-CSU | 1 | 1 | reduzido de 58 para 35 CSU (rótulo mantido: a regra não foi alterada) |
| Maior | X-REF-ANC | 4 | 0 | corrigido (2 removidas, 1 reapontada, 1 movida) |
| Maior | X-REF-FORMATO | 1 | 0 | resolvido (DEC-0019 aprovada, spec 1.1.0, 55 ↪ conformes) |
| Maior | X-REL-RESTR | 1 | 0 | corrigido (5.4.1.5 → TCN) |
| Menor | V13-ALERTA | 8 | 8 | inalterado: alertas, não defeitos (seção 5) |
| Menor | X-REF-MOTIVO | 1 | 0 | corrigido |
| Menor | X-REL-CODIGO | 3 | 0 | corrigido (APL → VER) |
| Menor | X-REL-DUP | 2 | 0 | corrigido (2 pares) |

Os 7 maiores e 14 menores da v0.2 viraram 1 maior e 8 menores. **Nada foi escondido:** o maior restante é o `X-HIE5-CSU` (35 de 58 CSU sem APLICA-SE-EM: 11 agrupadores cobertos pelos filhos e 24 folhas sem destino claro, com motivos em `Fase2B_Registro_de_Alteracoes.md`).

## 3. Os 12 testes do prompt

| # | Teste | Regras / fonte | Resultado |
|---|---|---|---|
| 1 | IDs e hierarquia | V1, V2, V3 | passou (0 achados) |
| 2 | Sem órfãos | V3 | passou |
| 3 | IDs antigos preservados | V4 + consistência | passou: 3122/3122 IDs da v0.1 e 3688/3688 da v0.2, mesma ordem; nenhum ID retirado ou reutilizado |
| 4 | `prox_filho` | V5 | passou (cabeçalho inalterado: nenhum ID novo) |
| 5 | Consistência índice × auxiliares | V12, V14, X-PROG, X-VISOES, X-REF-REG, consistência | passou (Progresso, Relações, Visões, Tecnologias v0.2, Decisões, Lacunas, Especificação, CP-0004, Histórico) |
| 6 | Referências no formato DEC-0019 com alvos válidos | X-REF-FORMATO, X-REF-NOME, X-REF-SYNTAX, V9 | passou: 55/55 no formato; alvos existentes; nomes iguais; spec 1.1.0 e DEC-0019 aprovada consistentes |
| 7 | Códigos de relação válidos | X-REL-CODIGO | passou (0 códigos fora de A.1) |
| 8 | Sem duplicatas impróprias | X-REL-DUP, X-REF-DUP, X-REF-CIRC, V13 | passou (0 pares redundantes, 0 ↪ repetidas ou circulares) |
| 9 | Relações compatíveis com tipos e hierarquia | X-REL-RESTR, X-REL-ANC, X-REF-ANC, X-TCN-PAI, X-REF-POS | passou (0 achados) |
| 10 | Campos obrigatórios por tipo | V6, V7, V8 | passou (ORG sem dom/imp; demais com dom, imp, nat, lar) |
| 11 | Registros de verificação de tecnologias (6.5) | V12 | passou: 532 TCN com classe, maturidade, volatilidade e verificado_em; **530 de 532 (99,6%) com `ver=NV`** (limitação conhecida, DA/OP-09) |
| 12 | Contagens e visões derivadas | X-CONTAGEM, X-VISOES | passou: 3688 nós; por nível N1=34, N2=209, N3=858, N4=2092, N5=493, N6=2; visões FRO=37, EME=47, TCN emergentes/experimentais=108 |

Consistência entre arquivos (`consistencia_v03.py`): **28 de 28 verificações aprovadas**, 0 falhas. Cobrem: IDs preservados; nomes (11) e tipos (5) alterados exatamente como planejado; Progresso, Relações (3 removidas, 27 acrescentadas), ↪ (índice × registro, dono incluso), Visões, Tecnologias, Especificação, Decisões, Lacunas, CP-0004 (contagens e achados) e Histórico.

## 4. Contagens finais (v0.3)

| Item | Valor |
|---|---|
| Nós | 3688 |
| Por nível | N1=34, N2=209, N3=858, N4=2092, N5=493, N6=2 |
| Por tipo | CMT=44, CNC=2186, CSU=58, MTD=615, ORG=253, TCN=532 |
| TCN | 532 |
| Relações | 234 |
| Linhas ↪ | 55 |
| Sobreposições | 37 |
| Profundidade máxima | 6 |
| Folhas | 2766 |

Pais com divergência de tipo (27): ainda divergentes após a revisão: 21 (justificados, tabela em `Fase2B_Registro_de_Alteracoes.md`). Corrigidos: 5 (um virou ORG). Renomeados com tipo mantido: 2.

## 5. Alertas que não são defeitos

| Alerta | Itens | Por que não é defeito |
|---|---|---|
| `V13-ALERTA` (8) | 9.1.1.3.1, 9.1.1.3.2, 9.1.1.6.2 ("…: visão geral"); 1.7.2.1 Topologia geral; 33.7.2 Teoria geral de sistemas; 5.7.1 Observabilidade geral; 10.2.1.3 "Muon e outros otimizadores ortogonalizados"; 16.0 (nome da área, "demais modalidades") | A palavra da lista N10 aparece como qualificador dentro de um nome específico, não como nome-categoria. Os 3 primeiros são da Fase 2A; revisão de nome em OP-01 |
| `X-HIE5-CSU` (35 de 58) | 11 agrupadores, 24 folhas | **É achado real, mantido.** Agrupadores: a aplicação é dada pelos filhos. Folhas: sem destino claro; criar relação seria inventar |
| 14 ↪ cujo par está no Registro de Relações | indicador `IND_refs_com_par_tambem_em_relacao` | A ↪ é o ponteiro visível na árvore; a relação está no registro (OP-06) |
| 22 APLICA-SE-EM de origem não-CSU × 25 de origem CSU | indicadores | Direções distintas (7.2 × 12.3); conflito normativo registrado (DA-08) |

## 6. Limites da validação

- Verifica forma, coerência e consistência entre arquivos. **Não** verifica atomicidade, correção semântica dos destinos das relações de CSU, nem das classificações herdadas (563 filhos), nem os 532 TCN em fonte (99,6% `NV`).
- O validador e a consistência foram escritos pela mesma sessão que produziu o índice: sem independência.
- Os originais v0.1 e v0.2 estão intactos (SHA-256 do índice: v0.1 `02dcff95…`, v0.2 `54f90246…`, iguais aos do CP-0003).
