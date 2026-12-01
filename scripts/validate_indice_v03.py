#!/usr/bin/env python3
"""
Validador do Índice Mestre da ML Engineering Encyclopedia (v0.1 -> linha de base; v0.2: parâmetro --esperado; v0.3: resolução de versões, formato DEC-0019)
Lê APENAS os arquivos Markdown publicados (nunca a fonte de geração).
Implementa V1..V14 (Anexo A.3 da Especificação Mestra v1.0.0), os itens (1)-(12) de
AUD-HIE (seção 12.3) e verificações adicionais de consistência entre registros.
Uso:  python3 validate_indice_v03.py --dir <pasta1> [<pasta2> ...] --out <pasta de saída> [--esperado esperado_v03.json]
--dir aceita várias pastas em ordem de prioridade; para cada registro usa-se o primeiro arquivo encontrado entre
NOME_v1.1.0.md, NOME_v0.3.md, NOME_v0.2.md e NOME.md (nesta ordem de sufixo, pasta a pasta).
Determinístico: mesma entrada => mesma saída (ordem estável, sem datas na saída).
"""
import re, sys, json, hashlib, argparse, collections, os

P = argparse.ArgumentParser()
P.add_argument('--dir', nargs='+', default=['/mnt/user-data/uploads'])
P.add_argument('--out', default='.')
P.add_argument('--prefix', default='ML_Engineering_Encyclopedia_')
P.add_argument('--esperado', default=None, help='JSON com contagens esperadas (modo v0.2); sem ele, usa as contagens do relatório v0.1')
A = P.parse_args()

SUFIXOS = ['_v1.1.0', '_v0.3', '_v0.2', '']
def path_of(name):
    for d in A.dir:
        for sf in SUFIXOS:
            p = os.path.join(d, A.prefix + name + sf + '.md')
            if os.path.exists(p): return p
    raise FileNotFoundError(name)
def rd(name):
    return open(path_of(name), encoding='utf-8').read().replace('\r', '')

FILES = ['Especificacao_Mestra','Indice_Mestre','Registro_de_Progresso','Registro_de_Relacoes','Registro_de_Tecnologias',
         'Relatorio_Parte2','Visoes_Derivadas','Checkpoint_CP-0002','Glossario','Historico_de_Checkpoints',
         'Registro_de_Auditorias','Registro_de_Decisoes','Registro_de_Exclusoes_e_UR','Registro_de_Fontes',
         'Registro_de_IDs_Retirados','Registro_de_Lacunas_Adiados_XR','Registro_de_Sobreposicoes']
HASH = {}
for f in FILES:
    HASH[os.path.basename(path_of(f))] = hashlib.sha256(open(path_of(f), 'rb').read()).hexdigest()

FIND = []   # (codigo, severidade, mensagem, ids)
def F(code, sev, msg, ids=None): FIND.append({'codigo': code, 'sev': sev, 'msg': msg, 'ids': ids or []})
INFO = collections.OrderedDict()

# ---------------------------------------------------------------- parse índice
IDX = rd('Indice_Mestre').split('\n')
pat = re.compile(r'^(\s*)- \*\*([\d.]+)\*\* (.*?) · tipo=(\w+)(.*)$')
N, ORDER, REFS = {}, [], []
NINDENT = {}
for ln, s in enumerate(IDX, 1):
    m = pat.match(s)
    if m:
        ind, id_, name, tipo, rest = m.groups()
        desc = None
        if ' — ' in rest: rest, desc = rest.split(' — ', 1)
        d = {'id': id_, 'name': name, 'tipo': tipo, 'line': ln, 'desc': desc}
        for k in ['dom','imp','nat','lar','st','mat','ver']:
            mm = re.search(r' · %s=([^ ·]+)' % k, rest)
            if mm: d[k] = mm.group(1)
        if id_ in N: F('V2','Crítico','ID duplicado no índice',[id_])
        N[id_] = d; ORDER.append(id_); NINDENT[id_] = ind
        for _r in REFS:
            if _r.get('owner') and _r['pos_ok'] and (id_.startswith(_r['owner'] + '.')) and _r['line'] < ln and not _r.get('_chk'): _r['pos_ok'] = False
        continue
    m2 = re.match(r'^(\s*)- ↪ (.*)$', s)
    if m2 and s.lstrip().startswith('- ↪ [→'):
        mm = re.match(r'^(\s*)- ↪ \[→ ([\d.]+)\] (.*?) · relação=(\S+) · motivo=(.*)$', s)
        if mm:
            ind_ref = len(mm.group(1)); own = None
            for j in range(len(ORDER) - 1, -1, -1):
                if len(NINDENT[ORDER[j]]) == ind_ref - 2: own = ORDER[j]; break
            REFS.append({'line': ln, 'owner_after': ORDER[-1], 'owner': own, 'target': mm.group(2), 'tname': mm.group(3), 'rel': mm.group(4), 'motivo': mm.group(5).strip(), 'fmt': 'DEC-0019', 'pos_ok': True})
        else: F('X-REF-SYNTAX','Maior','Linha ↪ não casa nem com 4.10 nem com DEC-0019 (linha %d)' % ln)
    elif m2 and re.match(r'^\s*- ↪ [\d.]+ → lar [\d.]+ · motivo=', s):
        mm = re.match(r'^\s*- ↪ ([\d.]+) → lar ([\d.]+) · motivo=(.*)$', s)
        REFS.append({'line': ln, 'owner_after': ORDER[-1], 'ref_id': mm.group(1), 'target': mm.group(2), 'tname': None, 'rel': None, 'motivo': mm.group(3), 'fmt': '4.10'})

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

