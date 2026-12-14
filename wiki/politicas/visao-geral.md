---
title: "Políticas de acesso (RLS) por tabela"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/politicas/]
tags: [rls, politicas, supabase, seguranca, permissoes]
---

# Políticas de acesso (RLS) por tabela

Origem: 12 scripts SQL em `raw/politicas/`, uma pasta por tabela. Todos usam `CREATE POLICY ... TO authenticated` com `USING` e `WITH CHECK`. **[confirmado]**

## Matriz de permissões
`C` criar, `R` ler, `U` atualizar, `D` excluir. "Atende" significa ter ao menos uma consulta com o paciente.

| Tabela | Recepcionista | Dentista |
|---|---|---|
| `pacientes` | C R U D | R só de pacientes que atende |
| `dentistas` | C R U D | R e U só do próprio cadastro (`usuario_id = auth.uid()`) |
| `recepcionistas` | R e U só do próprio cadastro | sem política |
| `especialidade` | C R U D | R |
| `categoria_equip` | C R U D | R |
| `equipamento` | C R U D | R |
| `consultas` | C R U D | R e U só das próprias (`id_dentista`); sem C e D |
| `consulta_equipamento` | R de todos | R das próprias consultas; C nas próprias consultas; sem U e D |
| `pagamento` | C R U D | R só dos pagamentos das próprias consultas |
| `prontuario` | R de todos | R, C e U dos pacientes que atende; sem D |
| `documentos` | R de todos | R, C e U dos pacientes que atende; sem D |

## Cada tabela, escrita por extenso
- [`pacientes`](pacientes.md): A recepcionista administra todos os pacientes. O dentista só enxerga os pacientes que atende.
- [`dentistas`](dentistas.md): A recepcionista administra os dentistas. Cada dentista vê e altera apenas o próprio cadastro.
- [`recepcionistas`](recepcionistas.md): Cada recepcionista só vê e altera o próprio cadastro.
- [`especialidade`](especialidade.md): A recepcionista administra as especialidades. O dentista só consulta.
- [`categoria_equip`](categoria-equip.md): A recepcionista administra as categorias de equipamento. O dentista só consulta.
- [`equipamento`](equipamento.md): A recepcionista administra os equipamentos. O dentista só consulta.
- [`consultas`](consultas.md): A recepcionista administra todas as consultas. O dentista vê e atualiza só as suas, e não cria nem exclui.
- [`consulta_equipamento`](consulta-equipamento.md): Registra quais equipamentos foram usados em cada consulta. Só o dentista da consulta registra.
- [`pagamento`](pagamento.md): A recepcionista administra todos os pagamentos. O dentista só consulta os das próprias consultas.
- [`prontuario`](prontuario.md): O dentista escreve nos prontuários dos pacientes que atende. A recepcionista só lê.
- [`documentos`](documentos.md): Documentos anexados a pacientes: a recepcionista só lê, e o dentista lê, cria e altera os dos pacientes que atende.

## Funções usadas nas políticas
`public.is_recepcionista()`, `public.is_dentista()`, `public.auth_dentista_id()` e `auth.uid()`. As **definições** das funções não estão nos scripts **[pendente]**. `auth_recepcionista_id()` e `proteger_usuario_id()` aparecem só em relatos anteriores e não nos scripts **[relatado]**.


## Relação com o backend Spring atual

As matrizes acima descrevem os scripts SQL arquivados em `raw/politicas/`; elas não devem ser interpretadas automaticamente como permissões já aplicadas pelo backend atual. No ZIP da aplicação, `SecurityConfig` exige JWT válido em todas as rotas, mas não apresenta autorização por perfil. Também não foi demonstrado que o JWT do usuário seja propagado pela conexão JDBC para que o PostgreSQL aplique as políticas em nome desse usuário. Essa diferença permanece aberta em [P04](../pendencias/p04-rls-ativo-e-conexao-do-backend.md).

## Observações
- **`assistente_dentista.sql`** contém apenas "não tem": não há política nem ator "assistente" em outras fontes (**C16**).
- **Recepcionista não escreve em prontuário, documentos nem `consulta_equipamento`**; quem registra o uso de equipamento é o dentista. Os comentários de `categoria_equip.sql` falam em "instrumentais e kits", termos que não aparecem no Minimundo.
- **Sem política de INSERT/DELETE em `recepcionistas`**: pela regra do RLS, o que não tem política é negado. **[inferido]**
- **Não há `ALTER TABLE ... ENABLE ROW LEVEL SECURITY`** nos scripts; confirmar que está ativado no banco. **[pendente]**
- O RLS controla **linhas**, não colunas: o dentista pode atualizar qualquer campo das próprias consultas, inclusive data e horário, enquanto o caso de uso "Reagendar consulta" é da recepcionista. **[inferido]**
- As políticas valem para o papel `authenticated` do Supabase. Se o Spring Boot acessa o banco por conexão direta, o RLS pode não se aplicar a essas chamadas. **[pendente]**

## Coerência com outras fontes
Condiz com os [casos de uso](../fontes/diagramas-uml.md): recepcionista agenda e registra pagamentos; dentista consulta agenda e mexe no prontuário. Nomes físicos das tabelas: ver [Diagramas MER](../entidades/diagramas-mer.md) (**C15**).

## Fontes
- Scripts: [`categoria_equip`](../../raw/politicas/categoria_equip.sql), [`consulta`](../../raw/politicas/consulta.sql), [`consulta_equipamento`](../../raw/politicas/consulta_equipamento.sql), [`dentista`](../../raw/politicas/dentista.sql), [`documentos`](../../raw/politicas/documentos.sql), [`equipamento`](../../raw/politicas/equipamento.sql), [`especialidade`](../../raw/politicas/especialidade.sql), [`paciente`](../../raw/politicas/paciente.sql), [`pagamento`](../../raw/politicas/pagamento.sql), [`prontuario`](../../raw/politicas/prontuario.sql), [`recepcionista`](../../raw/politicas/recepcionista.sql), [`assistente_dentista`](../../raw/politicas/assistente_dentista.sql).
