# HappyWan — video con IA gastando poco

[![HappyWan — video con IA gastando poco](guia/assets/banner-es.jpg)](https://inematds.github.io/happywan/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**Quieres hacer video con IA sin pagar por intentos que terminan en la basura.** Este kit gratuito trae cuatro cosas:

- **los clips**: videos de HappyWan publicados con su pedido, y qué mirar en cada uno;
- **seis pedidos listos**: objeto, producto, cambio de fondo, continuación y diálogo, cada uno con lo que hay que revisar para aprobar;
- **la calculadora**: cuánto cuesta cada intento y la escena que sí aprovechas;
- **la ficha de evaluación**: una hoja de cálculo para anotar puntajes, costo y lo que se aprobó.

El kit no genera video ni pide clave. La generación ocurre en el sitio que elijas, con los créditos de ese sitio. HappyWan es el generador y editor de video de Alibaba (cuarta generación de la familia Wan): hace de 2 a 45 segundos en una generación, con sonido.

## 📖 Guía de uso

Guía completa (landing + paso a paso): **https://inematds.github.io/happywan/guia/es/**

- [Guía](https://inematds.github.io/happywan/guia/es/) y [calculadora en portugués](https://inematds.github.io/happywan/kit/)
- [Investigación con fuentes y precios](PESQUISA.md)
- [Playbook](PLAYBOOK.es.md), [seis prompts](exemplos/PROMPTS.md) y [ficha de evaluación](exemplos/avaliacao.csv)

## Ruta de aprendizaje

1. Mira las muestras generadas a partir de texto, imagen y video.
2. Elige uno de los seis prompts y define qué debe salir bien.
3. Estima el costo de la primera ronda, incluidas las referencias de video si el proveedor cobra por ellas.
4. Compara los primeros resultados en las mismas condiciones y calcula el costo por escena aprovechable.

## Cuánto cuesta

La guía y el kit son gratis. Quien cobra es el sitio que elijas para generar el video, y cada intento cuenta, incluso el que no sirve. El 09/12/2026, el precio de lista de Alibaba (Singapur, Standard) era de US$ 0,10 por segundo en 720p. Confirma el precio en el sitio oficial.

- **🧠 IA:** Opcional: Claude Code o Codex lee el kit y te ayuda a adaptar las instrucciones. Eso gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** La calculadora trae cinco escenarios de referencia y funciona en el navegador. Ni la calculadora ni la ficha de evaluación piden cuenta o clave, y no gastan IA.
- **🔌 Servicio externo:** El kit no llama a ninguna API. El sitio generador cobra por la generación: la tabla del kit usa dólares para Alibaba y fal, y créditos para Higgsfield.

## Qué incluye el kit

Este kit te ayuda a planear videos con HappyWan, estimar el gasto antes de generar y saber cuánto te costó cada escena que aprovechaste. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Calculadora de costo por escena](kit/index.html)**: calcula el costo por escena con las duraciones que escribes; en los casos de Alibaba y fal, suma los segundos de video de entrada que indicas a los segundos de video generado.
- **[Tabla de precios de la calculadora](kit/precos.mjs)**: guarda cinco casos de referencia, por segundo y resolución; los dos de Higgsfield solo valen sin video de entrada.
- **[Seis instrucciones listas (en portugués)](exemplos/PROMPTS.md)**: trae textos para copiar: objeto, producto, toma larga, cambio de fondo, continuación y diálogo, con lo que debes revisar.
- **[Ficha de evaluación](exemplos/avaliacao.csv)**: se abre como una hoja de cálculo en blanco, con columnas para las calificaciones de 0 a 2, el costo, la espera y la aprobación de cada intento.

**Qué más incluye**

- **[Guía de comparación (en portugués)](exemplos/PROMPTS.md)**: explica en cinco pasos cómo probar las mismas instrucciones en distintos modelos y comparar el costo de lo que aprobaste.
- **[Investigación con fuentes y precios (en portugués)](PESQUISA.md)**: reúne funciones, clasificaciones, precios y consejos sobre cuándo elegir cada modelo, con los enlaces a las fuentes.
- **[Clips para ver (en portugués)](PESQUISA.md)**: señala videos ya publicados en otros sitios y dice qué conviene revisar en ellos, como cortes, objetos y voces.
- **[Playbook en tres idiomas](PLAYBOOK.es.md)**: enseña a abrir el kit en la computadora, con Python 3, y a ir de las instrucciones a la escena revisada en cuatro pasos.
- **[Prueba de los cálculos](tools/checar.mjs)**: verifica ocho casos de cálculo de la calculadora y avisa si alguno falla; necesita Node, que ejecuta la prueba.

## Instalación técnica

```sh
git clone https://github.com/inematds/happywan.git
cd happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8000/kit/`. Para verificar los ocho escenarios de presupuesto, ejecuta `node tools/checar.mjs`.

## El proceso de principio a fin

1. 🧠 **Tú** eliges una receta en `exemplos/PROMPTS.md`.
2. ⚙️ **La calculadora** de `/kit/` estima el costo según la resolución, la duración y el número de intentos.
3. 🧠 **Tú** puedes generar un clip corto de prueba con el proveedor y comparar los resultados con las referencias públicas.
4. 🧠 **Tú** anotas los resultados en `exemplos/avaliacao.csv` y revisas la continuidad antes del montaje final.

El kit funciona sin clave de API. La generación de video se hace en el servicio del proveedor. Los enlaces de los clips llevan a demostraciones y pruebas publicadas por los respectivos proveedores.

## Aprendizaje autónomo

Pon a prueba la acción difícil antes de alargar el clip.

## Lecciones

Compara el costo por escena aprobada y registra la fuente, el modo y la fecha del precio.
