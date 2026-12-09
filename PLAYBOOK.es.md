# Playbook de HappyWan

Un proceso que puedes repetir para convertir una solicitud en una escena, revisar el clip y saber cuánto costó el material aprobado.

```text
Solicitud → referencias propias → prueba corta → revisión → clip final o corrección
                                       ↓             ↑
                                  precio y ficha de evaluación
```

## Empieza en la carpeta del proyecto

Usa Python 3 y un navegador moderno. El kit y la ficha funcionan de forma local sin cuenta. Para generar un clip necesitas acceso al proveedor elegido. Consulta los costos en [PESQUISA.md](PESQUISA.md).

```sh
git clone https://github.com/inematds/happywan.git
cd happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8000/kit/`. Con la configuración inicial de Alibaba Singapur a 720p, la calculadora muestra US$ 1,00 por intento, US$ 3,00 en total por tres intentos y US$ 3,00 por escena aprobada.

## Cuatro pasos

1. **🧠 Elige un caso** en [exemplos/PROMPTS.md](exemplos/PROMPTS.md). Prepara material que tengas permiso para usar. Antes de generar el clip, decide qué debe ocurrir para que lo apruebes.
2. **⚙️ Calcula el presupuesto** con la calculadora de `kit/`. Si vas a editar 10 segundos de video original para obtener un clip de 10 segundos a 1080p, selecciona Standard Singapur y confirma el costo de US$ 4,00 por intento. Para comparar créditos, usa el escenario de la plataforma que estés probando.
3. **🧠 Genera una muestra** si tienes acceso. Fija el formato y la resolución, y prueba el fragmento con mayor riesgo de salir mal. Para comparar modelos, ejecuta la misma solicitud en el otro modelo y registra el resultado aunque falle. La página del proveedor muestra el precio efectivo antes de generar.
4. **🧠 Revisa y guarda el resultado.** Copia `exemplos/avaliacao.csv` en la carpeta de tu trabajo. Revisa el inicio, el momento decisivo y el final. Si hay diálogo, mira el clip con auriculares. Guarda el archivo, el prompt, los tiempos, el costo y el registro de aprobación en la misma carpeta.

## Estructura y verificaciones

- `guia/` contiene las tres páginas y las imágenes del proyecto.
- `kit/` contiene la interfaz, la tabla de precios y la lógica de cálculo local.
- `exemplos/` contiene seis prompts y la ficha CSV.
- `PESQUISA.md` reúne las fuentes, las comparaciones y los límites de la evidencia.
- Ejecuta `node tools/checar.mjs` para verificar ocho escenarios de cálculo.

Puedes detener el servidor local con Ctrl+C. Puedes repetir la prueba comparativa cuando el proveedor cambie la versión, la tarifa o los límites. Guarda ambas fichas con sus fechas.
