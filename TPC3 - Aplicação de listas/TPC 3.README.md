# Relatório do TPC1

**Data:** 09-10-2025  
**Autor:** Patrícia Carvalho Gomes

## Resumo

Aplicação em Python para manipular listas de inteiros, permitindo criar listas aleatórias ou inseridas pelo utilizador e realizar operações como soma, média, maior/menor elemento, ordenação e pesquisa. Possui menu interativo até o utilizador optar por sair.

---

## Objetivo

Permitir ao utilizador manipular listas de números inteiros de forma interativa, realizando operações básicas e verificações de ordenação.

---

## Funcionalidades

- **1:** Criar lista aleatória (1-100)  
- **2:** Ler lista do utilizador  
- **3:** Calcular soma  
- **4:** Calcular média  
- **5:** Maior elemento  
- **6:** Menor elemento  
- **7:** Verificar ordem crescente (Sim/Não)  
- **8:** Verificar ordem decrescente (Sim/Não)  
- **9:** Procurar elemento (devolve posição ou -1)  
- **0:** Sair e mostrar lista atual  

---

## Observações

- Lista interna é substituída pelas opções 1 ou 2.  
- Operações 3-9 verificam se a lista existe antes de executar.  
- Menu é exibido repetidamente até opção 0.
- Na opção 9 ele retorna o numero da lista e a posição mas tambem tem um none na saída, não consegui corrigir esse erro

---

## Resultados de Teste

| Operação | Entrada/Configuração | Resultado |
|----------|--------------------|-----------|
| Criar lista aleatória | Opção 1 | `[89,38,52]` |
| Ler lista do utilizador | Opção 2, quantidade de elementos = 3 | `[1,2,3]` |
| Soma | Lista `[1,2,3]` | `6` |
| Média | Lista `[1,2,3]` | `2.0` |
| Maior | Lista `[1,2,3]` | `3` |
| Menor | Lista `[1,2,3]` | `1` |
| Ordenada crescente | Lista `[1,2,3]` | `Sim` |
| Ordenada decrescente | Lista `[1,2,3]` | `Não` |
| Procurar elemento | Elemento `3` | `3 está na lista na posição 2` |
|                    | Elemento 10 | '-1' |
| Sair | Opção 0 | Lista final `[1,2,3]`, "Até a proxima!" |