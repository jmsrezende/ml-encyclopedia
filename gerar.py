#!/usr/bin/env python3
"""Gera dados.js, usado por index.html, a partir de indice.md.

Uso: python3 gerar.py    Rode sempre que o índice mudar.
"""
import json, os, re

NO = re.compile(r' *- \*\*([\d.]+)\*\* (.+?) · tipo=\w+(?: · \w+=[\w,]+)*(?: — (.+))?$')
REF = re.compile(r'( *)- ↪ \[→ ([\d.]+)\] .+? · relação=\S+ · motivo=(.+)$')

def gerar(indice):
    """Recebe o texto de indice.md e devolve o conteúdo de dados.js."""
    corpo = indice.replace('\r', '').partition('\n## IDs retirados\n')[0]
    versao = re.search(r'^\| Versão do índice \| \*\*([\d.]+)\*\*', corpo, re.M)
    nos, refs, pilha = [], [], []     # pilha de (recuo, id)
    for linha in corpo.split('\n'):
        m = NO.match(linha)
        if m:
            nos.append([m[1], m[2], m[3] or ''])
            pilha.append((len(linha) - len(linha.lstrip(' ')), m[1]))
            continue
        m = REF.match(linha)
        if m:
            dono = next((i for r, i in reversed(pilha) if r == len(m[1]) - 2), None)
            if dono: refs.append([dono, m[2], m[3]])

    def lista(itens):
        return ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in itens)

    return ('// Gerado por gerar.py a partir de indice.md. Não edite.\n'
            'const DADOS = {"versao":%s,\n"nos":[\n%s\n],\n"refs":[\n%s\n]};\n'
            % (json.dumps(versao[1] if versao else ''), lista(nos), lista(refs)))

if __name__ == '__main__':
    pasta = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(pasta, 'indice.md'), encoding='utf-8') as f:
        texto = gerar(f.read())
    with open(os.path.join(pasta, 'dados.js'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)
    print('dados.js gerado')