# ---------------------------------------------------------------- V1..V14
RX = re.compile(r'^([1-9][0-9]*\.0|[1-9][0-9]*(\.[1-9][0-9]*)+)$')
bad = [i for i in N if not RX.match(i)]
if bad: F('V1','Crítico','ID fora do padrão',bad)
miss = [i for i in N if lvl(i) > 1 and par(i) not in N]
if miss: F('V3','Crítico','Nó sem pai presente',miss)
# V4: retirados
ret = rd('Registro_de_IDs_Retirados')
RET = set(re.findall(r'^\| ([\d.]+) \|', ret, re.M))
if RET & set(N): F('V4','Crítico','ID do índice consta do Registro de IDs Retirados',sorted(RET & set(N)))
# V5: prox_filho
txt = '\n'.join(IDX)
blk = txt.split('## Contadores `prox_filho`')[1].split('```')[1]
PF = {a: int(b) for a, b in re.findall(r'([\d.]+)=(\d+)', blk)}
mism = []
for p, k in CH.items():
    mx = max(int(x.split('.')[-1]) for x in k)
    if p not in PF or PF[p] < mx: mism.append(p)
if mism: F('V5','Crítico','prox_filho < maior filho (ou ausente)',mism)
extra = [p for p in PF if p not in CH]
if extra: F('V5','Menor','Contador para pai sem filhos',extra)
# V6/V7
TIPOS = {'ORG','CNC','MTD','TCN','CSU','CMT'}
DOM = {'BAS','INT','AVA','EXP','FRO'}; IMP = {'FUN','CPL','ESP','EME'}
NAT = {'MAT','EST','TEO','CMP','PRG','ENG','PRT','PSQ','ARQ','OPS','SEG','NEG','HUM','ITD'}
for i, n in N.items():
    if n['tipo'] not in TIPOS: F('V6','Crítico','tipo inválido',[i])
    if n['tipo'] == 'ORG':
        if 'dom' in n or 'imp' in n: F('V6','Crítico','ORG com dom/imp',[i])
    else:
        for k in ('dom','imp','nat','lar'):
            if k not in n: F('V7','Crítico','campo ausente: ' + k,[i])
        if n.get('dom') and n['dom'] not in DOM: F('V7','Crítico','dom inválido',[i])
        if n.get('imp') and n['imp'] not in IMP: F('V7','Crítico','imp inválido',[i])
        if n.get('nat') and not set(n['nat'].split(',')) <= NAT: F('V7','Crítico','nat inválido',[i])
# V8 (parte formal)
for i, n in N.items():
    if 'lar' in n and (n['lar'] not in N or n['lar'] != i): F('V8','Maior','lar aponta para nó diferente do próprio ID (ou inexistente)',[i])
# registros de relações
REL = []
tR = rd('Registro_de_Relacoes')
secs = tR.split('## Linhas de referência')
for l in secs[0].split('\n'):
    m = re.match(r'\| ([\d.]+) \| (.*?) \| (\S+) \| ([\d.]+) \| (.*?) \|$', l)
    if m: REL.append(m.groups())
RREF = []
if len(secs) > 1:
    for l in secs[1].split('\n'):
        m = re.match(r'\| ([\d.]+) (.*?) \| ([\d.]+) (.*?) \| (\S+) \| (.*?) \|$', l)
        if m: RREF.append(m.groups())
