# Planos Minecraft Python

Proyecto en Python para generar planos visuales de construcciones de Minecraft Skyblock con Pillow.

## Planos

- `imagen_completa.py`: granja de mobs con vista desde arriba, corte de lado con la caída de 22 bloques numerada, trampillas en cada canal (56) y materiales.
- `imagenes_demas_granjas.py`: generador de cobble, spawner de vacas, granja de caña, granja de cultivos y granja de cactus automática.

## Uso

```bash
pip install Pillow
python imagen_completa.py
python imagenes_demas_granjas.py
```

Las imágenes se generan junto a los archivos `.py`. La granja de mobs genera `granja_mobs.png` y las demás granjas se guardan en la carpeta `granjas/`.

## Estado

Las demás granjas ya traen corte de lado dibujado bloque por bloque. Corrección: en caña y cultivos el agua va a nivel de la arena/tierra (no flotando), el cultivo es de 1 de alto en un 7×7 (9×9 con borde) y el cactus crece máximo 3. Los planos se seguirán revisando y perfeccionando.
