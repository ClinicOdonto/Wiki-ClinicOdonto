---
title: "P09 — Método getVersion da entidade Recepcionista"
type: pendencia
status: em-revisao
created: 2026-12-13
updated: 2026-12-13
source: [projeto ClinicaOdontologica.zip]
tags: [pendencia, recepcionista, concorrencia-otimista]
---

# P09 — Método getVersion da entidade Recepcionista

- **Tipo:** Inconsistência estática no código
- **Situação:** aberta

## Evidência no projeto enviado

A entidade `Recepcionista` declara o campo `versao` anotado com `@Version`, mas também declara explicitamente:

```java
public Object getVersion() {
}
```

O método não retorna valor. Já `RecepcionistaService.atualizar` chama `existente.getVersion().equals(dados.getVersion())`.

## Impacto

O método tem tipo de retorno diferente de `void`, mas não contém instrução `return`. Isso caracteriza erro de compilação Java no arquivo enviado. Além disso, a comparação de versão depende de um getter que deveria devolver o valor da versão persistida.

A entidade também usa Lombok `@Getter` e `@Setter`; o campo chama-se `versao`, de modo que o getter gerado para esse campo segue esse nome (`getVersao`), não substituindo automaticamente o método `getVersion` declarado manualmente.

## Próximo passo

A equipe deve revisar o getter e validar a compilação e o teste de atualização concorrente. Esta Wiki apenas registra a inconsistência; nenhum código foi alterado e o build não foi executado nesta revisão.

## Fonte

`src/main/java/com/example/ClinicaOdontologica/Recepcionista/Recepcionista.java` e `RecepcionistaService.java`.
