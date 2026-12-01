#!/usr/bin/env python3
"""Verificações de consistência entre arquivos (Fase 2B, 5.1 do prompt). Independentes do validador.
Checagem de migração do índice v0.2 -> v0.3; não faz parte da validação corrente.
--b: árvore da v0.3; --a: árvore com a v0.2; --u: árvore com a v0.1. Os arquivos não levam versão no nome.
As árvores v0.1 e v0.2 não estão no repositório (o histórico git começa no CP-0004).
As checagens de checkpoint foram escritas para o CP-0004 (tag git CP-0004).
Uso: python3 consistencia.py --b <v0.3> --a <v0.2> --u <v0.1> --out <pasta com validador_resultados.json>"""
import re, json, argparse, os, collections
P = argparse.ArgumentParser(); P.add_argument('--b'); P.add_argument('--a'); P.add_argument('--u'); P.add_argument('--out', default='.')
A = P.parse_args(); PF = 'ML_Engineering_Encyclopedia_'
def rd(d, n):
    for sub in ('', 'registros', 'checkpoints', 'relatorios'):
        p = os.path.join(d, sub, PF + n + '.md')
        if os.path.exists(p): return open(p, encoding='utf-8').read()
    raise FileNotFoundError(os.path.join(d, PF + n + '.md'))
NODE = re.compile(r'^(\s*)- \*\*([\d.]+)\*\* (.*?) · tipo=(\w+)(.*)$')
def nodes(t):
    D = collections.OrderedDict()
    for s in t.split('\n'):
        m = NODE.match(s)
        if m: D[m.group(2)] = dict(nome=m.group(3), tipo=m.group(4), rest=m.group(5))
    return D
R = []   # (verificação, ok, detalhe)
def chk(n, ok, det=''): R.append({'verificacao': n, 'ok': bool(ok), 'detalhe': det})

