---
title: "CAP, ACID e BASE"
type: sintese
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [cap, acid, base, consistencia]
---

# CAP, ACID e BASE

## Definição
- **ACID** (transações): Atomicidade, Consistência, Isolamento e Durabilidade.
- **CAP** (sistemas distribuídos): diante de uma **partição de rede**, é preciso escolher entre **Consistência** e **Disponibilidade**.
- **BASE**: *Basically Available, Soft state, Eventually consistent*, alternativa que aceita consistência eventual.

*(definições gerais; o relatório só nomeia os conceitos)*

## Aplicação no ClinicOdonto
- **Escritas** com consistência forte e isolamento: [bloqueio otimista](concorrencia-otimista.md). **[confirmado]**
- **Leituras** priorizando disponibilidade (**AP**): dados em cache podem estar defasados até o TTL ou a invalidação, e o endpoint pode responder mesmo com o banco indisponível. **[confirmado]**

## Exemplo
Banco fora do ar: `GET /recepcionistas` ainda responde com a lista em cache (disponibilidade), mas um `PUT` falha (consistência). **[inferido]** a partir da descrição do Lab 06.

## Relação com outros conceitos
[Cache-Aside](cache-aside.md) · [Escalabilidade](escalabilidade.md).

## Fontes e evidências
- [Relatório — Lab 06](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf)
