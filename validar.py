#!/usr/bin/env python3
"""
Validador do Índice Mestre da ML Engineering Encyclopedia.

Aplica V1..V15 (Anexo A.3 da especificação), itens de AUD-HIE (12.3) e a consistência
entre o índice e os arquivos relacoes.md, tecnologias.md, glossario.md e fontes.md.

Uso:  python3 validar.py [--dir <raiz>] [--esperado <json>] [--out <arquivo.json>]
Sem argumentos, valida a pasta do script com o esperado.json dela e não grava nada.
V14 supõe que não há fichas (todo st=ND); deve ser revista quando a Parte 3 começar.
"""
import re, sys, json, argparse, collections, os

AQUI = os.path.dirname(os.path.abspath(__file__))
P = argparse.ArgumentParser()
P.add_argument('--dir', default=AQUI)
P.add_argument('--esperado', default=None, help='contagens esperadas (padrão: <dir>/esperado.json)')
P.add_argument('--out', default=None, help='grava contagens e achados neste arquivo JSON')
A = P.parse_args()

def rd(nome):
    with open(os.path.join(A.dir, nome), encoding='utf-8') as f:
        return f.read().replace('\r', '')

def secao(texto, titulo):
    """Conteúdo da seção '## <titulo>' (até a próxima '## '); falha se não existir."""
    partes = re.split(r'^## ', texto, flags=re.M)
    achadas = [p for p in partes[1:] if p.split('\n')[0].startswith(titulo)]
    if len(achadas) != 1: sys.exit('ERRO: seção ausente ou repetida: ' + titulo)
    return achadas[0]

def linhas_tabela(texto):
    """Linhas de dados das tabelas (sem cabeçalho e sem separador), como listas de células."""
    ls = texto.split('\n'); out = []
    for k, l in enumerate(ls):
        if not l.startswith('|') or l.startswith('|-'): continue
        if k + 1 < len(ls) and ls[k + 1].startswith('|-'): continue
        out.append([c.strip() for c in l.strip().strip('|').split('|')])
    return out

FIND = []
def F(code, sev, msg, ids=None): FIND.append({'codigo': code, 'sev': sev, 'msg': msg, 'ids': ids or []})

# ---------------------------------------------------------------- índice
INDICE = rd('indice.md')
IDX = INDICE.split('\n')
pat = re.compile(r'^(\s*)- \*\*([\d.]+)\*\* (.*?) · tipo=(\w+)(.*)$')
patref = re.compile(r'^(\s*)- ↪ \[→ ([\d.]+)\] (.*?) · relação=(\S+) · motivo=(.*)$')
N, ORDER, REFS, NINDENT = {}, [], [], {}
for ln, s in enumerate(IDX, 1):
    m = pat.match(s)
    if m:
        ind, id_, name, tipo, rest = m.groups()
        desc = None
        if ' — ' in rest: rest, desc = rest.split(' — ', 1)
        d = {'id': id_, 'name': name, 'tipo': tipo, 'line': ln, 'desc': desc}
        for k in ['dom', 'imp', 'nat', 'lar', 'st', 'mat', 'ver']:
            mm = re.search(r' · %s=([^ ·]+)' % k, rest)
            if mm: d[k] = mm.group(1)
        if id_ in N: F('V2', 'Crítico', 'ID duplicado no índice', [id_])
        N[id_] = d; ORDER.append(id_); NINDENT[id_] = ind
        # uma ↪ deve vir depois do último descendente do dono
        for r in REFS:
            if r['owner'] and id_.startswith(r['owner'] + '.'): r['pos_ok'] = False
        continue
    if re.match(r'^\s*- ↪ ', s):
        mm = patref.match(s)
        own = None
        if mm:
            for j in range(len(ORDER) - 1, -1, -1):
                if len(NINDENT[ORDER[j]]) == len(mm.group(1)) - 2: own = ORDER[j]; break
        if not own:
            F('X-REF-SYNTAX', 'Maior', 'linha ↪ fora do formato de 4.10 ou sem dono (linha %d)' % ln); continue
        REFS.append({'owner': own, 'target': mm.group(2), 'tname': mm.group(3), 'rel': mm.group(4), 'motivo': mm.group(5).strip(), 'pos_ok': True})

