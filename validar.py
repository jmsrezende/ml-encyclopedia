#!/usr/bin/env python3
"""Confere a integridade de indice.md e relacoes.md (especificacao.md) e se dados.js está em dia.

Uso: python3 validar.py [pasta]    Sai com código 1 se houver erro.
"""
import collections, os, re, sys

sys.dont_write_bytecode = True
from gerar import gerar

PASTA = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding='utf-8')
sys.setrecursionlimit(10000)

def ler(nome):
    with open(os.path.join(PASTA, nome), encoding='utf-8') as f:
        return f.read().replace('\r', '')

ERROS = []
def erro(msg): ERROS.append(msg)

ID = re.compile(r'^([1-9]\d*\.0|[1-9]\d*(\.[1-9]\d*)+)$')
CODIGOS = {'PRE', 'DEP', 'APLICA-SE-EM', 'IMPLEMENTADO-POR', 'USA', 'ALTERNATIVA-A', 'ESPECIALIZA', 'VER'}
DOM, IMP, MAT = 'BAS|INT|AVA|EXP|FRO', 'FUN|CPL|ESP|EME', 'CON|EME|EXP|LEG'
NAT = 'MAT|EST|TEO|CMP|PRG|ENG|PRT|PSQ|ARQ|OPS|SEG|NEG|HUM|ITD'
CLASSE = r' · dom=(?:%s) · imp=(?:%s) · nat=(?:%s)(?:,(?:%s))*' % (DOM, IMP, NAT, NAT)
CAMPOS = {'ORG': '', 'CNC': CLASSE, 'MTD': CLASSE, 'CSU': CLASSE, 'CMT': CLASSE,
          'TCN': CLASSE + r' · mat=(?:%s)' % MAT}
GAVETA = re.compile(r'^(outros|diversos|miscel[âa]nea|geral|etc\.?|pendente|t[óo]picos avan[çc]ados)$', re.I)

def pai(i):
    if i.endswith('.0'): return None
    partes = i.split('.')[:-1]
    return '.'.join(partes) if len(partes) > 1 else partes[0] + '.0'

def ancestral(a, b):
    p = pai(b)
    while p:
        if p == a: return True
        p = pai(p)
    return False

# ---------------------------------------------------------------- índice
indice = ler('indice.md')
corpo, _, resto = indice.partition('\n## IDs retirados\n')
if not resto: erro('seção "IDs retirados" ausente')
retirados = set(re.findall(r'^\| ([\d.]+) \|', resto, re.M))

NOS, RECUO, REFS = {}, [], []     # id -> (nome, tipo); pilha de (recuo, id)
for n, linha in enumerate(corpo.split('\n'), 1):
    if re.match(r'\s*- \*\*', linha):
        m = re.match(r'( *)- \*\*([\d.]+)\*\* (.+?) · tipo=(\w+)(.*)$', linha)
        if not m or m[4] not in CAMPOS or not re.fullmatch(CAMPOS[m[4]] + r'(?: — .+)?', m[5]):
            erro('linha %d: nó fora do formato' % n); continue
        recuo, i, nome, tipo = len(m[1]), m[2], m[3], m[4]
        if not ID.match(i): erro('%s: ID inválido' % i)
        if i in NOS: erro('%s: ID duplicado' % i)
        if i in retirados: erro('%s: ID retirado está em uso' % i)
        if GAVETA.match(nome): erro('%s: nome proibido "%s"' % (i, nome))
        if pai(i) and pai(i) not in NOS: erro('%s: pai ausente ou depois do filho' % i)
        for ref in REFS:
            if ancestral(ref['dono'], i): erro('linha %d: ↪ antes de um descendente de %s' % (ref['linha'], ref['dono']))
        NOS[i] = (nome, tipo); RECUO.append((recuo, i))
    elif re.match(r'\s*- ↪', linha):
        m = re.match(r'( *)- ↪ \[→ ([\d.]+)\] (.+?) · relação=(\S+) · motivo=(.+)$', linha)
        dono = m and next((i for r, i in reversed(RECUO) if r == len(m[1]) - 2), None)
        if not dono: erro('linha %d: ↪ fora do formato ou sem dono' % n); continue
        REFS.append({'linha': n, 'dono': dono, 'alvo': m[2], 'nome': m[3], 'rel': m[4]})

irmaos = collections.Counter((pai(i), nome.strip().lower()) for i, (nome, _) in NOS.items())
for (p, nome), v in irmaos.items():
    if v > 1: erro('%s: filhos com o mesmo nome "%s"' % (p or 'raiz', nome))

for r in REFS:
    onde = 'linha %d: ↪' % r['linha']
    if r['alvo'] not in NOS: erro('%s para nó inexistente %s' % (onde, r['alvo'])); continue
    if NOS[r['alvo']][0] != r['nome']: erro('%s com nome diferente do índice (%s)' % (onde, r['alvo']))
    if r['rel'] not in CODIGOS: erro('%s com código inválido %s' % (onde, r['rel']))
    if ancestral(r['dono'], r['alvo']) or ancestral(r['alvo'], r['dono']): erro('%s entre ancestral e descendente' % onde)
for (dono, alvo), v in collections.Counter((r['dono'], r['alvo']) for r in REFS).items():
    if v > 1: erro('%s: ↪ repetida para %s' % (dono, alvo))

# ---------------------------------------------------------------- relações
REL = []
for linha in ler('relacoes.md').split('\n'):
    if not re.match(r'\| \d', linha): continue
    m = re.match(r'\| ([\d.]+) \| (.+?) \| (\S+) \| ([\d.]+) \| (.+?) \|$', linha)
    if not m: erro('relação fora do formato: ' + linha); continue
    o, nome_o, cod, d, nome_d = m.groups()
    rotulo = '%s %s %s' % (o, cod, d)
    if cod not in CODIGOS: erro(rotulo + ': código inválido')
    faltam = [x for x in (o, d) if x not in NOS]
    if faltam: erro(rotulo + ': nó inexistente'); continue
    if (NOS[o][0], NOS[d][0]) != (nome_o, nome_d): erro(rotulo + ': nome diferente do índice')
    if cod in ('IMPLEMENTADO-POR', 'USA') and NOS[d][1] != 'TCN': erro(rotulo + ': destino deve ser TCN')
    if o == d or ancestral(o, d) or ancestral(d, o): erro(rotulo + ': relação de um nó consigo, ancestral ou descendente')
    REL.append((o, cod, d))
for (o, d), v in collections.Counter((o, d) for o, _, d in REL).items():
    if v > 1: erro('%s → %s: mais de uma relação no mesmo par' % (o, d))

pre = collections.defaultdict(list)
for o, cod, d in REL:
    if cod == 'PRE': pre[o].append(d)
estado = {}
def visita(u):
    estado[u] = 'aberto'
    for v in pre.get(u, []):
        if estado.get(v) == 'aberto': erro('ciclo em PRE passando por ' + v)
        elif v not in estado: visita(v)
    estado[u] = 'fechado'
for u in list(pre):
    if u not in estado: visita(u)

# ---------------------------------------------------------------- dados da página
if not os.path.exists(os.path.join(PASTA, 'dados.js')) or ler('dados.js') != gerar(indice):
    erro('dados.js ausente ou desatualizado: rode python3 gerar.py')

# ---------------------------------------------------------------- saída
if not NOS: erro('nenhum nó encontrado')
for e in ERROS: print('ERRO ', e)
print('nós=%d referências=%d relações=%d erros=%d' % (len(NOS), len(REFS), len(REL), len(ERROS)))
sys.exit(1 if ERROS else 0)
