---
title: "Documento"
type: entidade
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/dominio/minimundo.md, raw/diagramas/, raw/politicas/, raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf]
tags: [entidade, documento]
---

# Documento

Arquivo anexado a um paciente (e, segundo o relato, a um prontuário), guardado no Object Storage. [confirmado]

## Atributos
| Atributo | Observação |
|---|---|
| Nome do arquivo, descrição, chave no storage, data de upload, paciente, prontuário | campos [relatado] (só relato anterior) |

## Relacionamentos
- N documentos : 1 [paciente](paciente.md) (coluna `id_paciente`)

## Onde aparece
| Fonte | Como aparece |
|---|---|
| Minimundo | não |
| MER e relacional | não |
| Diagrama de classes | não |
| MongoDB (Lab 02) | não |
| Esquema físico (políticas SQL e labs) | tabela `documentos`; bucket `clinicodonto-documentos` (Lab 05) |

## Regras de negócio e casos de uso
- Regras: [RN07](../regras-de-negocio/rn07-dentista-acessa-so-o-que-e-seu.md)
- Casos de uso: nenhum

## Política de acesso
[`documentos`](../politicas/documentos.md)

## Pendências
[C06](../historico/questoes-documentais/c06-entidades-ausentes-em-algum-modelo.md)

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md) · [Diagramas MER](diagramas-mer.md) · [Diagramas UML](../fontes/diagramas-uml.md) · [Relatório dos laboratórios](../../raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf) · [Políticas SQL](../../raw/politicas/)

## Implementação no código do ZIP atual

- `Documento` é entidade JPA na tabela `documentos`, com UUID, `idPaciente`, `idProntuario`, dente, tipo, descrição, nome original, chave do Storage e data de upload.
- O serviço valida existência de paciente e prontuário e verifica se o prontuário pertence ao paciente informado.
- O upload associado valida tamanho máximo de 10 MB e MIME types PDF, JPEG e PNG.
- Os vínculos são campos UUID simples, não associações JPA explícitas.
- Existe também um endpoint de upload direto no pacote `Storage`, que não persiste metadados de `Documento`.
