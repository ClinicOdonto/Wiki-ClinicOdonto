---
title: "Atores do ClinicOdonto"
type: sintese
status: em-revisao
created: 2026-12-11
updated: 2026-12-13
source: [raw/dominio/minimundo.md, raw/diagramas/diagrama-casos-de-uso.png, raw/politicas/, projeto ClinicaOdontologica.zip]
tags: [atores, perfis, seguranca]
---

# Atores do ClinicOdonto

Esta página diferencia os atores definidos nos materiais de análise dos mecanismos de autenticação e autorização encontrados no backend.

| Ator/perfil | Nas fontes de análise | No backend atual |
|---|---|---|
| Recepcionista | Ator do Minimundo, casos de uso e políticas RLS. | Existe entidade e API de cadastro/gerenciamento. O backend exige JWT, mas não foi encontrada autorização por papel para restringir suas operações. |
| Dentista | Ator do Minimundo, casos de uso e políticas RLS. | Existe entidade e API de cadastro/consulta. O backend exige JWT, mas não foi encontrada autorização por papel para restringir suas operações. |
| Administrador | Aparece em algumas fontes como "Recepcionista/Administradora" ou em comentários de políticas. | Não foi encontrada entidade, controlador ou regra de autorização específica de administrador. |
| Paciente | Entidade do domínio, sem perfil de acesso definido no diagrama de casos de uso e nas políticas fornecidas. | Existe entidade e API de cadastro/consulta; não foi encontrada autenticação própria de paciente. |
| Assistente de dentista | Menção inconclusiva em arquivo SQL; ver C16. | Não foi encontrada implementação de perfil/entidade correspondente. |

## Autenticação e autorização no código

`SecurityConfig` configura o backend como OAuth2 Resource Server, valida JWT do Supabase e exige autenticação em todas as requisições (`anyRequest().authenticated()`).

Não foram encontradas regras `hasRole`, `hasAuthority` ou verificações equivalentes de papel nos controladores analisados. Portanto, não se deve afirmar que o backend já aplica as permissões funcionais de recepcionista e dentista descritas nas políticas RLS.

## Políticas RLS e backend

Os arquivos em `raw/politicas/` documentam políticas SQL voltadas a papéis autenticados do Supabase. Eles são uma fonte separada do código Spring. O projeto usa conexão JDBC configurada por variáveis de ambiente; o ZIP não demonstra, por si só, que a conexão do backend esteja propagando o JWT do usuário para o PostgreSQL ou que as políticas estejam sendo aplicadas por usuário final.

Ver [P04 — RLS ativo e conexão do backend](../pendencias/p04-rls-ativo-e-conexao-do-backend.md).

## Fontes
- [Minimundo](../../raw/dominio/minimundo.md).
- [Diagramas UML](../fontes/diagramas-uml.md).
- [Políticas RLS](../politicas/visao-geral.md).
- Projeto: `src/main/java/.../config/SecurityConfig.java` e módulos de domínio.
