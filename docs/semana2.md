# Entrega 2 — Protótipo 1

## Foco
Infraestrutura e estrutura do ambiente, sem implementação do algoritmo A*.

## O que foi preparado
- Representação de grade com células livres e obstáculos.
- Armazenamento das posições inicial e objetivo.
- Validação de posições e consulta de vizinhos ortogonais.
- Classe `No` para armazenar posição, pai e custo.
- Estrutura inicial de `BuscaAStar`, sem núcleo implementado.
- Visualizador simples no terminal.
- Testes unitários para o labirinto e a classe `No`.

## Testes
Executar na raiz do projeto:
`python -m unittest discover -s tests`

## Próxima etapa
Na Entrega 3, implementaremos o núcleo de A*
