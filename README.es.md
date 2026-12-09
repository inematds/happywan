# La mejor IA de video - HappyWan

[![La mejor IA de video - HappyWan](guia/assets/banner-es.jpg)](https://inematds.github.io/happywan/guia/es/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## Qué es

Un kit gratuito para probar HappyWan, el generador y editor de video de Alibaba. Mira los clips comparativos publicados junto con sus prompts y aprende a revisar lo que entrega la IA. Usa la calculadora para saber cuánto te cuesta cada escena que puedes aprovechar.

- [Guía](https://inematds.github.io/happywan/guia/es/) y [calculadora en portugués](https://inematds.github.io/happywan/kit/)
- [Investigación con fuentes y precios](PESQUISA.md)
- [Playbook](PLAYBOOK.es.md), [seis prompts](exemplos/PROMPTS.md) y [ficha de evaluación](exemplos/avaliacao.csv)

## Ruta de aprendizaje

1. Mira las muestras generadas a partir de texto, imagen y video.
2. Elige uno de los seis prompts y define qué debe salir bien.
3. Estima el costo de la primera ronda, incluidas las referencias de video si el proveedor cobra por ellas.
4. Compara los primeros resultados en las mismas condiciones y calcula el costo por escena aprovechable.

## Instalación local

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
