---
title: "Ator — Administrador"
type: ator
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/diagramas/diagrama-sequencia-cadastro-paciente.png, raw/diagramas/diagrama-sequencia-agendamento.png, raw/politicas/]
tags: [ator, administrador, pendencia]
---

# Ator — Administrador

**Não há perfil de administrador separado** nas fontes ingeridas.

## Onde aparece
- Nos dois diagramas de sequência, o ator se chama **"Recepcionista/Administradora"**. **[confirmado]**
- Nos comentários de `categoria_equip.sql`, `documentos.sql` e `pagamento.sql`, a recepcionista é chamada de **"Recepcionista (ADM)"**. **[confirmado]**
- O diagrama de casos de uso tem só Recepcionista e Dentista. **[confirmado]**
- As políticas só distinguem `is_recepcionista()` e `is_dentista()`.

## Interpretação
A leitura mais simples é que a **recepcionista exerce o papel administrativo** (cadastra dentistas, pacientes, especialidades, equipamentos e categorias). **[inferido]** A equipe deve confirmar se haverá um perfil próprio de administrador (**C08**).

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas RLS](../politicas/visao-geral.md) · [Atores](visao-geral.md)

## Implementação no código do ZIP atual

Na aplicação do ZIP atual não foi encontrada entidade, controlador ou configuração de autorização específica para administrador. A menção a administrador nas fontes de análise não comprova um perfil implementado no backend.
