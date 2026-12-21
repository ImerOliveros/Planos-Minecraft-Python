# Planos Minecraft Python

Proyecto en Python para generar planos visuales de construcciones de Minecraft con Pillow.

Los planos están pensados para **Skyblock** (isla en DiosesMC), pero la mayoría también sirve en **survival** normal. Cada plano dice en qué momento del juego conviene hacerlo y qué tan difícil es.

## Orden recomendado

### Inicio del juego — fácil

| Plano | Dificultad | Skyblock | Survival |
|---|---|---|---|
| Generador de cobble | Fácil | Esencial: es tu fuente de bloques | Opcional: la piedra sobra en cuevas |
| Granja de árboles 7×7 | Fácil | Esencial: madera para cofres, carteles y las 56 trampillas de la granja de mobs | Opcional: hay árboles por todos lados |
| Granja de cultivos 7×7 | Fácil | Comida e ingreso diario | Igual, funciona tal cual |
| Granja de caña | Fácil | Ingreso tranquilo todos los días | Igual, funciona tal cual |
| Granja de gallinas 7×7 | Fácil | Huevos y comida sin gastar tolva: la única tolva va en la granja de mobs | Igual, funciona tal cual |

### Medio juego — dificultad media

| Plano | Dificultad | Skyblock | Survival |
|---|---|---|---|
| Spawner de vacas | Media | El spawner se compra/consigue en el servidor | El spawner no se puede mover: se construye alrededor del que encuentres |
| Granja de mobs | Media-alta | Drops y experiencia; revisa si el servidor permite spawn natural | Funciona, pero rinde más si iluminas cuevas o la haces en alto |

### Más adelante — automática

| Plano | Dificultad | Skyblock | Survival |
|---|---|---|---|
| Granja de cactus automática | Media | Genera sola aunque no estés en la isla | Igual, funciona tal cual |

## Archivos

- `imagen_completa.py`: granja de mobs con vista desde arriba, corte de lado con la caída de 22 bloques numerada, trampillas en cada canal (56) y materiales.
- `imagenes_demas_granjas.py`: generador de cobble, granja de árboles, spawner de vacas, granja de caña, granja de cultivos, granja de gallinas y granja de cactus automática, cada una con vista desde arriba, corte de lado y materiales.

## Uso

```bash
pip install Pillow
python imagen_completa.py
python imagenes_demas_granjas.py
```

Las imágenes se generan junto a los archivos `.py`. La granja de mobs genera `granja_mobs.png` y las demás granjas se guardan en la carpeta `granjas/`.

## Estado

Las demás granjas ya traen corte de lado dibujado bloque por bloque. Corrección: en caña y cultivos el agua va a nivel de la arena/tierra (no flotando), el cultivo es de 1 de alto en un 7×7 (9×9 con borde) y el cactus crece máximo 3. Nuevo: granja de árboles 7×7 de tierra con borde 9×9 de cobble y 4 brotes, en el orden de inicio porque la madera se ocupa para cofres y para las 56 trampillas de la granja de mobs. Nuevo: granja de gallinas 7×7 (23 vallas y puerta de valla, piso 5×5 de pasto), huevos recogidos a mano para no gastar la única tolva, que va en la granja de mobs. Los planos se seguirán revisando, perfeccionando y agregando nuevos según el momento del juego.
