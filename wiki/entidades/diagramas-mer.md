---
title: "Diagramas MER — conceitual, relacional e do Minimundo"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/mer-conceitual.png, raw/diagramas/modelo-relacional.png, raw/dominio/minimundo.md, raw/politicas/]
tags: [mer, modelo-relacional, chaves, cardinalidade]
---

# Diagramas MER

Esta é a **única página com os diagramas de entidade-relacionamento**: o conceitual e o relacional da equipe, e o ER derivado do Minimundo.

## Modelo conceitual (MER)
![MER conceitual](../assets/diagramas/mer-conceitual.png)

| Entidade | Atributos |
|---|---|
| Especialidade | id, nome |
| Dentista | id, cro, telefone, cpf, nome, email |
| Paciente | id, email, cpf, nome, telefone, data_nasc, endereco |
| Recepcionista | id, nome, cpf, telefone, email |
| Consulta | id, hora, data, observacoes, status |
| Pagamento | id, status, forma_pag, valor, data_pag |
| Prontuario | id, data_registro, diagnostico, tratamento, observacao |
| Equipamento | id, marca, nome, validade, custo |
| Categoria_equip | id, descricao |

Relacionamentos e cardinalidades como desenhados: *especializa-se* (Especialidade `(0,n)` — Dentista `(1,1)`); *atende* (Dentista `(1,1)` — Consulta `(0,n)`); *realiza* (Paciente `(1,1)` — Consulta `(0,n)`); *possui* (Paciente `(1,1)` — Prontuario `(0,n)`); *Gera* (Consulta `(1,1)` — Pagamento `(1,1)`); *agenda* (Recepcionista `(1,1)` — Consulta `(0,n)`); *registra* (Recepcionista `(1,1)` — Pagamento `(0,n)`); *utiliza* (Consulta `(0,n)` — Equipamento `(0,n)`, atributo `data_uso`); *pertence* (Equipamento `(1,1)` — Categoria_equip `(0,n)`). **[confirmado]**

## Modelo relacional
![Modelo relacional](../assets/diagramas/modelo-relacional.png)

| Tabela | Colunas (PK, FK) |
|---|---|
| Especialidade | **id** (PK), **idDentista** (FK), nome |
| Dentista | **id** (PK), cro, email, telefone, cpf, nome |
| Paciente | **id** (PK), cpf, nome, data_nasc, telefone, email, endereco |
| Recepcionista | **id** (PK), cpf, nome, telefone, email |
| Consulta | **id** (PK), **idPaciente**, **idDentista**, **idRecepcionista**, **idPagamento** (FK), data, hora, observacoes, status |
| Pagamento | **id** (PK), **idRecepcionista** (FK), valor, data_pag, forma_pag, status |
| Prontuario | **id** (PK), **idPaciente** (FK), diagnostico, tratamento, data_registro, observacao |
| Equipamento | **id** (PK), nome, marca, validade, custo |
| Categoria_equip | **id** (PK), **idEquipamento** (FK), descricao |
| utiliza | **id** + **id** (PK composta, duas FK), data_uso |

Todas as colunas aparecem como `INT` no desenho; isso parece ser padrão da ferramenta e não o tipo real **[inferido]**. A entidade aparece grafada "Recpcionista" nos dois desenhos.

## ER derivado do Minimundo
```mermaid
erDiagram
    PACIENTE ||--o{ CONSULTA : realiza
    DENTISTA ||--o{ CONSULTA : atende
    RECEPCIONISTA ||--o{ CONSULTA : agenda
    RECEPCIONISTA ||--o{ PAGAMENTO : registra
    CONSULTA ||--|| PAGAMENTO : gera
    PACIENTE ||--o{ PRONTUARIO : possui
    ESPECIALIDADE ||--o{ DENTISTA : classifica
    CATEGORIA_EQUIP ||--o{ EQUIPAMENTO : agrupa
    CONSULTA ||--o{ UTILIZA : registra
    EQUIPAMENTO ||--o{ UTILIZA : utilizado
```
Desenhado a partir do texto do [Minimundo](../../raw/dominio/minimundo.md), com as cardinalidades dele. Difere do MER da equipe em Especialidade–Dentista e Equipamento–Categoria (**C12**).

## Comparação das relações entre as fontes
| Relação | Minimundo | Relacional (onde está a FK) | Esquema físico (políticas SQL) |
|---|---|---|---|
| Especialidade — Dentista | cada dentista tem uma especialidade | `Especialidade.idDentista` | não aparece |
| Equipamento — Categoria | equipamentos classificados em categorias | `Categoria_equip.idEquipamento` | não aparece |
| Consulta — Pagamento | cada consulta gera um pagamento (1:1) | `Consulta.idPagamento`; rótulos `(0,1)`/`(1,1)` | `pagamento.id_consulta` |
| Pagamento — Recepcionista | recepcionista registra pagamentos | `Pagamento.idRecepcionista` | não aparece |
| Consulta — Dentista, Paciente, Recepcionista | 1:N | `Consulta.idDentista/idPaciente/idRecepcionista` | `consultas.id_dentista`, `id_paciente` |
| Prontuário — Paciente | vários registros por paciente | `Prontuario.idPaciente` | `prontuario.id_paciente` |
| Consulta — Equipamento | N:N com data de uso | tabela `utiliza` | tabela `consulta_equipamento` (`id_consulta`) |

## O que isso resolve e o que abre
- **Resolvido:** o pagamento é registrado por uma recepcionista (`Pagamento.idRecepcionista`, relação *registra*). Equipamento, categoria e uso de equipamento **existem** no MER, no relacional e nas políticas SQL; só faltam no diagrama de classes e no MongoDB (**C06**).
- **C12:** as FKs `Especialidade.idDentista` e `Categoria_equip.idEquipamento` seguem a leitura "um dentista, várias especialidades" e "um equipamento, várias categorias", ao contrário do Minimundo e do diagrama de classes (`Dentista.especialidade`).
- **C13:** a FK do 1:1 Consulta–Pagamento está em lados diferentes em cada fonte.
- **C04** e **C05:** o MER confirma vários prontuários por paciente e `tratamento` dentro de Prontuário.

A leitura de qual rótulo vale para qual lado é **[inferido]**; ver [Pendências e contradições](../pendencias/visao-geral.md).

## Fontes
- Imagens `mer-conceitual.png` e `modelo-relacional.png` em `raw/diagramas/`; [Minimundo](../../raw/dominio/minimundo.md); scripts em `raw/politicas/`.
