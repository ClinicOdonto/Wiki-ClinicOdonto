---
title: "Cadastrar consulta"
type: caso-de-uso
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-casos-de-uso.png]
tags: [caso-de-uso, cadastrar-consulta]
---

# Cadastrar consulta

- **Ator:** Recepcionista
- **Origem:** diagrama de casos de uso ([Diagramas UML](../fontes/diagramas-uml.md))

## Descrição
Agenda uma consulta entre um paciente e um dentista. [confirmado]

## Fluxo
1. A recepcionista acessa a agenda, seleciona o paciente e o dentista e informa data e horário.
2. O sistema verifica se paciente e dentista existem; se não, exibe erro "paciente ou dentista não encontrado".
3. O sistema executa [Verificar disponibilidade](verificar-disponibilidade.md) (`«include»`).
4. **Horário livre:** registra a consulta e exibe a confirmação.
5. **Horário ocupado:** informa a indisponibilidade; a recepcionista informa **outro horário** (volta ao passo 3) ou **cancela o agendamento**.

Fonte: diagramas de atividade e de sequência de agendamento. [confirmado]

## Entidades envolvidas
[Consulta](../entidades/consulta.md), [Paciente](../entidades/paciente.md), [Dentista](../entidades/dentista.md)

## Regras de negócio
[RN02](../regras-de-negocio/rn02-sem-conflito-de-horario-do-dentista.md), [RN03](../regras-de-negocio/rn03-consulta-com-paciente-dentista-e-recepcionista.md), [RN11](../regras-de-negocio/rn11-horario-indisponivel.md)

## Permissões no banco (RLS)
Só a recepcionista cria consultas: [`consultas`](../politicas/consultas.md).

## Pendências
[P06](../historico/questoes-documentais/p06-casos-de-uso-fora-do-diagrama.md)

## Fontes
- [Diagramas UML](../fontes/diagramas-uml.md) · [Políticas de acesso](../politicas/visao-geral.md)