def lvl(i): return 1 if i.endswith('.0') else i.count('.') + 1
def par(i):
    if i.endswith('.0'): return None
    return '.'.join(i.split('.')[:-1]) if lvl(i) > 2 else i.split('.')[0] + '.0'
def anc(i):
    a = []; p = par(i)
    while p: a.append(p); p = par(p)
    return a
CH = collections.defaultdict(list)
for i in N:
    p = par(i)
    if p: CH[p].append(i)
AREA = lambda i: int(i.split('.')[0])

# ---------------------------------------------------------------- V1..V8
RX = re.compile(r'^([1-9][0-9]*\.0|[1-9][0-9]*(\.[1-9][0-9]*)+)$')
bad = [i for i in N if not RX.match(i)]
if bad: F('V1', 'Crítico', 'ID fora do padrão', bad)
miss = [i for i in N if lvl(i) > 1 and par(i) not in N]
if miss: F('V3', 'Crítico', 'Nó sem pai presente', miss)
RET = {c[0] for c in linhas_tabela(secao(INDICE, 'Registro de IDs retirados'))}
if RET & set(N): F('V4', 'Crítico', 'ID do índice consta do Registro de IDs Retirados', sorted(RET & set(N)))
blk = secao(INDICE, 'Contadores `prox_filho`').split('```')[1]
PF = {a: int(b) for a, b in re.findall(r'([\d.]+)=(\d+)', blk)}
mism = [p for p, k in CH.items() if p not in PF or PF[p] < max(int(x.split('.')[-1]) for x in k)]
if mism: F('V5', 'Crítico', 'prox_filho < maior filho (ou ausente)', mism)
extra = [p for p in PF if p not in CH]
if extra: F('V5', 'Menor', 'Contador para pai sem filhos', extra)
TIPOS = {'ORG', 'CNC', 'MTD', 'TCN', 'CSU', 'CMT'}
DOM = {'BAS', 'INT', 'AVA', 'EXP', 'FRO'}; IMP = {'FUN', 'CPL', 'ESP', 'EME'}
NAT = {'MAT', 'EST', 'TEO', 'CMP', 'PRG', 'ENG', 'PRT', 'PSQ', 'ARQ', 'OPS', 'SEG', 'NEG', 'HUM', 'ITD'}
for i, n in N.items():
    if n['tipo'] not in TIPOS: F('V6', 'Crítico', 'tipo inválido', [i])
    if n['tipo'] == 'ORG':
        if 'dom' in n or 'imp' in n: F('V6', 'Crítico', 'ORG com dom/imp', [i])
    else:
        for k in ('dom', 'imp', 'nat', 'lar'):
            if k not in n: F('V7', 'Crítico', 'campo ausente: ' + k, [i])
        if n.get('dom') and n['dom'] not in DOM: F('V7', 'Crítico', 'dom inválido', [i])
        if n.get('imp') and n['imp'] not in IMP: F('V7', 'Crítico', 'imp inválido', [i])
        if n.get('nat') and not set(n['nat'].split(',')) <= NAT: F('V7', 'Crítico', 'nat inválido', [i])
    if 'lar' in n and n['lar'] != i: F('V8', 'Maior', 'lar aponta para nó diferente do próprio ID (ou inexistente)', [i])

# ---------------------------------------------------------------- relações (V9..V11)
RELACOES = rd('relacoes.md')
REL = []
for l in secao(RELACOES, 'Relações').split('\n'):
    m = re.match(r'\| ([\d.]+) \| (.*?) \| (\S+) \| ([\d.]+) \| (.*?) \|$', l)
    if m: REL.append(m.groups())
