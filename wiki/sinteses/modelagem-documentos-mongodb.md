---
title: "Modelagem orientada a documentos (MongoDB)"
type: sintese
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [mongodb, nosql, modelagem]
---

# Modelagem orientada a documentos (MongoDB)

## Definição
Os dados ficam em **coleções** de **documentos**. Cada relacionamento pode ser **embutido** (dentro do documento) ou **referenciado** (por `ObjectId`). *(conceito geral)*

## Como funciona — critérios registrados pela equipe **[confirmado]**
- **Embutir** quando a relação é 1:1, o dado não existe sem o documento pai e quase sempre é lido junto. Uma leitura traz tudo.
- **Referenciar** quando a entidade existe de forma independente e participa de várias relações 1:N. Embutir geraria duplicação e inconsistência (ex.: mudar o telefone do paciente exigiria alterar todas as consultas antigas).

## Aplicação no ClinicOdonto
Banco `ClinicOdonto` com 5 collections e decisões de embutir/referenciar em [Lab 02](../labs/2026-08-26-modelagem-funcoes-politicas.md) e na [decisão de modelagem](../decisoes/modelagem-mongodb-embutir-vs-referenciar.md).

## Exemplo
Documento de `Consultas` (ilustração **[inferido]**): `{ data, horario, status, paciente_id, dentista_id, recepcionista_id, pagamento: {...}, tratamento: {...} }`.

## Relação com outros conceitos
[Modelo de domínio](../entidades/modelo-de-dominio.md).

## Fontes e evidências
- [Relatório — Lab 02, p. 3–4](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf)
