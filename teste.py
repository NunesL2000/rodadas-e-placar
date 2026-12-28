from app import executar

def invalid(a):
    try:
        executar(a)
    except (ValueError, TypeError):
        return
    raise AssertionError('Esperava erro')
EX = {'times': ['A', 'B'], 'jogos': [{'casa': 'A', 'fora': 'B', 'gols_casa': 2, 'gols_fora': 1}]}
r = executar(EX)
assert r['classificacao'][0]['time'] == 'A' and r['classificacao'][0]['pontos'] == 3
assert executar({'times': ['A', 'B']})['classificacao'][0]['pontos'] == 0
invalid({'times': ['A', 'A']})
invalid({'times': ['A', ' A ']})
invalid({'times': ['A', []]})
invalid({**EX, 'jogos': [{'casa': [], 'fora': 'B', 'gols_casa': 1, 'gols_fora': 0}]})
invalid({'times': ['A', 'B'], 'jogos': [{'casa': 'A', 'fora': 'A', 'gols_casa': 0, 'gols_fora': 0}]})
print('Testes aprovados')
rodadas = executar({'times': ['A', 'B', 'C', 'D', 'E']})['rodadas']
assert len(rodadas) == 5
assert len({tuple(sorted(j.values())) for r in rodadas for j in r}) == 10
assert all((len({t for j in r for t in j.values()}) == 4 for r in rodadas))

invalid({**EX, 'jogos': [*EX['jogos'], {'casa':'B','fora':'A','gols_casa':1,'gols_fora':0}]})