i1 = nodes(rd(A.u, 'Indice_Mestre')); i2 = nodes(rd(A.a, 'Indice_Mestre')); i3 = nodes(rd(A.b, 'Indice_Mestre'))
chk('IDs da v0.1 preservados na v0.3 (3122)', set(i1) <= set(i3), '%d de %d' % (len(set(i1) & set(i3)), len(i1)))
chk('IDs da v0.2 preservados e na mesma ordem (3688)', list(i2) == list(i3))
ren = {i for i in i2 if i2[i]['nome'] != i3[i]['nome']}; tip = {i for i in i2 if i2[i]['tipo'] != i3[i]['tipo']}
rest = {i for i in i2 if i2[i]['rest'] != i3[i]['rest']}
chk('nomes alterados = 11', len(ren) == 11, str(sorted(ren)))
chk('tipos alterados = 5', len(tip) == 5, str(sorted(tip)))
chk('demais campos alterados só nos ORG com descrição (9) e nos 4 CNC reclassificados de tipo sem mudança de campos', rest <= {'2.3.2.3', '21.5.2.2', '21.5.2.5', '22.1.3.5', '24.4.2.1', '24.6.4', '25.1.3.5', '29.4.9', '34.4.2.2'}, str(sorted(rest)))
ap = ' '.join(i3[i]['rest'] for i in ('2.3.2.3',)); chk('2.3.2.3 é ORG sem dom/imp/nat/lar', i3['2.3.2.3']['tipo'] == 'ORG' and not re.search(r'(dom|imp|nat|lar)=', ap))
chk('TCN: 532 e mat/ver inalterados', sum(1 for v in i3.values() if v['tipo'] == 'TCN') == 532 and all(i2[i]['rest'] == i3[i]['rest'] for i in i3 if i3[i]['tipo'] == 'TCN'))
# Progresso
def prog(t): return {m.group(1): (m.group(2), m.group(3)) for l in t.split('\n') for m in [re.match(r'\| ([\d.]+) \| (.*?) \| (\w+) \| ', l)] if m}
p3 = prog(rd(A.b, 'Registro_de_Progresso')); p2 = prog(rd(A.a, 'Registro_de_Progresso'))
chk('Progresso v0.3: mesmos IDs, ordem e (nome, tipo) do índice', list(p3) == list(i3) and all(p3[i] == (i3[i]['nome'], i3[i]['tipo']) for i in i3))
chk('Progresso: só as 16 linhas esperadas mudaram', {i for i in p3 if p3[i] != p2[i]} == ren | tip, str(sorted({i for i in p3 if p3[i] != p2[i]})))
# Tecnologias
t2 = rd(A.a, 'Registro_de_Tecnologias'); tid = {m.group(1) for l in t2.split('\n') for m in [re.match(r'\| (\d[\d.]*) \|', l)] if m}
chk('Registro de Tecnologias v0.2 continua válido para a v0.3 (mesmo conjunto de TCN, nomes iguais)', tid == {i for i, v in i3.items() if v['tipo'] == 'TCN'} and all(i3[m.group(1)]['nome'] == m.group(2) for l in t2.split('\n') for m in [re.match(r'\| (\d[\d.]*) \| (.*?) \|', l)] if m))
# Relações
def rels(t): return [m.groups() for l in t.split('\n') for m in [re.match(r'\| ([\d.]+) \| (.*?) \| (\S+) \| ([\d.]+) \| (.*?) \|$', l)] if m]
r1 = rels(rd(A.u, 'Registro_de_Relacoes')); r3 = rels(rd(A.b, 'Registro_de_Relacoes'))
k = lambda r: (r[0], r[2], r[3]); s1 = {k(r) for r in r1}; s3 = {k(r) for r in r3}
rem = s1 - s3; add = s3 - s1
chk('Relações removidas = 3 (18.3.1 DEP, 27.3 VER, 5.4.1.5→24.4.2.1)', rem == {('18.3.1', 'DEP', '18.3.2.1'), ('27.3', 'VER', '19.2'), ('5.4.1.5', 'IMPLEMENTADO-POR', '24.4.2.1')}, str(sorted(rem)))
chk('Relações acrescentadas = 27 (25 CSU + 2 TCN de 5.4.1.5)', len(add) == 27 and sum(1 for a in add if a[1] == 'APLICA-SE-EM' and i3[a[0]]['tipo'] == 'CSU') == 25, str(len(add)))
chk('Nomes nas relações iguais aos do índice v0.3', all(i3[r[0]]['nome'] == r[1] and i3[r[3]]['nome'] == r[4] for r in r3))
chk('Nenhuma relação sobre IMPLEMENTADO-POR/USA com destino não-TCN', all(i3[r[3]]['tipo'] == 'TCN' for r in r3 if r[2] in ('IMPLEMENTADO-POR', 'USA')))
chk('Relações 5.4.1.5 → TCN (24.4.2.1.1 e 24.4.2.1.2)', {('5.4.1.5', 'IMPLEMENTADO-POR', '24.4.2.1.1'), ('5.4.1.5', 'IMPLEMENTADO-POR', '24.4.2.1.2')} <= s3)
chk('Total de relações = 234', len(r3) == 234)
# Referências: índice x registro
L3 = rd(A.b, 'Indice_Mestre').split('\n'); refs = []; owner_stack = []
for ln, s in enumerate(L3):
    m = NODE.match(s)
    if m: owner_stack.append((len(m.group(1)), m.group(2))); continue
    mm = re.match(r'^(\s*)- ↪ \[→ ([\d.]+)\] (.*?) · relação=(\S+) · motivo=(.*)$', s)
    if mm:
        ind = len(mm.group(1)); o = [x for x in reversed(owner_stack) if x[0] == ind - 2][0][1]
        refs.append((o, mm.group(2), mm.group(4), mm.group(5).strip()))
reg = rd(A.b, 'Registro_de_Relacoes').split('## Linhas de referência')[1]
regr = [(m.group(1), m.group(3), m.group(5), m.group(6).strip()) for l in reg.split('\n') for m in [re.match(r'\| ([\d.]+) (.*?) \| ([\d.]+) (.*?) \| (\S+) \| (.*?) \|$', l)] if m]
regr2 = [(a, b, c, d) for a, b, c, d in regr]
chk('Registro de Relações (↪) = linhas ↪ do índice (dono, alvo, relação, motivo), 55', sorted((o, t, r, m) for o, t, r, m in refs) == sorted((a, b, c, d) for a, b, c, d in regr2) and len(refs) == 55)
chk('Nenhum código APL no índice nem no registro', not any(r[2] == 'APL' for r in refs) and 'APL |' not in reg)
# Visões
import importlib.util
vs = rd(A.b, 'Visoes_Derivadas')
def ids_of(h): 
    sec = [s for s in re.split(r'\n## ', vs)[1:] if h in s.split('\n')[0]][0]; return set(re.findall(r'(?<![\d.])(\d+(?:\.\d+)+) ', sec))
