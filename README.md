# Recorrido 3D de la casa

Recorrido navegable de la planta baja remodelada: patio, sala, rincón de los perros, cocina y comedor, medio baño y cuarto exterior. Funciona en el navegador, en computadora y celular.

- **Caminar:** flechas o W A S D, clic en el piso, o la palanca en el celular.
- **Paletas:** 20 propuestas de color que cambian al momento, más "Tu paleta" para elegir tus propios colores.
- **Plantas:** prueba 14 plantas y flores en las jardineras, macetas de pared y colgantes del patio, con color de flor y mezclas listas. Avisa cuáles son tóxicas para perros.
- **Comparar:** dos paletas a la vez con una línea que se arrastra.
- **Maqueta:** la casa vista desde arriba.

Las medidas están estimadas a partir de fotos. Hay que medir antes de comprar o construir.

## Verlo en tu computadora

```
python3 -m http.server 8000
```

y abre http://localhost:8000. No necesita instalación ni compilación.

## Archivos

| Archivo | Qué es |
| --- | --- |
| `index.html`, `estilo.css`, `app.js` | La página y el recorrido |
| `paletas.js` | Los colores de las 20 paletas. Para agregar otra, copia una línea |
| `jardin.js` | El selector de plantas: lugares, especies y mezclas |
| `plantas.json`, `plantas.bin`, `p/` | Modelos de las plantas y sus miniaturas |
| `casa.glb` | El modelo 3D |
| `luz-I.jpg`, `luz-P.jpg` | La iluminación ya calculada (interior y patio) |
| `plano.json` | Por dónde se puede caminar |
| `t/` | Texturas |
| `lib/` | three.js 0.185.1 (licencia MIT) |
| `fuente/` | Scripts de Blender que generan el modelo |

## Volver a generar el modelo

Solo hace falta si cambian los muebles o los muros. En `fuente/`, con Python y `pip install bpy pyoidn numpy pillow`, en este orden: `perros.py a` y `perros.py b` (los dos perritos; también pide `scikit-image`), `collect.py`, `prep.py`, `bake.py` (con `V 160 1`, `P 64 1` e `I 64 1`) y `export.py`. Las plantas del selector se generan aparte con `plantas.py 64 ver`. Las rutas dentro de los scripts apuntan a la carpeta de trabajo original y hay que ajustarlas.

Muebles, plantas y texturas: [Poly Haven](https://polyhaven.com) y [ambientCG](https://ambientcg.com), licencia CC0.
