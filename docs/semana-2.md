# Semana 2 · Confirmar antes de escribir

Esta práctica continúa el [laboratorio de la semana 1](semana-1.md). La
operación `actualizar_estado_pedido` es ficticia y solo cambia un catálogo en
memoria durante una ejecución del programa. No llama a OpenAI ni modifica un
pedido real. Las [notas de aprendizaje](semana-2-notas.md) registran las
observaciones con fecha.

## 1. Preparar una propuesta

Desde la raíz del repositorio, con las dependencias instaladas:

```bash
python -m labs.pedidos_escritura '{"id":"PED-001","estado":"enviado"}'
```

Python valida el nombre de la herramienta, el permiso simulado, el formato del
ID, el estado permitido y la existencia del pedido. Después muestra el cambio
propuesto: `PED-001: en preparación → enviado`. **Todavía no lo aplica.**

## 2. Aprobar o rechazar

Para aprobar, escribí exactamente `CONFIRMAR PED-001 enviado` cuando aparezca
el pedido de confirmación. Verás un JSON con el estado anterior y el actual.
Si escribís otra cosa, presionás Enter sin texto o cerrás la entrada, la
operación se rechaza. La confirmación se obtiene en la terminal, fuera del JSON
de la propuesta: un modelo no puede aprobarse a sí mismo agregando un campo.

Al terminar el proceso, el catálogo vuelve a sus valores iniciales en la
siguiente ejecución. Esta práctica enseña el control de la escritura, no la
persistencia de datos.

## 3. Probar límites

```bash
python -m labs.pedidos_escritura '{"id":"PED-001","estado":"enviado"}' --sin-permiso
python -m labs.pedidos_escritura '{"id":"PED-999","estado":"enviado"}'
python -m labs.pedidos_escritura '{"id":"PED-001","estado":"cancelado"}'
python -m labs.pedidos_escritura '{"id":"PED-001","estado":"enviado","confirmado":true}'
```

Los cuatro casos se rechazan antes de cambiar el catálogo: falta de permiso,
pedido inexistente, estado no permitido y un campo extra que intenta introducir
la confirmación dentro de los argumentos.

Para ejecutar las pruebas sin usar la API:

```bash
python -m unittest discover -s tests -p test_pedidos_escritura.py -v
```

**Para pensar:** ¿por qué el permiso y la confirmación se comprueban en Python,
en vez de confiar en una instrucción enviada al modelo?

## Siguiente paso

Conectar esta operación al flujo de propuestas del modelo y crear el endpoint
`POST /agent/run` previsto en el roadmap. Antes de exponer una escritura por
HTTP habrá que definir cómo identificar al usuario y verificar quién puede
aprobarla; el `--sin-permiso` actual solo simula esa comprobación.

Referencia oficial: [OpenAI, guardrails y revisión humana](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals).