CODES = {'PRE', 'DEP', 'APLICA-SE-EM', 'IMPLEMENTADO-POR', 'USA', 'ALTERNATIVA-A', 'ESPECIALIZA', 'VER', 'SOBREPÕE'}
for o, on, rl, d, dn in REL:
    for x, xn in ((o, on), (d, dn)):
        if x not in N: F('V9', 'Crítico', 'destino/origem de relação inexistente', [x])
        elif N[x]['name'] != xn: F('X-REL-NOME', 'Menor', 'nome na relação difere do índice', [x])
        if x in RET: F('V11', 'Crítico', 'relação aponta para ID retirado', [x])
    if rl not in CODES: F('X-REL-CODIGO', 'Menor', 'código de relação fora do dicionário A.1: ' + rl, [o])
g = collections.defaultdict(set)
for o, _, rl, d, _ in REL:
    if rl == 'PRE': g[o].add(d)
color, cyc = {}, []
sys.setrecursionlimit(10000)
def dfs(u, st):
    color[u] = 1; st.append(u)
    for v in sorted(g.get(u, ())):
        if color.get(v) == 1: cyc.append(st[st.index(v):] + [v])
        elif v not in color: dfs(v, st)
    st.pop(); color[u] = 2
for u in sorted(g):
    if u not in color: dfs(u, [])
if cyc: F('V10', 'Crítico', 'ciclo em PRE', [c[0] for c in cyc])

# ---------------------------------------------------------------- tecnologias (V12)
TEC = {c[0]: c for c in linhas_tabela(rd('tecnologias.md')) if re.match(r'\d', c[0])}
CLS = {'LNG', 'BIB', 'FWK', 'API', 'PRO', 'FDV', 'AMB', 'SOP', 'PEX', 'TRI', 'HWD', 'CLD', 'BDD', 'ARM', 'ORQ', 'OBS', 'DPL', 'PAD'}
TCN = {i for i, n in N.items() if n['tipo'] == 'TCN'}
if set(TEC) != TCN: F('V12', 'Crítico', 'TCN do índice ≠ Registro de Tecnologias', sorted(set(TEC) ^ TCN))
for i in sorted(TCN & set(TEC)):
    c = TEC[i]
    if c[1] != N[i]['name']: F('X-TEC-NOME', 'Menor', 'nome em tecnologias.md difere do índice', [i])
    if c[2] not in CLS: F('V12', 'Crítico', 'classe_tec inválida', [i])
    if c[3] not in {'ALT', 'MED', 'BAI'}: F('V12', 'Crítico', 'volatilidade inválida', [i])
for i in sorted(TCN):
    if N[i].get('mat') not in {'CON', 'EME', 'EXP', 'LEG'}: F('V12', 'Crítico', 'maturidade inválida', [i])
    if not re.match(r'(NV|\d{4}-\d{2}-\d{2})$', N[i].get('ver', '')): F('V12', 'Crítico', 'verificado_em inválido', [i])

# ---------------------------------------------------------------- nomes (V13) e status (V14)
PROIB = re.compile(r'^(outros|diversos|miscel[âa]nea|geral|etc\.?|pendente|t[óo]picos avan[çc]ados)$', re.I)
ALERT = re.compile(r'\b(outros|diversos|miscel[âa]nea|etc\.?|pendente|demais|geral)\b', re.I)
for i, n in N.items():
    if PROIB.match(n['name'].strip()): F('V13', 'Crítico', 'nome proibido (N10)', [i])
    elif ALERT.search(n['name']): F('V13-ALERTA', 'Menor', 'termo da lista N10 dentro do nome (avaliar caso a caso): ' + n['name'], [i])
def norm(s): return re.sub(r'\s+', ' ', s.strip().lower())
for p, k in CH.items():
    names = collections.Counter(norm(N[c]['name']) for c in k)
    d = [c for c in k if names[norm(N[c]['name'])] > 1]
    if d: F('V13', 'Crítico', 'irmãos com o mesmo nome', d)
