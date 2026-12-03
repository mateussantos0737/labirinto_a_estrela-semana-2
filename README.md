# Labirinto A* — Protótipo 1 (Semana 2)

Nesta etapa, o projeto implementa a estrutura básica do ambiente e das classes. O algoritmo A* ainda não está implementado.

## Requisitos
- Python 3
- Executar a partir da pasta do projeto: `python -m unittest discover -s tests`

## Estrutura
- `Labirinto`: representa a grade, início, objetivo e obstáculos; valida posições e consulta vizinhos.
- `No`: guarda posição, pai e custo acumulado.
- `BuscaAStar`: estrutura inicial, sem a lógica de busca.
- `Visualizador`: apresenta o mapa no terminal.

## Representação
A grade usa `0` para células livres e `1` para obstáculos. Posições são tuplas `(linha, coluna)`.
