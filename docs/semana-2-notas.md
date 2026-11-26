# Semana 2 · Notas de aprendizaje

Observaciones surgidas al avanzar en la [práctica de escritura con confirmación](semana-2.md).
Cada consulta y su respuesta llevan la fecha en que ocurrieron.

## Registro del 26 de noviembre de 2026

**Consulta (2026-11-26):** ¿Qué diferencia hay entre preparar un cambio de
pedido y ejecutarlo?

**Respuesta (2026-11-26):** `preparar_cambio` valida la propuesta y comprueba
que el pedido exista, sin modificar el catálogo. `aplicar_cambio` cambia el
estado únicamente cuando recibe una confirmación explícita obtenida por el
programa. Una propuesta, aunque tenga argumentos válidos, no equivale a una
autorización. La confirmación no forma parte de los argumentos que podría
proponer el modelo.

**Consulta (2026-11-26):** ¿Queda guardado el nuevo estado para otra ejecución?

**Respuesta (2026-11-26):** No. Cada ejecución crea un catálogo ficticio nuevo
en memoria. El resultado permite comprobar que ocurrió la escritura dentro de
ese proceso; no demuestra persistencia. Guardar estados de pedidos y definir
permisos reales serán pasos posteriores del roadmap.

Fuente oficial: [OpenAI, guardrails y revisión humana](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals).
