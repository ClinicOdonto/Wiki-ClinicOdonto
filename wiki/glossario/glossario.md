---
title: "Glossário"
type: glossario
status: rascunho
created: 2026-12-11
updated: 2026-12-14
source: [raw/relatorios/Relatorio_Banco_de_DadodosII_01.pdf, raw/dominio/minimundo.md]
tags: [glossario]
---

# Glossário

Termos usados na Wiki. Definições curtas; os detalhes estão nas páginas ligadas.

## Domínio odontológico
- **Paciente:** pessoa atendida na clínica que realiza consultas e possui registros no prontuário odontológico. Ver [Paciente](../entidades/paciente.md).
- **Dentista:** profissional com registro no CRO e vínculo a uma especialidade que atende pacientes nas consultas. Ver [Dentista](../entidades/dentista.md).
- **Recepcionista:** funcionária responsável pelo agendamento das consultas e pelo registro dos pagamentos. Ver [Recepcionista](../entidades/recepcionista.md).
- **CRO:** número de registro profissional do dentista no Conselho Regional de Odontologia. Atributo de [Dentista](../entidades/dentista.md).
- **Prontuário:** histórico clínico do paciente: data, diagnóstico, tratamento e observações. Ver [Prontuário](../entidades/prontuario.md).
- **Especialidade:** área do dentista; exemplos no Minimundo: Ortodontia, Endodontia, Implantodontia, Periodontia. Ver [Especialidade](../entidades/especialidade.md).
- **Consulta:** atendimento agendado entre paciente e dentista, registrado por uma recepcionista. Ver [Consulta](../entidades/consulta.md).
- **Pagamento:** registro financeiro gerado por cada consulta, com valor, data, forma de pagamento e status próprio. Ver [Pagamento](../entidades/pagamento.md).
- **Equipamento:** item utilizado nos atendimentos, com identificação própria, nome, marca, custo e validade. Ver [Equipamento](../entidades/equipamento.md).
- **Categoria de equipamento:** classificação dos equipamentos; exemplos no Minimundo: cirúrgicos, de esterilização, radiológicos, instrumentais. Ver [Categoria de equipamento](../entidades/categoria-equipamento.md).

## Dados e modelagem
- **MER:** modelo entidade-relacionamento (esquema conceitual). Ver [Diagramas MER](../entidades/diagramas-mer.md).
- **PK / FK:** chave primária / chave estrangeira.
- **UUID:** identificador único universal, usado como `id` nas classes.
- **Cardinalidade:** quantas ocorrências de uma entidade se ligam a outra, como `(0,n)` ou `(1,1)`. Ver [C14](../historico/questoes-documentais/c14-notacao-das-cardinalidades.md).
- **Collection e documento:** unidade de armazenamento do MongoDB; documento é o registro em JSON/BSON. Ver [Modelagem MongoDB](../sinteses/modelagem-documentos-mongodb.md).
- **ObjectId:** identificador usado em referências entre documentos do MongoDB.
- **Embutir e referenciar:** guardar um dado dentro de outro documento, ou apenas apontar para ele.
- **Entidade associativa:** tabela que resolve uma relação N:N, como `utiliza`/`consulta_equipamento`. Ver [Uso de equipamento](../entidades/uso-equipamento.md).

## Banco, segurança e desempenho
- **RLS:** *Row Level Security*: o banco filtra linhas por usuário. Ver [Políticas de acesso](../politicas/visao-geral.md).
- **Política (policy):** regra do RLS para uma operação em uma tabela.
- **`auth.uid()`:** função do Supabase que devolve o id do usuário autenticado.
- **Supabase:** plataforma com PostgreSQL gerenciado, autenticação e storage.
- **Neon:** hospedagem de PostgreSQL usada entre os Labs 02 e 04. Ver [C01](../historico/questoes-documentais/c01-banco-usado-no-lab-02.md).
- **MongoDB Atlas:** serviço em nuvem do MongoDB.
- **Object Storage / bucket:** armazenamento de arquivos; o bucket é o contêiner (`clinicodonto-documentos`). Ver [Armazenamento de documentos](../sinteses/armazenamento-de-documentos.md).
- **S3:** protocolo de acesso a object storage usado no Lab 05.
- **Cache-Aside:** padrão de cache em que a aplicação lê o cache, cai no banco se faltar e invalida nas escritas. Ver [Cache-Aside](../sinteses/cache-aside.md).
- **TTL:** tempo de vida de um item no cache.
- **Redis / Caffeine:** tecnologias de cache citadas nos Labs 04 e 06. Ver [C03](../historico/questoes-documentais/c03-cache-da-listagem-de-recepcionistas.md).
- **Escalabilidade vertical e horizontal:** mais recursos em uma máquina, ou mais máquinas. Ver [Escalabilidade](../sinteses/escalabilidade.md).
- **ACID / CAP / BASE:** propriedades de transações e trocas em sistemas distribuídos. Ver [CAP, ACID e BASE](../sinteses/cap-acid-base.md).
- **Bloqueio otimista (`@Version`):** controle de concorrência por número de versão. Ver [Concorrência otimista](../sinteses/concorrencia-otimista.md).
- **HTTP 409:** código "Conflict", devolvido quando a versão enviada está desatualizada.

## Desenvolvimento
- **Spring Boot:** framework Java do backend.
- **Controller, Service, Repository:** camadas do backend. Ver [Arquitetura backend](../sinteses/arquitetura-backend.md).
- **Postman:** ferramenta usada para testar endpoints.

## Wiki
- **LLM Wiki:** base de conhecimento em Markdown mantida por um agente de IA. Ver [Organização da Wiki](../sinteses/organizacao-da-wiki.md).
- **OKF:** *Open Knowledge Format*: pasta de arquivos Markdown com frontmatter YAML, em que `type` é obrigatório.
- **Frontmatter:** bloco YAML no topo de cada página.
- **Etiquetas de evidência:** `[confirmado]`, `[relatado]`, `[inferido]`, `[pendente]`. Ver [Organização da Wiki](../sinteses/organizacao-da-wiki.md).
- **Ingestão, consulta e revisão:** as três operações do agente sobre a wiki.
