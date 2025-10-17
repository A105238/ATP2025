# Relatório do TPC4 - Aplicação para Gerar cinema

**Data:** 16-10-2025  
**Autor:** Patrícia Carvalho Gomes

## Resumo

Este trabalho teve como objetivo desenvolver uma aplicação para **gestão de salas de cinema** num centro comercial.  
A aplicação permite gerir informações sobre salas, filmes, bilhetes vendidos e disponibilidade de lugares, oferecendo uma **interface interativa** para o utilizador realizar todas as operações.

---

## 🎯 Objetivo

O objetivo principal é criar uma aplicação que permita

- Inserir novas salas com filme e capacidade;  
- Listar os filmes em exibição;  
- Registrar a venda de bilhetes;  
- Verificar a disponibilidade de lugares específicos;  
- Consultar o número total de lugares disponíveis por sala.

---

## Resultados Obtidos

| Operação                           | Filme       | Detalhes / Lugares        | Resultado / Disponibilidade |
|-----------------------------------|------------|--------------------------|----------------------------|
| Inserção de Sala                   | Twilight   | Total de lugares: 150    | Sala adicionada            |
| Inserção de Sala                   | Hannibal   | Total de lugares: 200    | Sala adicionada            |
| Listagem de Cinema                 | -          | -                        | `[150, [], 'Twilight']`  `[200, [], 'Hannibal']` |
| Venda de Bilhetes                  | Twilight   | Lugares: 12, 13, 45      | Bilhetes vendidos          |
| Venda de Bilhetes                  | Hannibal   | Lugares: 1, 2, 3, 4      | Bilhetes vendidos          |
| Disponibilidade Total de Lugares   | Twilight   | -                        | 147 lugares disponíveis    |
| Disponibilidade Total de Lugares   | Hannibal   | -                        | 196 lugares disponíveis    |
| Verificação de Disponibilidade     | Twilight   | Lugar: 2                 | True                        |
| Estado Final do Cinema             | -          | -                        | `[[150, [12, 13, 45], 'Twilight'], [200, [1, 2, 3, 4], 'Hannibal']]` |