CODES = {'PRE','DEP','APLICA-SE-EM','IMPLEMENTADO-POR','USA','ALTERNATIVA-A','ESPECIALIZA','VER','SOBREPÕE'}
for o, on, rl, d, dn in REL:
    for x, xn in ((o, on), (d, dn)):
        if x not in N: F('V9','Crítico','destino/origem de relação inexistente',[x])
        elif N[x]['name'] != xn: F('X-REL-NOME','Menor','nome na relação difere do índice',[x])
        if x in RET: F('V11','Crítico','relação aponta para ID retirado',[x])
    if rl not in CODES: F('X-REL-CODIGO','Menor','código de relação fora do dicionário A.1: ' + rl,[o])
# V10
g = collections.defaultdict(set)
for o, _, rl, d, _ in REL:
    if rl == 'PRE': g[o].add(d)
color, cyc = {}, []
sys.setrecursionlimit(10000)
def dfs(u, st):
    color[u] = 1; st.append(u)
    for v in sorted(g[u]):
        if color.get(v) == 1: cyc.append(st[st.index(v):] + [v])
        elif v not in color: dfs(v, st)
    st.pop(); color[u] = 2
for u in sorted(g):
    if u not in color: dfs(u, [])
if cyc: F('V10','Crítico','ciclo em PRE',[c[0] for c in cyc])
# V12
TEC = {}
for l in rd('Registro_de_Tecnologias').split('\n'):
    if re.match(r'\| \d', l):
        c = [x.strip() for x in l.strip('|').split('|')]
        TEC[c[0]] = c
CLS = {'LNG','BIB','FWK','API','PRO','FDV','AMB','SOP','PEX','TRI','HWD','CLD','BDD','ARM','ORQ','OBS','DPL','PAD'}
TCN = {i for i, n in N.items() if n['tipo'] == 'TCN'}
if set(TEC) != TCN: F('V12','Crítico','TCN do índice ≠ Registro de Tecnologias',sorted(set(TEC) ^ TCN))
for i in sorted(TCN & set(TEC)):
    c = TEC[i]
    if c[2] not in CLS: F('V12','Crítico','classe_tec inválida',[i])
    if c[3] not in {'CON','EME','EXP','LEG'}: F('V12','Crítico','maturidade inválida',[i])
    if c[4] not in {'ALT','MED','BAI'}: F('V12','Crítico','volatilidade inválida',[i])
    if not (c[5] == 'NV' or re.match(r'\d{4}-\d{2}-\d{2}$', c[5])): F('V12','Crítico','verificado_em inválido',[i])
    if N[i].get('mat') != c[3] or N[i].get('ver') != c[5]: F('V12','Maior','mat/ver do índice ≠ registro',[i])
# V13
PROIB = re.compile(r'^(outros|diversos|miscel[âa]nea|geral|etc\.?|pendente|t[óo]picos avan[çc]ados)$', re.I)
ALERT = re.compile(r'\b(outros|diversos|miscel[âa]nea|etc\.?|pendente|demais|geral)\b', re.I)
for i, n in N.items():
    if PROIB.match(n['name'].strip()): F('V13','Crítico','nome proibido (N10)',[i])
    elif ALERT.search(n['name']): F('V13-ALERTA','Menor','termo da lista N10 dentro do nome (avaliar caso a caso): ' + n['name'],[i])
def norm(s): return re.sub(r'\s+', ' ', s.strip().lower())
for p, k in CH.items():
    names = collections.Counter(norm(N[c]['name']) for c in k)
    d = [c for c in k if names[norm(N[c]['name'])] > 1]
    if d: F('V13','Crítico','irmãos com o mesmo nome',d)
# V14
PR = []
for l in rd('Registro_de_Progresso').split('\n'):
    if re.match(r'\| \d', l): PR.append([x.strip() for x in l.strip('|').split('|')])
if [r[0] for r in PR] != ORDER: F('V14','Maior','Registro de Progresso ≠ índice (IDs/ordem)')
pst = collections.Counter(tuple(r[3:]) for r in PR)
INFO['progresso_padroes_status'] = {str(k): v for k, v in pst.items()}
if not all(N[i].get('st', 'ND') == 'ND' for i in N): F('V14','Maior','há nó com st≠ND; recalcular agregados')
for r in PR:
    if r[0] in N and (r[1] != N[r[0]]['name'] or r[2] != N[r[0]]['tipo']): F('X-PROG','Maior','nome/tipo do Progresso ≠ índice',[r[0]])

