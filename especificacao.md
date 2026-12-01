# ML Engineering Encyclopedia: especificação

Versão 3.0.0

## 1. Objetivo

Um mapa hierárquico dos conhecimentos de Machine Learning Engineering, dos fundamentos à fronteira da pesquisa. É um projeto pessoal, feito por curiosidade: **simples e pronto vale mais que completo e inacabado**.

- O produto principal é o índice (`indice.md`).
- Textos sobre os tópicos (fichas) são opcionais e escritos sob demanda.
- Não há promessa de cobertura completa nem de revisão especializada. Lacunas e erros são corrigidos quando aparecem.
- Uma regra nova só entra se resolver um problema que já aconteceu.

## 2. Índice

### 2.1. Linha

```
- **<ID>** <Nome> · tipo=<tipo> · dom=<nível> · imp=<importância> · nat=<tags>
```

- Nós `ORG` só têm `tipo`. Qualquer nó pode ter uma descrição curta após `—`.
- Nós `TCN` acrescentam `mat=<maturidade>`.
- `dom`, `imp`, `nat` e `mat` são **indicativos**: foram atribuídos sem revisão nó a nó.

| Campo | Códigos |
|---|---|
| `tipo` | `ORG` organizador · `CNC` conceito · `MTD` método · `TCN` tecnologia · `CSU` aplicação · `CMT` competência |
| `dom` | `BAS` básico · `INT` intermediário · `AVA` avançado · `EXP` especialista · `FRO` fronteira da pesquisa |
| `imp` | `FUN` fundamental · `CPL` complementar · `ESP` especializado · `EME` emergente |
| `nat` | `MAT` matemática · `EST` estatística · `TEO` teoria · `CMP` computação · `PRG` programação · `ENG` engenharia · `PRT` prática · `PSQ` pesquisa · `ARQ` arquitetura · `OPS` operações · `SEG` segurança · `NEG` negócios · `HUM` competências humanas · `ITD` interdisciplinar |
| `mat` | `CON` consolidada · `EME` emergente · `EXP` experimental · `LEG` legada |

### 2.2. Organização

- Cada conhecimento fica em **um só lugar**. Outras áreas apontam para ele.
- Teoria e método (`CNC`, `MTD`) ficam em nós separados das ferramentas (`TCN`).
- A profundidade segue o assunto. Subdivide-se quando for útil; não é preciso chegar ao tópico indivisível.
- Nomes em português, com o termo em inglês quando ele for o usual; tecnologias usam o nome oficial. Sem categorias-gaveta ("Outros", "Diversos", "Geral"). Irmãos não repetem nomes.

### 2.3. IDs

- Grande área: `N.0`. Demais níveis: `N.a`, `N.a.b` etc. O pai é o ID sem o último segmento.
- Um nó novo recebe o próximo número livre sob o pai.
- Antes da versão 1.0.0 do índice, os IDs podem mudar.
- A partir da 1.0.0, um ID **nunca é renumerado nem reutilizado**. Renomear mantém o ID. Mover ou fundir retira o ID antigo, que é anotado na seção "IDs retirados" do índice.

### 2.4. Referências na árvore

```
- ↪ [→ <ID-alvo>] <Nome-alvo> · relação=<código> · motivo=<texto curto>
```

A linha aponta para o lugar onde o conhecimento está. Não é um nó. Fica depois do último descendente do nó que a contém, com dois espaços a mais de indentação.

## 3. Relações

`relacoes.md` registra ligações úteis entre nós. São opcionais; cada uma é escrita uma só vez.

| Código | Leitura (origem → destino) |
|---|---|
| `PRE` | a origem tem o destino como pré-requisito (sem ciclos) |
| `DEP` | a origem se apoia no destino |
| `APLICA-SE-EM` | o conhecimento da origem se aplica no contexto do destino |
| `IMPLEMENTADO-POR` | a origem é implementada pela tecnologia do destino |
| `USA` | a origem usa a tecnologia do destino |
| `ALTERNATIVA-A` | origem e destino são alternativas |
| `ESPECIALIZA` | a origem é um caso particular do destino |
| `VER` | ver também |

## 4. Conteúdo

Uma ficha é escrita quando houver interesse no tópico. Não há ordem, meta nem estados de progresso. Formato sugerido, omitindo o que não fizer sentido:

1. O que é
2. Por que importa
3. Pontos principais
4. Ligações (IDs)
5. Onde aprender mais

As fichas ficam em um arquivo por grande área, `area-<número>.md`, criado só quando a primeira ficha for escrita.

**Veracidade.** Não inventar ferramentas, fatos nem referências. O que não foi conferido em fonte (versões, preços, limites, benchmarks, novidades) é marcado como "não verificado". O que foi conferido leva a data.

## 5. Mudanças e versões

- O git guarda o histórico. Cada marco vira um commit; as versões do índice recebem tag.
- Mudanças nesta especificação e a aprovação do índice dependem do responsável pelo projeto. A razão da mudança vai na mensagem do commit.
- O índice é aprovado com `APROVO O ÍNDICE vX.Y.Z`.
- Antes de um commit que altere o índice ou as relações, rodar `python3 validar.py`.
