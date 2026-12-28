def executar(a):
    if not isinstance(a, dict):
        raise ValueError('Informe um objeto JSON')
    times = a.get('times')
    jogos = a.get('jogos', [])
    if not isinstance(times, list) or len(times) < 2 or any(not isinstance(t, str) or not t.strip() for t in times):
        raise ValueError('Times inválidos')
    if len({t.strip() for t in times}) != len(times):
        raise ValueError('Nomes de times repetidos')
    tabela = {t: {'time': t, 'pontos': 0, 'saldo': 0, 'gols': 0} for t in times}
    chave = []
    pares = set()
    if not isinstance(jogos, list):
        raise ValueError('Jogos inválidos')
    for j in jogos:
        if not isinstance(j, dict):
            raise ValueError('Jogo inválido')
        c, f = (j.get('casa'), j.get('fora'))
        gc, gf = (j.get('gols_casa'), j.get('gols_fora'))
        if (not isinstance(c, str) or not isinstance(f, str) or c not in tabela or f not in tabela
                or c == f or type(gc) != int or type(gf) != int or min(gc, gf) < 0
                or frozenset((c, f)) in pares):
            raise ValueError('Resultado inválido')
        pares.add(frozenset((c, f)))
        chave.append(j)
        tabela[c]['gols'] += gc
        tabela[f]['gols'] += gf
        tabela[c]['saldo'] += gc - gf
        tabela[f]['saldo'] += gf - gc
        tabela[c]['pontos'] += 3 if gc > gf else 1 if gc == gf else 0
        tabela[f]['pontos'] += 3 if gf > gc else 1 if gc == gf else 0
    agenda = []
    roda = times[:] + ([None] if len(times) % 2 else [])
    for rodada in range(len(roda) - 1):
        agenda.append([{'casa': c, 'fora': f} for c, f in zip(roda[:len(roda) // 2], reversed(roda)) if c is not None and f is not None])
        roda = [roda[0], roda[-1], *roda[1:-1]]
    return {'rodadas': agenda, 'jogos': chave, 'classificacao': sorted(tabela.values(), key=lambda x: (-x['pontos'], -x['saldo'], -x['gols'], x['time']))}
if __name__ == '__main__':
    import json, sys
    try:
        if len(sys.argv) != 2:
            raise ValueError('Informe JSON')
        print(json.dumps(executar(json.loads(sys.argv[1])), ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError) as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)
