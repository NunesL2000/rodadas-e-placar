# Rodadas e Placar

Versão inicial em desenvolvimento.

Gera rodadas de turno único e calcula a classificação por resultados informados. Aplicação local de linha de comando.

## Requisitos e uso

A verificação usou Python 3.13.3 no Windows. Python 3.10 é referência e ainda não foi ensaiado. Na pasta deste projeto, execute no PowerShell:

```powershell
python app.py '{"times":["A","B"],"jogos":[{"casa":"A","fora":"B","gols_casa":2,"gols_fora":1}]}'
```

O argumento é uma solicitação JSON completa; a resposta JSON aparece na saída padrão. Erros retornam código 1.

## Testes

```powershell
python teste.py
```

## Limites

Classificação por pontos, saldo, gols e nome; a tabela gera confrontos por rodada em turno único, com uma folga quando necessário. Para pontuar, informe os resultados em jogos. Não há fase eliminatória.

## Evidência de teste

A suíte e os ensaios com Python 3.13.3 no Windows verificaram pares distintos, folgas, gols, classificação, duplicatas e resultados inválidos.

## Pendências e privacidade

A checagem de nomes repetidos ignora espaços externos e preserva a caixa. Em resultados, use o nome da equipe conforme cadastrado. A tabela tem turno único e não busca equilíbrio de mandos. Torneios grandes e outras versões seguem sem ensaio.

## Contribuição e licença

Inclua equipes e resultados fictícios e o critério esperado de desempate. Consulte a [licença MIT](LICENSE).
