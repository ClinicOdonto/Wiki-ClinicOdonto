---
title: "Fonte — Minimundo"
type: fonte
status: estavel
created: 2026-12-11
updated: 2026-12-14
source: [raw/dominio/minimundo.md]
tags: [fonte, minimundo, dominio]
---

# Fonte — Minimundo

- **Tipo:** texto narrativo do domínio (transcrição literal)
- **Data da transcrição:** 2026-12-11
- **Autoria:** equipe ClinicOdonto
- **Versão:** única arquivada
- **Arquivo(s) em `raw/`:** [`raw/dominio/minimundo.md`](../../raw/dominio/minimundo.md)

## O que contém

Texto de referência do domínio da clínica odontológica para informatização dos processos administrativos, financeiros e clínicos (pacientes, consultas, prontuários, pagamentos e equipamentos utilizados nos atendimentos). **[confirmado]**

### Entidades, atributos e valores de domínio descritos

- **[Paciente](../entidades/paciente.md):** CPF, nome completo, data de nascimento, telefone, e-mail e endereço; realiza diversas consultas ao longo do tempo e possui vários registros em seu prontuário odontológico. **[confirmado]**
- **[Dentista](../entidades/dentista.md):** CPF, nome, telefone, e-mail e número de registro profissional (CRO); vinculado a uma **[especialidade](../entidades/especialidade.md)** odontológica (exemplos citados: Ortodontia, Endodontia, Implantodontia e Periodontia); atende diversos pacientes por meio das consultas realizadas. **[confirmado]**
- **[Recepcionista](../entidades/recepcionista.md):** CPF, nome, telefone e e-mail; responsável pelo agendamento das consultas e pelo registro dos pagamentos efetuados pelos pacientes. **[confirmado]**
- **[Consulta](../entidades/consulta.md):** data, horário e observações referentes ao atendimento realizado; associada a um único paciente, um único dentista responsável e uma recepcionista que realizou seu agendamento; status representando sua situação atual (`agendada`, `confirmada`, `realizada` ou `cancelada`). **[confirmado]**
- **[Pagamento](../entidades/pagamento.md):** gerado por cada consulta referente ao serviço prestado (1:1), com valor, data do pagamento, forma de pagamento (exemplos: PIX, cartão de crédito, cartão de débito ou dinheiro) e status próprio (exemplos: pago, pendente ou cancelado); registrado pela recepcionista. **[confirmado]**
- **[Prontuário](../entidades/prontuario.md):** vários registros no histórico odontológico do paciente, cada um contendo data do registro, diagnóstico, tratamento realizado e observações clínicas. **[confirmado]**
- **[Equipamento](../entidades/equipamento.md) e [Categoria de equipamento](../entidades/categoria-equipamento.md):** cada equipamento possui identificação própria, nome, marca, custo e data de validade, sendo classificado em categorias (exemplos: cirúrgicos, de esterilização, radiológicos ou instrumentais). **[confirmado]**
- **[Uso de equipamento](../entidades/uso-equipamento.md):** vários equipamentos podem ser utilizados em uma consulta e um mesmo equipamento em diversas consultas ao longo do tempo (N:N), registrando-se a data de uso em cada consulta realizada. **[confirmado]**

## Páginas que usam

- **Visão e modelagem:** [Visão geral do projeto](../sinteses/visao-geral-do-projeto.md), [Modelo de domínio](../entidades/modelo-de-dominio.md), [Diagramas MER](../entidades/diagramas-mer.md), [Glossário](../glossario/glossario.md).
- **Entidades:** [Paciente](../entidades/paciente.md), [Dentista](../entidades/dentista.md), [Recepcionista](../entidades/recepcionista.md), [Especialidade](../entidades/especialidade.md), [Consulta](../entidades/consulta.md), [Pagamento](../entidades/pagamento.md), [Prontuário](../entidades/prontuario.md), [Equipamento](../entidades/equipamento.md), [Categoria de equipamento](../entidades/categoria-equipamento.md), [Uso de equipamento](../entidades/uso-equipamento.md).
- **Atores:** [Visão geral dos atores](../atores/visao-geral.md), [Dentista](../atores/dentista.md), [Recepcionista](../atores/recepcionista.md).
- **Regras de negócio:** [RN03](../regras-de-negocio/rn03-consulta-com-paciente-dentista-e-recepcionista.md), [RN04](../regras-de-negocio/rn04-cada-consulta-gera-um-pagamento.md), [RN05](../regras-de-negocio/rn05-pagamento-registrado-pela-recepcionista.md), [RN09](../regras-de-negocio/rn09-uso-de-equipamento-registrado-pelo-dentista.md), [RN10](../regras-de-negocio/rn10-status-da-consulta.md).
- **Pendências relacionadas:** [P01](../pendencias/p01-quem-confirma-a-consulta.md), [P02](../pendencias/p02-estoque-de-equipamentos.md), [P03](../pendencias/p03-status-de-falta-e-comparecimento.md).

## Limitações

- Texto narrativo: não define chaves primárias ou estrangeiras, tipos de dados nem fluxos detalhados de casos de uso. **[confirmado]**
- Não especifica unicidade de CPF, verificação de conflito de horário, transições permitidas de status nem quem confirma a consulta (`P01` e `P03`). **[confirmado]**
- Não menciona quantidade/estoque de equipamentos (`P02`) nem a entidade [Documento](../entidades/documento.md), introduzida no Lab 05. **[confirmado]**