# ---------------------------------------------------------------- AUD-HIE (5),(8),(9),(12) e extras
CSU = [i for i, n in N.items() if n['tipo'] == 'CSU']
csu_ok = {o for o, _, rl, d, _ in REL if rl == 'APLICA-SE-EM' and N.get(o, {}).get('tipo') == 'CSU'}
no_apl = [i for i in CSU if i not in csu_ok]
if no_apl: F('X-HIE5-CSU','Maior','CSU sem relação APLICA-SE-EM (12.3 item 5): %d de %d' % (len(no_apl), len(CSU)), no_apl)
# TCN: familias de ORG
for i, n in N.items():
    if n['tipo'] == 'TCN' and N[par(i)]['tipo'] != 'ORG': F('X-TCN-PAI','Menor','TCN cujo pai não é ORG',[i])
for p, k in CH.items():
    if N[p]['tipo'] != 'ORG' and any(N[c]['tipo'] == 'TCN' for c in k): F('X-TCN-MISTO','Menor','nó não-ORG com filho TCN',[p])
mix = [p for p, k in CH.items() if N[p]['tipo'] == 'ORG' and any(N[c]['tipo'] == 'TCN' for c in k) and not all(N[c]['tipo'] == 'TCN' for c in k)]
INFO['ORG_com_TCN_e_nao_TCN'] = mix
# largura
for p, k in CH.items():
    if len(k) > 20: F('HIE12-LARGURA','Menor','>20 filhos (3.3)',[p])
    if len(k) == 1: F('HIE12-FILHO-UNICO','Menor','filho único (3.3)',[p])
INFO['largura_distribuicao'] = dict(sorted(collections.Counter(len(k) for k in CH.values()).items()))
INFO['pais_com_20_filhos'] = [p for p, k in CH.items() if len(k) == 20]
# referências: padrão 4.10 vs registro
fmts = collections.Counter(r['fmt'] for r in REFS)
INFO['refs_formato'] = dict(fmts)
# X-REF-FORMATO (v0.3): o estado da especificação (4.10) e da DEC-0019 é lido dos próprios arquivos
_spec = rd('Especificacao_Mestra'); _dec = rd('Registro_de_Decisoes')
_ver = re.search(r'\| Versão da especificação \| \*\*(\d+)\.(\d+)\.(\d+)\*\*', _spec)
_ver = tuple(int(x) for x in _ver.groups()) if _ver else (0, 0, 0)
_s410 = _spec.split('### 4.10.')[1].split('## 5.')[0]
_spec_ok = '- ↪ [→ <ID-alvo>] <Nome-alvo> · relação=<REL> · motivo=<texto curto>' in _s410 and _ver >= (1, 1, 0)
_dl = [l for l in _dec.split('\n') if l.startswith('| DEC-0019 |')]
_dec_ok = bool(_dl) and '**aprovada**' in _dl[0]
INFO['DEC-0019_estado'] = {'especificacao_versao': '.'.join(map(str, _ver)), '4.10_define_formato_DEC-0019': '- ↪ [→ <ID-alvo>] <Nome-alvo>' in _s410, 'DEC-0019_aprovada': _dec_ok}
if fmts.get('DEC-0019') and not (_spec_ok and _dec_ok):
    F('X-REF-FORMATO','Maior','Linhas ↪ no formato da DEC-0019 (pendente); a Especificação 4.10 define outro formato: %d linhas' % fmts['DEC-0019'])
if fmts.get('DEC-0019') and (_spec_ok != _dec_ok):
    F('X-REF-FORMATO','Maior','Estado inconsistente: especificação 4.10 (formato aprovado=%s) e Registro de Decisões (DEC-0019 aprovada=%s)' % (_spec_ok, _dec_ok))
if fmts.get('4.10') and _spec_ok:
    F('X-REF-FORMATO','Maior','Linhas ↪ no formato antigo (4.10 da v1.0.0) com a especificação já emendada: %d linhas' % fmts['4.10'])
