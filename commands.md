# Comandos útiles de Manim

## Render básico

manim -pql main.py Test # preview rápido (low quality)
manim -p main.py Test # calidad media
manim -pqh main.py Test # alta calidad (HD)

## Elegir nombre de salida

manim -pql main.py Test -o mi_video.mp4

## Definir carpeta de salida

manim -pql main.py Test --media_dir ./media

## Render sin abrir el video

manim -ql main.py Test

## Limpiar caché

manim --flush_cache

## Ver ayuda completa

manim --help
