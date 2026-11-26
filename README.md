# Agente-PYTHON
Un ejemplo de llamada a la Responses API de OpenAI desde Python.

Para empezar el roadmap sin usar la API, seguí el [laboratorio de la semana 1](docs/semana-1.md).
Las consultas del recorrido están en las [notas e informe de avance de la semana 1](docs/semana-1-notas.md).
La segunda práctica permite ver el intercambio con la herramienta usando
`python -m labs.pedidos_api "¿Ya salió mi pedido PED-002?" --mostrar-flujo`.
También funciona `python labs/pedidos_api.py "¿Ya salió mi pedido PED-002?" --mostrar-flujo`.
La [primera práctica de la semana 2](docs/semana-2.md) añade una escritura
ficticia que requiere confirmación en la terminal y no usa la API.

## Ejecución local

Requiere Python 3.10 o superior.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Crear `.env` en la raíz del proyecto (un nivel arriba de `scripts/`) si no existe; si ya existe, conservarlo.
Editar `.env` y asignar una clave de OpenAI a `OPENAI_API_KEY`
(nombre exacto, en mayúsculas y con la `I` de `OPENAI`). Luego ejecutar:

```bash
python "scripts/uso de tokens.py"
```

Los scripts de `scripts/` cargan el mismo `.env` de la raíz mediante `python-dotenv`,
sin sobrescribir variables ya definidas en el entorno. Validan la clave y la
entregan al cliente `OpenAI`. `uso de tokens.py` e `image analizer.py` llaman a
`responses.create` y muestran después del texto los tokens de entrada, salida
y total que devuelve `response.usage`; si la API no informa el uso, lo indican
sin inventar cifras.
Si falta `OPENAI_API_KEY` o está vacía, termina antes de llamar a la API.
La ejecución requiere acceso al modelo configurado y puede consumir saldo de la API.

`python scripts/tools.py` demuestra function calling con `get_weather`: devuelve
una temperatura simulada de 18 °C, marcada como dato ficticio. Hace una segunda
llamada a la API para que el modelo redacte la respuesta; no consulta el clima real.

`python scripts/agent.py` usa el Agents SDK. Carga la misma clave desde `.env`
y la configura con `set_default_openai_key` antes de ejecutar `Runner.run`.

`.env` está excluido de Git.
Los secretos se guardan como texto local, por lo que no deben incluirse en logs ni commits.

Dependencias: `openai==3.37.0`, `openai-agents==0.24.0` y `python-dotenv==1.2.1`.
Referencia oficial: [python-dotenv](https://github.com/theskumar/python-dotenv/tree/v1.2.1).
Configuración de la clave: [OpenAI Developer Quickstart](https://developers.openai.com/api/docs/quickstart).
Uso de tokens: [referencia oficial de Responses API](https://developers.openai.com/api/reference/python/resources/responses/methods/create).
Configuración de Agents SDK: [quickstart oficial](https://developers.openai.com/api/docs/guides/agents/quickstart?lang=python).

## Pruebas locales

```bash
python -m unittest discover -s tests -v
```

Las pruebas usan valores ficticios y simulan `responses.create`: verifican que los
scripts carguen `.env` desde la raíz, la prioridad del entorno, el rechazo de
claves ausentes o vacías y los dos caminos del laboratorio de pedidos (con y sin
llamada a la herramienta), sin llamadas a la API. La autenticación real con
OpenAI se verifica por separado al ejecutar uno de los scripts.
Postman no aplica todavía: este proyecto se ejecuta por consola y aún no
expone endpoints HTTP.
