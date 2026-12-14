---
title: "Diagramas UML do ClinicOdonto"
type: fonte
status: rascunho
created: 2026-12-11
updated: 2026-12-11
source: [raw/diagramas/diagrama-casos-de-uso.png, raw/diagramas/diagrama-de-classes.png, raw/diagramas/diagrama-de-atividade.png, raw/diagramas/diagrama-sequencia-cadastro-paciente.png, raw/diagramas/diagrama-sequencia-agendamento.png]
tags: [uml, casos-de-uso, classes, sequencia, atividade]
---

# Diagramas UML do ClinicOdonto

Diagramas feitos no Lucidchart pela equipe, arquivados como imagens separadas em `raw/diagramas/`. Para os modelos de dados, ver [Diagramas MER](../entidades/diagramas-mer.md). **[confirmado]**

## Diagrama de casos de uso
![Diagrama de casos de uso](../assets/diagramas/diagrama-casos-de-uso.png)

Sistema: **Gerenciamento de consultas**. Atores: **Recepcionista** e **Dentista**.

| Ator | Casos de uso |
|---|---|
| Recepcionista | Cadastrar consulta; Alterar status da consulta; Reagendar consulta; Registrar comparecimento; Registrar falta |
| Dentista | Consultar histórico odontológico; Registrar prontuário; Registrar evolução do tratamento; Alterar prontuário |
| Ambos | Consultar agenda de atendimento; Consultar histórico de consultas |

`Cadastrar consulta` e `Reagendar consulta` têm `«include»` de **Verificar disponibilidade**.

## Diagrama de classes
![Diagrama de classes](../assets/diagramas/diagrama-de-classes.png)

Sete classes: Especialidade, Dentista, Consulta, Paciente, Prontuário, Recepcionista e Pagamento. Todas têm `id: UUID`, construtor, getters, setters e `toString()`.

| Classe | Atributos |
|---|---|
| Especialidade | nome, descricao |
| Dentista | especialidade, cro, cpf, nome, email, telefone |
| Paciente | cpf, nome, dataNascimento (`LocalDate`), telefone, email, endereco, status |
| Recepcionista | cpf, nome, telefone, email |
| Consulta | paciente, dentista, agendamento, data (`LocalDate`), horario (`LocalTime`), observacoes, status |
| Prontuário | paciente, diagnostico, tratamento, dataRegistro, observacao |
| Pagamento | consulta, valor (`BigDecimal`), dataPagamento, formaPagamento, status |

Rótulos de multiplicidade como desenhados: Especialidade `0..*` — Dentista `1..1`; Dentista `0..*` — Consulta `1..1`; Paciente `0..*` — Consulta `1..1`; Consulta `1..1` — Recepcionista `0..*`; Consulta `1..1` — Pagamento `1..1`; Recepcionista `0..*` — Pagamento `1..1`; Prontuário `0..*` — Paciente `1..1`. A posição dos rótulos difere da usada no MER (**C14**). **Equipamento não aparece** (**C06**); `Agendamento` é usado como tipo de atributo sem ser desenhado como classe.

## Diagrama de atividade — agendamento
![Diagrama de atividade](../assets/diagramas/diagrama-de-atividade.png)

Raias: Recepcionista e Sistema. A recepcionista acessa a agenda, seleciona paciente e dentista e informa data e horário. O sistema verifica a disponibilidade; se livre, registra a consulta e exibe a confirmação; se ocupado, informa a indisponibilidade e a recepcionista **tenta outro horário** (volta à verificação) ou **cancela o agendamento**.

## Diagramas de sequência (mantidos como imagens extras)
Ficaram fora da lista de diagramas citada pela equipe, mas permanecem porque os textos abaixo dependem deles. Podem ser removidos se a equipe preferir.

**Cadastro de paciente**

![Sequência: cadastro de paciente](../assets/diagramas/diagrama-sequencia-cadastro-paciente.png)

Participantes: Recepcionista/Administradora, Interface, Controlador, Serviço e Repositório de Pacientes e Banco de Dados. Se o **CPF já existe**, o serviço falha e a interface exibe "CPF já cadastrado"; se está **disponível**, o repositório grava e o fluxo confirma "Paciente cadastrado com sucesso".

**Agendamento de consulta**

![Sequência: agendamento de consulta](../assets/diagramas/diagrama-sequencia-agendamento.png)

Participantes: Recepcionista/Administradora, Interface de Agendamento, `ConsultaController`, `PacienteRepository`, `DentistaRepository` e `ConsultaRepository`. O controlador verifica se paciente e dentista existem, depois a disponibilidade na data e hora; se ocupado, erro "o dentista já possui uma consulta agendada nesse horário"; se livre, salva e confirma. Não há camada Service nesta figura (**C09**); o ator "Administradora" é a **C08**.

## Regras que os diagramas confirmam
CPF de paciente único (sequência de cadastro) e sem conflito de horário para o dentista (sequência de agendamento e atividade).

## Fontes
Imagens em `raw/diagramas/`, com cópias para exibição em `wiki/assets/diagramas/`.
