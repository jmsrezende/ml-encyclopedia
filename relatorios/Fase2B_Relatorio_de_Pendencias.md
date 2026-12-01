# Fase 2B — Relatório de Pendências

Quatro categorias, **sem** usar "ADI" como sinônimo de tarefa não executada: ADI é só o item formal do Registro de Lacunas, Adiados e XR (hoje: nenhum).

## A. Concluído na Fase 2B

DEC-0019 aprovada e Especificação 1.1.0; LAC-0008; 5.4.1.5 re-ancorada; 56 ↪ revisadas (2 removidas, 1 reapontada, 1 movida, 3 APL→VER, 1 nova); 2 duplicidades de relação; 25 relações de CSU; 27 pais de tipo avaliados (5 tipos, 2 renomeações); 8 ORG com nome e descrição; validador v03; consistência entre arquivos. Fecha PEND-2A-07 (5.4.1.5), PEND-2A-09 e parte de PEND-2A-05 (2.3.2.3→2.6.1.4), PEND-2A-08 (tipos dos 27 pais) e PEND-2A-12 b, c (parcial).

## B. Pendências operacionais (executáveis sem decisão normativa)

| # | Pendência | Observação |
|---|---|---|
| OP-01 | Revisar os 3 nomes "…: visão geral" (9.1.1.3.1, 9.1.1.3.2, 9.1.1.6.2) e os 8 `V13-ALERTA` | Alertas, não defeitos: "geral" como qualificador. Os outros 5 são nomes legítimos (Topologia geral, Teoria geral de sistemas, Observabilidade geral, Muon e outros otimizadores…, nome da área 16) |
| OP-02 | 24 CSU folha sem destino claro de APLICA-SE-EM | Lista com motivo na seção 6 do Registro de Alterações; exige revisão de especialista, não se resolve por texto |
| OP-03 | 11 CSU agrupadores sem relação própria (`X-HIE5-CSU`) | Cobertos pelos filhos; decidir se a regra 12.3 item 5 se aplica a agrupadores (ver DA-08) |
| OP-04 | Aliases dos 11 nomes anteriores | Registrados no histórico; migrar para Glossário e fichas |
| OP-05 | Reancoragem das 7 relações restantes de PEND-2A-07 e dos SOB de PEND-2A-06 | Dependem da revisão de subdivisões; inalteradas |
| OP-06 | 14 ↪ que repetem um par já presente no Registro de Relações | Manter ou remover; remoção mecânica |
| OP-07 | Atualizar documentos históricos da v0.1 (Relatório da Parte 2, CP-0002, Auditorias) | Mantêm contagens antigas; validador usa `--esperado` |
| OP-08 | Glossário de desambiguação (PEND-2A-10) ainda sem as linhas novas | Sem prazo; não afeta o índice |
| OP-09 | Tecnologias: 16 TCN da Fase 2A com classe, maturidade e volatilidade herdadas, `ver=NV` | Verificar em fonte na etapa de tecnologias (§4: auditoria dos 532 TCN adiada) |

## C. Decisões adiadas (não executar sem autorização; §4 do prompt)

| # | Item | Estado |
|---|---|---|
| DA-01 | 112 subdivisões de confiança média | Preservadas; PEND-2A-03 |
| DA-02 | 22.1.2.1 a 22.1.2.4 (NVLink/NVSwitch, Infinity Fabric/ICI, PCIe/CXL, Ethernet/InfiniBand) | A Fase 2A **não executou todos os candidatos autorizados**: estes 4 ficaram sem subdivisão por exigirem classe_tec/maturidade/volatilidade e fronteira conceito × tecnologia. Sem solução inequívoca; inalterados |
| DA-03 | 5 fusões (F), 3 reposicionamentos (P) | Adiados. Alteram IDs: ver bloqueios |
| DA-04 | 23 conversões em referência (R) da Fase 1 (24 menos 2.3.2.3 → 2.6.1.4) | Adiadas |
| DA-05 | Propostas de SOB (97 pais), novas relações (~35 pais) e demais mudanças amplas de relações | Adiadas |
| DA-06 | Revisão ampla das classificações herdadas (563 filhos) e auditoria completa dos 532 TCN | Adiadas |
| DA-07 | Reorganização ampla das áreas 16 e 34; refinamentos de granularidade que não sejam erro; 14 nós finais da área 34 não lidos na Fase 1 (lidos depois, sem defeito) | Adiadas |
| DA-08 | Direção de APLICA-SE-EM: 7.2 (conhecimento geral → contexto, usada nas 22 relações existentes de origem não-CSU) × 12.3 item 5 e 7.4 passo 4 (CSU → lar do conhecimento geral, 25 relações novas) | Conflito normativo. Requer DEC. Adotado o de 12.3 para CSU, com o validador |
| DA-09 | PDDL (34.2.1.2) e outros filhos CNC que citam tecnologia/padrão: fronteira conceito × tecnologia (3.5) | Adiada para a etapa de tecnologias |
| DA-10 | 26.3.1.4 (escopo do nome) e 30.3.3 (reestruturar finanças quantitativas) | Adiados desde a Fase 2A |
| DA-11 | Classificação da especificação como MINOR (1.1.0) ou PATCH (1.0.1) | Aplicado MINOR; o responsável pode preferir PATCH |

## D. Itens ADI formais

Nenhum registrado no Registro de Lacunas, Adiados e XR. Lacunas abertas (LAC): **17** (7 Maior, 10 Menor); LAC-0008 resolvida.

## E. O que bloqueia e o que pode esperar

**Bloqueia a aprovação formal do índice (`APROVO O ÍNDICE vX.Y.Z`, 4.4)**

1. **Ratificação (ou rejeição) das DEC-0013 a DEC-0018 e DEC-0020 a DEC-0025.** O índice as aplica (por exemplo, DEC-0024 fusões e DEC-0014 tecnologias); sem decisão, a aprovação formal fica sem base.
2. **Decisões que mudam IDs ou tipos estruturais antes do congelamento:** fusões (5), reposicionamentos (3) e 22.1.2.1 a 22.1.2.4 (DA-02, DA-03). Depois do congelamento qualquer retirada é append-only (4.5); o responsável deve executá-las ou aceitar explicitamente mantê-las.
3. **Uma DEC sobre a direção de APLICA-SE-EM (DA-08)** antes de congelar as relações de CSU.

**Pode esperar:** OP-01 a OP-09, DA-01, DA-04 a DA-07, DA-09 a DA-11 (adições e refinos não alteram IDs existentes; subdivisões depois do congelamento só acrescentam filhos).