# dono das refs pelo registro
OWN = []
for (oid, on, tid, tn, rl, mot) in RREF: OWN.append((oid, tid, rl, mot))
if len(OWN) != len(REFS): F('X-REF-REG','Maior','nº de ↪ no índice (%d) ≠ registro (%d)' % (len(REFS), len(OWN)))
ix = collections.Counter((r['owner'], r['target'], r['rel'], r['motivo']) for r in REFS if r['fmt'] == 'DEC-0019')
rg = collections.Counter((o, t, rl, mot.strip()) for o, t, rl, mot in OWN)
if ix != rg: F('X-REF-REG','Maior','conteúdo das ↪ (dono, alvo, relação, motivo) difere do registro',sorted({x[0] for x in (ix - rg).keys()} | {x[0] for x in (rg - ix).keys()})[:10])
# novas verificações de referências (v0.3): nome do alvo, motivo, posição, duplicata, circularidade
for r in REFS:
    if r['target'] in N and r['tname'] != N[r['target']]['name']: F('X-REF-NOME','Menor','nome do alvo na ↪ difere do índice',[r['owner'], r['target']])
    if not r['motivo']: F('X-REF-FORMATO','Maior','↪ sem motivo',[r['owner'], r['target']])
    if not r['pos_ok']: F('X-REF-POS','Menor','↪ escrita antes de um descendente do dono (deve vir após o último descendente)',[r['owner'], r['target']])
_cp = collections.Counter((r['owner'], r['target']) for r in REFS)
for k_, v_ in _cp.items():
    if v_ > 1: F('X-REF-DUP','Menor','↪ repetida com o mesmo dono e alvo',list(k_))
    if (k_[1], k_[0]) in _cp: F('X-REF-CIRC','Menor','↪ circular (A→B e B→A)',list(k_))
INFO['IND_refs_com_par_tambem_em_relacao'] = sum(1 for r in REFS if any((o == r['owner'] and d == r['target']) or (o == r['target'] and d == r['owner']) for o, _, _, d, _ in REL))
for o, t, rl, mot in OWN:
    if o not in N or t not in N: F('V9','Crítico','↪ com nó inexistente',[o, t]); continue
    if o in anc(t) or t in anc(o): F('X-REF-ANC','Maior','↪ entre ancestral e descendente (referência sem sentido)',[o, t])
    if rl not in CODES: F('X-REL-CODIGO','Menor','código de ↪ fora do dicionário A.1: ' + rl,[o, t])
    m = re.search(r'\bem (\d+)\.x', mot)
    if m and int(m.group(1)) != AREA(t): F('X-REF-MOTIVO','Menor','motivo cita área diferente da do lar: ' + mot,[o, t])
pairs = collections.defaultdict(list)
for o, _, rl, d, _ in REL: pairs[(o, d)].append(rl)
for k, v in pairs.items():
    if len(v) > 1: F('X-REL-DUP','Menor','par com relações redundantes: ' + '+'.join(v),list(k))
for o, _, rl, d, _ in REL:
    if d in anc(o) or o in anc(d): F('X-REL-ANC','Maior','relação entre ancestral e descendente',[o, d])
    if rl == 'IMPLEMENTADO-POR' and N[d]['tipo'] != 'TCN': F('X-REL-RESTR','Maior','IMPLEMENTADO-POR com destino não-TCN',[o, d])
    if rl == 'USA' and N[d]['tipo'] != 'TCN': F('X-REL-RESTR','Maior','USA com destino não-TCN',[o, d])
    if rl == 'ALTERNATIVA-A' and N[o]['tipo'] != N[d]['tipo']: F('X-REL-RESTR','Maior','ALTERNATIVA-A entre tipos diferentes',[o, d])
# SOB
SOB = []
for l in rd('Registro_de_Sobreposicoes').split('\n'):
    if l.startswith('| SOB'):
        c = [x.strip() for x in l.strip('|').split('|')]
        a, b = c[1].split(' ↔ ')
        ia, ib = re.match(r'([\d.]+) ', a).group(1), re.match(r'([\d.]+) ', b).group(1)
        SOB.append((c[0], ia, ib, c[2], c[3]))
        for x, xs in ((ia, a), (ib, b)):
            if x not in N: F('X-SOB','Crítico','SOB com nó inexistente',[c[0], x])
            elif N[x]['name'] != xs[len(x) + 1:]: F('X-SOB','Menor','nome em SOB ≠ índice',[c[0], x])
        if ia in anc(ib) or ib in anc(ia): F('X-SOB','Maior','SOB entre ancestral e descendente',[c[0]])
INFO['sob_total'] = len(SOB)
INFO['sob_com_no_de_nivel_2_ou_1'] = [s[0] for s in SOB if lvl(s[1]) <= 2 or lvl(s[2]) <= 2]
# glossário
GL = 0
for l in rd('Glossario').split('\n'):
    if re.match(r'\| (?!Termo|---)', l):
        c = [x.strip() for x in l.strip('|').split('|')]; GL += 1
        m = re.match(r'([\d.]+) ', c[2])
        if not m or m.group(1) not in N: F('X-GLOSS','Maior','glossário aponta para nó inexistente',[c[0]])
