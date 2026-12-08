# MEC451 · Proyecto 4 · Grupo 4 · Avance 3

Simulación de un AGV para inspeccionar cinco estaciones, confirmar el acople, clasificar la vibración y actualizar la prioridad de la ruta.

- [Video narrado del Avance 3](https://youtu.be/_wAbilwJ3qY)
- [Informe IEEE](../resultados/MEC451_P4_Grupo4_Avance3.pdf)
- [Guion de narración por rol](Guion_video_MEC451_P4_Grupo4_Avance3.pdf)
- [Bitácora y resultados verificables](BITACORA_AVANCE3.md)
- [Compilación, reproducción y video](COMPILACION_Y_VIDEO.md)
- [Evidencias de la entrega](../resultados/avance3/evidencias/)

## Resultados verificados

| Criterio | Resultado del 6 de diciembre de 2026 |
| --- | --- |
| MLP en validación | 54/55 (98,18 %). La variante de una capa obtuvo 89,09 %. |
| MLP en prueba | 55/55 (100 %) de 55 ventanas temporales de cuatro registros CWRU a 0 hp. |
| Acople, escenarios 1 a 3 | 5/5 frontal, 5/5 a 15° y 5/5 con residual de 3 cm y 10°. |
| Misión nominal en Gazebo | 15 acoples en 3 rondas, 0 reintentos. Máximos de 9,11 mm y 3,88°. |
| Reacción de la ruta | Primer destino E3 → E2 → E5, según el último diagnóstico. |
| Contraste MATLAB/Python | 45/45 valores bajo 0,1 % al auditar la salida MATLAB archivada. |
| Verificación del código | 1 paquete ROS 2 compilado y 76 pruebas aprobadas. |

## Video de revisión

[Ver el video narrado en YouTube](https://youtu.be/_wAbilwJ3qY). El archivo entregado quedó en 1080p y dura 479,493 segundos.

En **0:49** se escribe en la terminal el comando que carga el modelo guardado y calcula las métricas de validación. En **1:07** se ejecuta el lanzamiento de ROS 2. La misma toma registra la apertura de Gazebo y las tres rondas a velocidad nominal. La terminal muestra odometría, rangos, diagnósticos y rutas mientras el AGV completa los 15 acoples.

Las [marcas de la grabación](../resultados/avance3/evidencias/cronologia_video.json) y la [verificación del video final](../resultados/avance3/evidencias/verificacion_video_final.json) acompañan al informe y al guion.