if not all(N[i].get('st', 'ND') == 'ND' for i in N): F('V14', 'Maior', 'há nó com st≠ND; recalcular agregados')

# ---------------------------------------------------------------- AUD-HIE: tipos e largura
CSU = [i for i, n in N.items() if n['tipo'] == 'CSU']
csu_ok = {o for o, _, rl, _, _ in REL if rl == 'APLICA-SE-EM' and N.get(o, {}).get('tipo') == 'CSU'}
no_apl = [i for i in CSU if i not in csu_ok]
if no_apl: F('X-HIE5-CSU', 'Maior', 'CSU sem relação APLICA-SE-EM (12.3 item 5): %d de %d' % (len(no_apl), len(CSU)), no_apl)
for i, n in N.items():
    if n['tipo'] == 'TCN' and N.get(par(i), {}).get('tipo') != 'ORG': F('X-TCN-PAI', 'Menor', 'TCN cujo pai não é ORG', [i])
for p, k in CH.items():
    if p in N and N[p]['tipo'] != 'ORG' and any(N[c]['tipo'] == 'TCN' for c in k): F('X-TCN-MISTO', 'Menor', 'nó não-ORG com filho TCN', [p])
    if len(k) > 20: F('HIE12-LARGURA', 'Menor', '>20 filhos (3.3)', [p])
    if len(k) == 1: F('HIE12-FILHO-UNICO', 'Menor', 'filho único (3.3)', [p])

# ---------------------------------------------------------------- linhas ↪ (V15) e restrições de relações
for r in REFS:
    o, t, rl, mot = r['owner'], r['target'], r['rel'], r['motivo']
    if not mot: F('X-REF-FORMATO', 'Maior', '↪ sem motivo', [o, t])
    if not r['pos_ok']: F('X-REF-POS', 'Menor', '↪ escrita antes de um descendente do dono (deve vir após o último descendente)', [o, t])
    if rl not in CODES: F('X-REL-CODIGO', 'Menor', 'código de ↪ fora do dicionário A.1: ' + rl, [o, t])
    if t not in N: F('V9', 'Crítico', '↪ com nó inexistente', [o, t]); continue
    if r['tname'] != N[t]['name']: F('X-REF-NOME', 'Menor', 'nome do alvo na ↪ difere do índice', [o, t])
    if o in anc(t) or t in anc(o): F('X-REF-ANC', 'Maior', '↪ entre ancestral e descendente (referência sem sentido)', [o, t])
    m = re.search(r'\bem (\d+)\.x', mot)
    if m and int(m.group(1)) != AREA(t): F('X-REF-MOTIVO', 'Menor', 'motivo cita área diferente da do lar: ' + mot, [o, t])
pares_ref = collections.Counter((r['owner'], r['target']) for r in REFS)
for k, v in pares_ref.items():
    if v > 1: F('X-REF-DUP', 'Menor', '↪ repetida com o mesmo dono e alvo', list(k))
    if (k[1], k[0]) in pares_ref: F('X-REF-CIRC', 'Menor', '↪ circular (A→B e B→A)', list(k))
pairs = collections.defaultdict(list)
for o, _, rl, d, _ in REL: pairs[(o, d)].append(rl)
for k, v in pairs.items():
    if len(v) > 1: F('X-REL-DUP', 'Menor', 'par com relações redundantes: ' + '+'.join(v), list(k))
for o, _, rl, d, _ in REL:
    if o not in N or d not in N: continue
    if d in anc(o) or o in anc(d): F('X-REL-ANC', 'Maior', 'relação entre ancestral e descendente', [o, d])
    if rl == 'IMPLEMENTADO-POR' and N[d]['tipo'] != 'TCN': F('X-REL-RESTR', 'Maior', 'IMPLEMENTADO-POR com destino não-TCN', [o, d])
    if rl == 'USA' and N[d]['tipo'] != 'TCN': F('X-REL-RESTR', 'Maior', 'USA com destino não-TCN', [o, d])
    if rl == 'ALTERNATIVA-A' and N[o]['tipo'] != N[d]['tipo']: F('X-REL-RESTR', 'Maior', 'ALTERNATIVA-A entre tipos diferentes', [o, d])