INFO['glossario_linhas'] = GL
# visões
VS = rd('Visoes_Derivadas'); V = re.split(r'\n## ', VS)[1:]
want = {'dom=FRO': {i for i, n in N.items() if n.get('dom') == 'FRO'},
        'imp=EME': {i for i, n in N.items() if n.get('imp') == 'EME'},
        'mat': {i for i, n in N.items() if n['tipo'] == 'TCN' and n.get('mat') in ('EME', 'EXP')}}
for s in V:
    h = s.split('\n')[0]; ids = set(re.findall(r'(?<![\d.])(\d+(?:\.\d+)+) ', s))
    t = want['dom=FRO'] if 'dom=FRO' in h else want['imp=EME'] if 'imp=EME' in h else want['mat']
    if ids != t: F('X-VISOES','Maior','Visão derivada ≠ filtro do índice: ' + h[:40], sorted(ids ^ t)[:10])

# ---------------------------------------------------------------- contagens x relatório/checkpoint
C = collections.OrderedDict()
C['nos'] = len(N); C['grandes_areas'] = sum(1 for i in N if lvl(i) == 1)
C['por_nivel'] = dict(sorted(collections.Counter(lvl(i) for i in N).items()))
C['por_tipo'] = dict(sorted(collections.Counter(n['tipo'] for n in N.values()).items()))
nn = [n for n in N.values() if n['tipo'] != 'ORG']
C['dom'] = dict(sorted(collections.Counter(n['dom'] for n in nn).items()))
C['imp'] = dict(sorted(collections.Counter(n['imp'] for n in nn).items()))
C['TCN'] = len(TCN); C['relacoes'] = len(REL); C['referencias'] = len(REFS); C['sobreposicoes'] = len(SOB)
C['folhas'] = sum(1 for i in N if i not in CH); C['folhas_nao_TCN'] = sum(1 for i in N if i not in CH and N[i]['tipo'] != 'TCN')
C['profundidade_maxima'] = max(lvl(i) for i in N)
C['areas_com_nivel5'] = sorted({AREA(i) for i in N if lvl(i) == 5})
C['areas_profundidade_max'] = {a: max(lvl(i) for i in N if AREA(i) == a) for a in range(1, 35)}
exp = {'nos': 3122, 'TCN': 524, 'relacoes': 210, 'referencias': 56, 'sobreposicoes': 37}
EXPLVL = {1: 34, 2: 209, 3: 858, 4: 1970, 5: 51}
if A.esperado:
    _e = json.load(open(A.esperado, encoding='utf-8'))
    exp = {k: _e[k] for k in ('nos', 'TCN', 'relacoes', 'referencias', 'sobreposicoes')}
    EXPLVL = {int(k): v for k, v in _e['por_nivel'].items()}
for k, v in exp.items():
    if C[k] != v: F('X-CONTAGEM','Maior','contagem difere do relatório/checkpoint: %s=%s (esperado %s)' % (k, C[k], v))
if C['por_nivel'] != EXPLVL: F('X-CONTAGEM','Maior','contagem por nível difere do relatório')
if A.esperado and 'por_tipo' in _e and C['por_tipo'] != _e['por_tipo']: F('X-CONTAGEM','Maior','contagem por tipo difere do esperado: %s (esperado %s)' % (C['por_tipo'], _e['por_tipo']))
if A.esperado and 'csu_sem_apl' in _e and len(no_apl) != _e['csu_sem_apl']: F('X-CONTAGEM','Maior','CSU sem APLICA-SE-EM difere do esperado: %d (esperado %d)' % (len(no_apl), _e['csu_sem_apl']))
rep = rd('Relatorio_Parte2')
INFO['Relatorio_Parte2_tabela_por_area'] = 'comparação ignorada no modo --esperado (relatório histórico da v0.1)' if A.esperado else 'comparada'
for l in ([] if A.esperado else rep.split('\n')):
    m = re.match(r'\| (\d+)\.0 \| .*? \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$', l)
    if m:
        a = int(m.group(1)); nodes = [i for i in N if AREA(i) == a]
        got = (len(nodes), sum(1 for i in nodes if lvl(i) == 2), sum(1 for i in nodes if N[i]['tipo'] == 'TCN'), sum(1 for i in nodes if N[i].get('dom') == 'FRO'))
        if got != tuple(int(x) for x in m.groups()[1:]): F('X-CONTAGEM','Maior','tabela por área do relatório difere para a área %d' % a)

