---
tipo: guia
audiencia: administracion
apps: [gestion-aio, territorio]
resumen: "Comprobar que Territorio carga el mapa base de OpenStreetMap en cada navegador, dónde abre el mapa y qué hacer si el fondo no aparece."
---
# Mapas base

## Objetivo

Esta guía comprueba que un centro muestra el mapa base de Territorio y explica de dónde viene ese mapa, qué necesita y qué hacer cuando no carga.

El mapa base es el servicio estándar de teselas de OpenStreetMap, `https://tile.openstreetmap.org/{z}/{x}/{y}.png`, que el navegador de cada persona carga directamente, bajo la Política de uso de teselas de la Fundación OpenStreetMap (`https://operations.osmfoundation.org/policies/tiles/`).
La dirección es una constante del código de Territorio (ADR-0021, `docs/adr/0021-the-basemap-is-openstreetmaps-tile-service-used-as-its-policy-asks.md` en el repositorio de Territorio): no hay un ajuste que la cambie, ni un servidor de mapas en la suite.

La suite no aloja ningún mapa: no hay archivo de mapa en el servidor, ni temporizador que lo renueve, ni ajuste que lo configure. El asistente web tiene seis pantallas, de las que «Centro» es la primera, y ninguna configura un mapa base: el mapa de «Centro», que ubica el establecimiento, carga en el navegador las teselas de OpenStreetMap.

### Por qué el mapa no está en la suite

La suite llegó a alojar su propio mapa porque el servicio público de OpenStreetMap respondió 403 desde la red de un centro. La causa estaba en la aplicación, cuyas peticiones de teselas salían del navegador sin cabecera `Referer`; Territorio ya la envía (`referrerPolicy: 'origin'`) y la causa quedó corregida. Alojar el mapa propio costaba disco, mantenimiento y una segunda forma de dibujar el mapa, sin ninguna ganancia una vez corregida la causa: la decisión quedó en el ADR-0021 de Territorio.

### Qué necesita un centro

Un centro necesita internet para ver el mapa. No hay modo sin conexión.
Sin internet, Territorio sigue funcionando: los registros, el dibujo de sectores y todas las capas se muestran sobre un fondo liso, con el aviso «No se pudo cargar el fondo de mapa».

### Dónde abre el mapa

El mapa vuelve a abrir donde cada persona lo dejó en ese navegador; la primera vez, sobre los registros y, si no abarcan un área (no hay ninguno o todos están en un punto), sobre la extensión de la comuna o, por último, sobre el centro del país. Territorio deriva la extensión de la comuna del código CUT de la comuna elegida en el apartado «Comuna» de la sección «Territorio» de «Configuraciones de administración»: una tabla dentro de la aplicación da, para cada CUT, la parte de la comuna donde están sus establecimientos de salud.
El mapa nunca limita el desplazamiento: la extensión solo decide dónde abre. Al cambiar la comuna en la administración, la extensión la sigue de inmediato, pero no mueve la vista que una persona ya tiene guardada en su navegador.

### Privacidad

Cada petición de teselas lleva a OpenStreetMap las coordenadas de la tesela, que ubican la pantalla con una precisión de unos 300 m en el zoom 17, y la dirección de la instancia, como `Referer`. Ningún registro ni nombre llega a OpenStreetMap.

### Si OpenStreetMap bloquea el servicio

Un bloqueo no muestra ningún aviso. OpenStreetMap responde a un cliente bloqueado con una imagen válida, que el navegador carga sin error y que la aplicación no puede distinguir de una tesela normal. Se reconoce porque el mapa muestra una imagen de «acceso bloqueado» en lugar de calles, sin ningún aviso en pantalla.
No hay ajuste que lo remedie: se corrige con una versión de Territorio que cambia esa constante.

## Requisitos

- Una cuenta de la plataforma con acceso a Territorio.
- Un computador del centro cuya red permita la salida HTTPS (puerto 443) hacia `tile.openstreetmap.org`.

## Pasos

1. Abrir Territorio desde un computador del centro y esperar a que se dibuje el mapa de calles.
   La primera vez en ese navegador, el mapa abre sobre los registros o, si no abarcan un área, sobre la comuna del centro; después, donde la persona lo dejó. En la esquina inferior derecha figura la atribución «© OpenStreetMap contributors», con enlace.

## Verificación

- El mapa de calles se dibuja en Territorio y la atribución de OpenStreetMap está visible.

## Problemas frecuentes

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| El mapa muestra una imagen de «acceso bloqueado» y ningún aviso | OpenStreetMap bloquea el servicio para esta aplicación o esta red | No hay ajuste: se corrige con una versión de Territorio que cambia la constante (ADR-0021). |
| Territorio avisa «No se pudo cargar el fondo de mapa. El mapa sigue disponible…» | El navegador no llega a `tile.openstreetmap.org`: no hay internet, o un filtro de la red lo corta | Revisar la salida HTTPS y la resolución de nombres de ese computador. Mientras tanto, los registros, el dibujo y las capas siguen funcionando. |
| El mapa abre sobre el centro del país y no sobre la comuna | La persona lo dejó ahí en ese navegador; o es la primera vez, los registros no abarcan un área y el CUT de la comuna no está en la tabla de Territorio o no está elegido | Si ya hay una vista guardada, desplazar el mapa hasta la comuna: ahí vuelve a abrir. Si es la primera vez, revisar la comuna en los ajustes de la administración de Territorio, o importar las unidades vecinales. |