def rest_of(i): return i3[i]['rest']
fro = {i for i, v in i3.items() if 'dom=FRO' in v['rest']}; eme = {i for i, v in i3.items() if 'imp=EME' in v['rest']}
mat = {i for i, v in i3.items() if v['tipo'] == 'TCN' and re.search(r'mat=(EME|EXP)', v['rest'])}
chk('Visões derivadas = filtros do índice v0.3', ids_of('dom=FRO') == fro and ids_of('imp=EME') == eme and ids_of('mat') == mat, '%d / %d / %d' % (len(fro), len(eme), len(mat)))
# Decisões, especificação, lacunas
sp = rd(A.b, 'Especificacao_Mestra'); dc = rd(A.b, 'Registro_de_Decisoes'); lc = rd(A.b, 'Registro_de_Lacunas_Adiados_XR')
chk('Especificação 1.1.0: cabeçalho, 4.10, 4.8, V15 e histórico', all(x in sp for x in ['**1.1.0**', '- ↪ [→ <ID-alvo>] <Nome-alvo> · relação=<REL> · motivo=<texto curto>', 'ID do nó-alvo', '| V15 |', '| 1.1.0 | 2026-11-09 |', 'v1.1.0.*']) and '→ lar <ID do lar>' not in sp.split('### 4.10.')[1].split('## 5.')[0])
chk('DEC-0019 aprovada e demais DEC (0013-0018, 0020-0025) ainda propostas', '**aprovada**' in [l for l in dc.split('\n') if l.startswith('| DEC-0019 |')][0] and all('| proposta |' in [l for l in dc.split('\n') if l.startswith('| DEC-%04d |' % n)][0] for n in list(range(13, 19)) + list(range(20, 26))))
chk('LAC-0008 resolvida; as outras 17 LAC inalteradas', '**resolvida**' in [l for l in lc.split('\n') if l.startswith('| LAC-0008 |')][0] and sum(1 for l in lc.split('\n') if l.startswith('| LAC-') and l.rstrip().endswith('| aberta |')) == 17)
# Checkpoint e histórico
vr = json.load(open(os.path.join(A.out, 'validador_resultados.json'), encoding='utf-8')); C = vr['contagens']
cp = rd(A.b, 'Checkpoint_CP-0004'); hi = rd(A.b, 'Historico_de_Checkpoints')
sev = collections.Counter(f['sev'] for f in vr['achados'])
chk('CP-0004: contagens (nós, TCN, relações, referências, SOB) iguais às do validador', all(x in cp for x in ['nós=%d' % C['nos'], 'TCN=%d' % C['TCN'], 'relações=%d' % C['relacoes'], 'referências ↪=%d' % C['referencias'], 'sobreposições=%d' % C['sobreposicoes']]))
chk('CP-0004: achados do validador (críticos/maiores/menores) iguais', ('%d críticos, %d maiores, %d menores' % (sev['Crítico'], sev['Maior'], sev['Menor'])) in cp, str(dict(sev)))
chk('CP-0004: forma de aprovação normativa `APROVO <ID ou escopo>` e nenhuma aprovação inventada', '`APROVO <ID ou escopo>`' in cp and 'Nenhuma aprovação' in cp)
chk('Histórico de checkpoints v0.3 lista CP-0001 a CP-0004', all(('| CP-000%d |' % n) in hi for n in range(1, 5)))
# Alterações e pendências
al = open(os.path.join(A.b, 'relatorios', 'Fase2B_Registro_de_Alteracoes.md'), encoding='utf-8').read()
chk('Registro de Alterações: 11 renomeações, 5 tipos, 25 relações CSU, 55 ↪ finais', all(x in al for x in ['| Nós renomeados | 11 |', '| Nós com tipo alterado | 5 |', '| Relações APLICA-SE-EM acrescentadas a CSU | 25 |', '| Linhas ↪ ao final | 55 |']))
# contagens do arquivo original da v0.2 contra a v0.3: nenhuma diferença nos níveis
lv = lambda i: 1 if i.endswith('.0') else i.count('.') + 1
chk('Contagem por nível v0.3 = v0.2 (nenhum nó criado ou removido)', collections.Counter(lv(i) for i in i3) == collections.Counter(lv(i) for i in i2))
json.dump(R, open(os.path.join(A.out, 'consistencia_resultados.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for r in R: print('OK ' if r['ok'] else 'FALHA', r['verificacao'], '|', r['detalhe'][:100])
print('Falhas:', sum(1 for r in R if not r['ok']), 'de', len(R))