# ---------------------------------------------------------------- indicadores (não são defeitos)
_agr = [i for i in no_apl if any(c in CSU for c in CH.get(i, []))]
INFO['IND_CSU_sem_APLICA-SE-EM_agrupadores_(com_filhos_CSU)'] = len(_agr)
INFO['IND_CSU_sem_APLICA-SE-EM_folhas'] = len(no_apl) - len(_agr)
INFO['IND_APLICA-SE-EM_origem_CSU'] = sum(1 for o, _, rl, _, _ in REL if rl == 'APLICA-SE-EM' and N[o]['tipo'] == 'CSU')
INFO['IND_APLICA-SE-EM_origem_nao_CSU_(direcao_de_7.2)'] = sum(1 for o, _, rl, _, _ in REL if rl == 'APLICA-SE-EM' and N[o]['tipo'] != 'CSU')
if A.esperado and 'pais27' in _e:
    INFO['IND_pais27_tipo_pai_e_tipos_filhos'] = {p: [N[p]['tipo'], dict(sorted(collections.Counter(N[c]['tipo'] for c in CH[p]).items()))] for p in _e['pais27']}
    INFO['IND_pais27_ainda_divergentes'] = sorted([p for p in _e['pais27'] if N[p]['tipo'] != 'ORG' and not any(N[c]['tipo'] == N[p]['tipo'] for c in CH[p])], key=lambda x: [int(y) for y in x.split('.')])
INFO['IND_ORG_sem_descricao_entre_os_8_agrupadores'] = [i for i in (_e.get('org8', []) if A.esperado else []) if not N[i]['desc']]
leaves_nt = [i for i in N if i not in CH and N[i]['tipo'] not in ('ORG', 'TCN')]
def n_items(nm):
    m = re.search(r'\((.*)\)', nm)
    return len([x for x in re.split(r',| e ', m.group(1)) if x.strip()]) if m else 0
INFO['IND_folhas_nao_TCN_parenteses_ge3'] = [i for i in leaves_nt if n_items(N[i]['name']) >= 3]
INFO['IND_folhas_nao_TCN_parenteses_2'] = [i for i in leaves_nt if n_items(N[i]['name']) == 2]
INFO['IND_folhas_virgula_ou_conjuncao_ou_parenteses_(proxy_textual)'] = sum(1 for i in N if i not in CH and N[i]['tipo'] != 'ORG' and (',' in re.sub(r'\(.*?\)', '', N[i]['name']) or re.search(r' e | ou ', re.sub(r'\(.*?\)', '', N[i]['name'])) or '(' in N[i]['name']))
INFO['IND_N2_nao_ORG'] = sorted([i for i in N if lvl(i) == 2 and N[i]['tipo'] != 'ORG'], key=lambda x: [int(y) for y in x.split('.')])
INFO['IND_N2_nao_ORG_sem_descricao'] = sum(1 for i in INFO['IND_N2_nao_ORG'] if not N[i]['desc'])
INFO['IND_ORG_N3_sem_descricao'] = sum(1 for i in N if lvl(i) == 3 and N[i]['tipo'] == 'ORG' and not N[i]['desc'])
INFO['IND_ORG_so_de_TCN'] = sum(1 for p, k in CH.items() if N[p]['tipo'] == 'ORG' and all(N[c]['tipo'] == 'TCN' for c in k))
ta, fa = collections.Counter(), collections.Counter()
for i, n in N.items():
    if n['tipo'] != 'ORG':
        ta[AREA(i)] += 1; fa[AREA(i)] += n['imp'] == 'FUN'
INFO['IND_areas_com_zero_FUN'] = [a for a in range(1, 35) if fa[a] == 0]
uni = tot = 0; dis = 0
for p, k in CH.items():
    kids = [c for c in k if N[c]['tipo'] != 'ORG']
    if len(kids) >= 3:
        tot += 1; uni += len({(N[c]['dom'], N[c]['imp']) for c in kids}) == 1