# ---------------------------------------------------------------- sobreposições, glossário e UR
SOB = 0
for c in linhas_tabela(secao(RELACOES, 'Sobreposições')):
    SOB += 1
    a, b = c[1].split(' ↔ ')
    ia, ib = a.split(' ')[0], b.split(' ')[0]
    for x, xs in ((ia, a), (ib, b)):
        if x not in N: F('X-SOB', 'Crítico', 'SOB com nó inexistente', [c[0], x])
        elif N[x]['name'] != xs[len(x) + 1:]: F('X-SOB', 'Menor', 'nome em SOB ≠ índice', [c[0], x])
    if ia in anc(ib) or ib in anc(ia): F('X-SOB', 'Maior', 'SOB entre ancestral e descendente', [c[0]])
GLOSSARIO = rd('glossario.md')
for c in linhas_tabela(secao(GLOSSARIO, 'Homônimos')):
    if c[2].split(' ')[0] not in N: F('X-GLOSS', 'Maior', 'glossário aponta para nó inexistente', [c[0]])
for c in linhas_tabela(secao(GLOSSARIO, 'Nomes anteriores')):
    if c[0] not in N or N[c[0]]['name'] != c[2]: F('X-GLOSS', 'Maior', 'alias de nó inexistente ou com nome atual diferente do índice', [c[0]])
UR = linhas_tabela(secao(rd('fontes.md'), 'Mapeamento do UR'))
for c in UR:
    for x in re.split(r',\s*', c[2]):
        if re.match(r'\d', x) and x not in N: F('X-UR', 'Maior', 'UR cita ID inexistente', [c[0], x])

# ---------------------------------------------------------------- contagens de controle
C = collections.OrderedDict()
C['nos'] = len(N)
C['por_nivel'] = dict(sorted(collections.Counter(lvl(i) for i in N).items()))
C['por_tipo'] = dict(sorted(collections.Counter(n['tipo'] for n in N.values()).items()))
C['TCN'] = len(TCN); C['relacoes'] = len(REL); C['referencias'] = len(REFS); C['sobreposicoes'] = SOB
C['ur_itens'] = len(UR); C['csu_sem_apl'] = len(no_apl)
with open(A.esperado or os.path.join(A.dir, 'esperado.json'), encoding='utf-8') as f:
    ESP = json.load(f)
ESP['por_nivel'] = {int(k): v for k, v in ESP['por_nivel'].items()}
for k, v in C.items():
    if ESP.get(k) != v: F('X-CONTAGEM', 'Maior', 'contagem difere do esperado: %s=%s (esperado %s)' % (k, v, ESP.get(k)))

# ---------------------------------------------------------------- saída
sys.stdout.reconfigure(encoding='utf-8')
SEVORD = {'Crítico': 0, 'Maior': 1, 'Menor': 2}
FIND.sort(key=lambda f: (SEVORD[f['sev']], f['codigo'], f['msg'], f['ids']))
if A.out:
    with open(A.out, 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'contagens': C, 'achados': FIND}, f, ensure_ascii=False, indent=1)
print('CONTAGENS:', ' '.join('%s=%s' % (k, v) for k, v in C.items()))
byc = collections.Counter((f['sev'], f['codigo']) for f in FIND)
print('ACHADOS por (severidade, código):')
for (s, c), v in sorted(byc.items(), key=lambda x: (SEVORD[x[0][0]], x[0][1])): print('  %-8s %-22s %d' % (s, c, v))
tot = collections.Counter(f['sev'] for f in FIND)
print('Total de achados:', len(FIND), '| Críticos:', tot['Crítico'], '| Maiores:', tot['Maior'], '| Menores:', tot['Menor'])