INFO['IND_grupos_irmaos_com_dom_imp_uniforme'] = '%d de %d' % (uni, tot)
INFO['IND_dom_EXP_nos'] = sum(1 for n in nn if n['dom'] == 'EXP')
INFO['IND_FRO_com_imp_diferente_EME'] = sum(1 for n in nn if n['dom'] == 'FRO' and n['imp'] != 'EME')
INFO['IND_EME_nao_TCN_com_dom_diferente_FRO'] = sum(1 for n in nn if n['imp'] == 'EME' and n['dom'] != 'FRO' and n['tipo'] != 'TCN')
INFO['IND_ITD_primaria'] = sum(1 for n in nn if n['nat'].split(',')[0] == 'ITD'); INFO['IND_ITD_secundaria'] = sum(1 for n in nn if 'ITD' in n['nat'].split(',')[1:])
INFO['IND_areas_sem_MTD'] = [a for a in range(1, 35) if not any(AREA(i) == a and N[i]['tipo'] == 'MTD' for i in N)]
rn = {x for o, _, _, d, _ in REL for x in (o, d)} | {x for o, t, _, _ in OWN for x in (o, t)}
INFO['IND_nos_em_alguma_relacao'] = '%d de %d' % (len(rn), len(N))
INFO['IND_areas_sem_PRE_de_origem'] = [a for a in range(1, 35) if not any(AREA(o) == a for o, _, rl, _, _ in REL if rl == 'PRE')]
INFO['IND_areas_sem_relacao_de_origem'] = [a for a in range(1, 35) if not any(AREA(o) == a for o, _, _, _, _ in REL)]
INFO['IND_TCN_com_relacao'] = len({x for o, _, _, d, _ in REL for x in (o, d)} & TCN)
INFO['IND_nos_FRO_EME_sem_registro_de_verificacao'] = len({i for i, n in N.items() if n.get('dom') == 'FRO' or n.get('imp') == 'EME'} - TCN)
ur = rd('Registro_de_Exclusoes_e_UR')
mp = [[c.strip() for c in l.strip('|').split('|')] for l in ur.split('\n') if re.match(r'\| SRC-', l)]
cited = collections.defaultdict(set)
for r in mp:
    for x in re.split(r',\s*', r[2]):
        if re.match(r'^\d', x):
            if x not in N and x not in {'1.0', '2.0', '5.0'}: F('X-UR','Maior','UR cita ID inexistente',[r[0], x])
            cited[int(x.split('.')[0])].add(r[0])
INFO['IND_UR_itens'] = len(mp)
INFO['IND_UR_areas_sem_item'] = [a for a in range(1, 35) if a not in cited]
INFO['IND_UR_areas_com_ate_2_fontes'] = [a for a in range(1, 35) if len(cited.get(a, ())) <= 2]
VER = {'SRC-0001', 'SRC-0002', 'SRC-0003', 'SRC-0004', 'SRC-0005'}
INFO['IND_UR_itens_de_fontes_consultadas'] = sum(1 for r in mp if r[0] in VER)
INFO['IND_UR_areas_com_5_fontes_consultadas'] = [a for a in range(1, 35) if len(cited.get(a, set()) & VER) >= 5]
desc = collections.Counter()
for i, n in N.items(): desc[(lvl(i), n['tipo'] == 'ORG', bool(n['desc']))] += 1
INFO['IND_descricoes_(nivel,ORG,tem)'] = {str(k): v for k, v in sorted(desc.items())}
INFO['IND_TCN_com_conjuncao_virgula_ou_parenteses_no_nome'] = sum(1 for i in TCN if re.search(r' e |,|\(', N[i]['name']))

# ---------------------------------------------------------------- saída
SEVORD = {'Crítico': 0, 'Maior': 1, 'Menor': 2}
FIND.sort(key=lambda f: (SEVORD[f['sev']], f['codigo'], f['msg'], f['ids']))
res = {'sha256': HASH, 'contagens': C, 'achados': FIND, 'indicadores': INFO}
os.makedirs(A.out, exist_ok=True)
json.dump(res, open(os.path.join(A.out, 'validador_resultados_v03.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=False)
byc = collections.Counter((f['sev'], f['codigo']) for f in FIND)
print('ACHADOS por (severidade, código):')
for (s, c), v in sorted(byc.items(), key=lambda x: (SEVORD[x[0][0]], x[0][1])): print('  %-8s %-22s %d' % (s, c, v))
print('Total de achados:', len(FIND), '| Críticos:', sum(1 for f in FIND if f['sev'] == 'Crítico'), '| Maiores:', sum(1 for f in FIND if f['sev'] == 'Maior'), '| Menores:', sum(1 for f in FIND if f['sev'] == 'Menor'))
