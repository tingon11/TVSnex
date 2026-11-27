# TVSnex — Manual de usuario

TVSnex muestra en tiempo real a qué servidores se conecta una TV Android mientras la usas: qué app, qué dominio, qué IP, en qué país, con cuánto tráfico. La TV se conecta al PC con adb, por Wi-Fi o por USB. En la TV funciona una pequeña app (el *agente*) que crea una VPN local y solo lee los metadatos de las conexiones: el contenido del tráfico nunca se descifra (sin MITM). Durante la monitorización en la TV solo queda visible un pequeño icono VPN abajo a la izquierda; todo lo demás se ve en el PC.

Los números naranjas de las imágenes corresponden a las listas numeradas del texto.

## Índice

1. [Antes de empezar](#1-antes-de-empezar)
2. [Activar la depuración en la TV](#2-activar-la-depuración-en-la-tv)
3. [Primer inicio: idioma y términos de uso](#3-primer-inicio-idioma-y-términos-de-uso)
4. [Conectar la TV](#4-conectar-la-tv)
5. [Los demás ajustes](#5-los-demás-ajustes)
6. [La ventana principal](#6-la-ventana-principal)
7. [Iniciar y detener la monitorización](#7-iniciar-y-detener-la-monitorización)
8. [No fiables y Fiables](#8-no-fiables-y-fiables)
9. [La escala de peligrosidad](#9-la-escala-de-peligrosidad)
10. [Detalles y Detalle IP](#10-detalles-y-detalle-ip)
11. [Mapa](#11-mapa)
12. [Grafo](#12-grafo)
13. [Línea temporal](#13-línea-temporal)
14. [DNS](#14-dns)
15. [Alertas](#15-alertas)
16. [Pantalla de la TV](#16-pantalla-de-la-tv)
17. [Sesiones, repetición, marcadores y exportación](#17-sesiones-repetición-marcadores-y-exportación)
18. [Los registros guardados en la TV](#18-los-registros-guardados-en-la-tv)
19. [Info y licencias](#19-info-y-licencias)
20. [Problemas frecuentes](#20-problemas-frecuentes)

---

## 1. Antes de empezar

Necesitas:

- un PC Windows con TVSnex, en la misma red de casa que la TV (Wi-Fi o cable);
- una TV Android (Android TV, Google TV o un box Android, Android 5.0 o posterior);
- la **depuración** activada en la TV (ver el [capítulo 2](#2-activar-la-depuración-en-la-tv)).

TVSnex no instala nada en el sistema. Usa adb de su propia carpeta `tools` (descargable desde la pestaña Ajustes) o el del Android SDK, si ya está en el PC.

## 2. Activar la depuración en la TV

La depuración se activa una sola vez, con el mando. Los nombres de los menús cambian un poco según la marca; aquí están los caminos más habituales.

**Desbloquear las opciones de desarrollador**

1. Abre **Ajustes** (el engranaje arriba a la derecha de la pantalla de inicio, o la tecla de ajustes del mando).
2. Ve a **Preferencias del dispositivo › Información** (en Google TV: **Sistema › Información**).
3. Baja hasta **Compilación** (o *Compilación del SO de Android TV*) y pulsa **OK** siete veces seguidas. Aparece el mensaje *Ahora eres desarrollador*.
4. Vuelve atrás: en **Preferencias del dispositivo** (o **Sistema**) ahora está **Opciones de desarrollador**.

**Activar la depuración**

En **Opciones de desarrollador** activa:

- **Depuración por USB** — siempre necesaria, en muchas TV también para la conexión por Wi-Fi;
- **Depuración de red** (o **Depuración ADB por red**) — para conectarte por Wi-Fi en el puerto 5555;
- o bien, en las TV con Android 11 o posterior, **Depuración inalámbrica**: la TV muestra una dirección IP con un puerto y, con *Vincular dispositivo con código de vinculación*, un segundo puerto y un código de 6 cifras.

**Encontrar la IP de la TV**

**Ajustes › Red e Internet** (o **Red**): elige la red de la TV; la dirección IP está en la página de detalles (por ejemplo `192.168.1.50`). En muchas TV también está en **Preferencias del dispositivo › Información › Estado**.

**Fire TV (Amazon)**: **Configuración › Mi Fire TV › Acerca de**, pulsa siete veces sobre el nombre del dispositivo; luego activa **Opciones de desarrollador › Depuración ADB**.

En la primera conexión la TV pregunta **«¿Permitir depuración?»** (o *¿Permitir depuración por USB?*): marca **Permitir siempre desde este ordenador** y confirma con el mando. Si no lo confirmas, TVSnex ve la TV como *no autorizada*.

Cuando dejes de usar TVSnex puedes desactivar la depuración en el mismo menú: el agente de la TV se detiene solo en cuanto se desactiva.

## 3. Primer inicio: idioma y términos de uso

Al abrirlo por primera vez aparece una ventana que no se puede cerrar ni mover detrás de las demás.

![Elección del idioma](01-language.png)

1. **Elige el idioma** entre Italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά y Shqip. Vale para todo el programa y para la app de la TV (se envía en cada Start); se cambia más tarde en la pestaña Ajustes.

![Términos de uso](02-terms.png)

1. **Lee los términos de uso**, en el idioma elegido.
2. **Acepto** solo se activa después de desplazar el texto hasta el final. **Rechazo** cierra el programa.

La aceptación se guarda: la ventana solo vuelve a aparecer si los términos cambian de versión.

## 4. Conectar la TV

La conexión se hace en la pestaña **Ajustes**, recuadro **TV por Wi-Fi · adb**.

![Conectar la TV por Wi-Fi](13-config-wifi.png)

1. **IP DE LA TV**: la dirección encontrada en el [capítulo 2](#2-activar-la-depuración-en-la-tv).
2. **PUERTO**: 5555 para la *Depuración de red*; con la *Depuración inalámbrica*, el puerto que muestra la TV.
3. **Conectar** conecta la TV. La primera vez confirma *«¿Permitir depuración?»* en la TV. La TV aparece en el menú **DISPOSITIVO** de la cabecera.
4. **Desconectar** cierra la conexión (con la monitorización detenida).
5. **De USB a Wi-Fi**: si la TV está conectada con un cable USB, lee su IP, activa la depuración de red en el puerto 5555 y se conecta por Wi-Fi; después puedes desenchufar el cable.
6. **Emparejar** (depuración inalámbrica de Android 11+): escribe el **puerto** y el **código** que la TV muestra en *Vincular dispositivo con código de vinculación*, pulsa Emparejar y luego **Conectar** con el puerto de la depuración inalámbrica (no el de emparejamiento).
7. **Conectar al iniciar el programa**: vuelve a conectar la TV cada vez que abres TVSnex.

También se puede conectar con un cable USB, si la TV tiene un puerto USB apto para depuración: conéctala y pulsa **F5** (o ↻ junto al menú DISPOSITIVO).

## 5. Los demás ajustes

Cada descarga solo se hace cuando pulsas su botón y se puede detener con **Interrumpir**. Después todo funciona sin red.

- **ADB · Android Platform Tools** — **Descargar / actualizar desde Google** pone adb en la carpeta `tools` del programa. Si falta, TVSnex usa el del Android SDK.
- **Pantalla de la TV · scrcpy** — **Descargar / actualizar desde GitHub** descarga scrcpy, para el botón [Pantalla de la TV](#16-pantalla-de-la-tv).

![Ubicación, base de datos y mapa](14-config-position.png)

1. **⌖ Desde Windows (Wi-Fi/GPS)**: la ubicación más precisa. Usa el servicio de ubicación de Windows de este PC, que está en la misma casa que la TV (normalmente a menos de 100 m). En *Configuración de Windows › Privacidad y seguridad › Ubicación* deben estar activados los servicios de ubicación y el acceso para aplicaciones de escritorio. En el primer inicio TVSnex la pide solo; el botón **⌖** del mapa hace lo mismo.
2. **LATITUD, LONGITUD y NOMBRE**: escríbelos a mano y pulsa **Guardar ubicación**, o clic derecho en el mapa › **Fijar aquí mi posición**. **Detectar desde mi IP pública** es solo orientativo: puede fallar por decenas de kilómetros.
3. **Base de datos de ciudades de IP**: **Descargar / actualizar** (DB-IP City Lite, ~60 MB) o **Elegir archivo .mmdb…**. Sirve para dibujar los destinos en el mapa.
4. **Descargar mapa**: el mapa a nivel de ciudad (Natural Earth 1:10m), descargado una vez en `pc/data` y dibujado por el programa, sin teselas de internet. Sin él se ve el mapa base incluido.
5. **Mapa oscuro** cambia los colores del mapa.

Más abajo: **Organizaciones de las IP** (DB-IP ASN Lite, para el Grafo y la columna Org / ASN), **Listas de reputación** (rastreadores, malware, Tor), **Detalle IP · rangos cloud** y las **claves API** opcionales (VirusTotal, AbuseIPDB, Shodan, ipinfo.io), guardadas solo en el PC.

![Agente, idioma y actualizaciones](15-config-agent.png)

1. **APK**: la app que se instala en la TV. Vacío = la predeterminada (`TVSnex.apk` en la carpeta del proyecto); **Examinar…** para elegir otra, luego **Guardar**.
2. **Instalar ahora**: instala la app en la TV enseguida y concede los permisos por adb (VPN preautorizada, superposición para el icono, notificaciones). Normalmente no hace falta: lo hace Start.
3. **Desinstalar de la TV**: quita la app de la TV, tras una confirmación. TVSnex nunca la desinstala por su cuenta.
4. **Idioma**: el idioma del programa y de la app de la TV.

**Actualizaciones › Buscar actualizaciones** comprueba, solo cuando lo pulsas, si hay una versión nueva; no descarga ni instala nada.

## 6. La ventana principal

![Ventana principal](03-main.png)

1. **DISPOSITIVO**: la TV conectada (↻ o **F5** actualizan la lista). A la derecha, el estado de la monitorización y el tipo de conexión (Wi-Fi o USB).
2. **▶ Start monitor** inicia la monitorización; luego el botón pasa a **■ Stop monitor**. Con la monitorización detenida aparece debajo **🗑 Limpiar todo**; en marcha, **🔖 Marcador**.
3. **📺 Pantalla de la TV** muestra la pantalla de la TV en el PC (ver [capítulo 16](#16-pantalla-de-la-tv)).
4. **Datos:** **Exportar CSV · JSON · pcapng**, **Informe HTML**, **Abrir carpeta de exportación**.
5. **📖 Manual** abre este manual. La casilla de búsqueda (**Ctrl+F**) resalta las coincidencias: **Intro** o **F3** la siguiente, **Mayús+Intro** la anterior.
6. **Opciones:** **Ocultar consultas DNS**, **DNS inverso de las IP**, **Pausar vista** (congela las listas; los datos siguen llegando).
7. **Estado:** los pilotos ADB, DEVICE, AGENT, VPN y STREAM, verdes cuando esa parte funciona.
8. **Contadores:** Conexiones, Destinos, No fiables, Fiables, Tráfico por segundo.
9. **Pestañas:** Ajustes, No fiables, Fiables, Mapa, Grafo, Línea temporal, DNS, Alertas, Sesiones.
10. **Filtrar dominio, IP o app** (**Ctrl+F**) y el menú **ORDENAR**.
11. **Detalles** de la fila seleccionada, con el botón **Detalle IP**.
12. **Registro** con los mensajes del programa.

## 7. Iniciar y detener la monitorización

1. Conecta la TV ([capítulo 4](#4-conectar-la-tv)): el menú DISPOSITIVO muestra su modelo.
2. Pulsa **▶ Start monitor**. TVSnex instala la app en la TV si falta o es de otra versión, le concede los permisos y la inicia.
3. La TV muestra durante 5 segundos el **aviso** de que la monitorización de red va a empezar, con el botón **Cancelar**. Después arranca la VPN local, la app se minimiza sola y en la TV solo queda el pequeño **icono VPN abajo a la izquierda** (más la notificación).
4. Cuando los pilotos de Estado están verdes, las conexiones llegan a las listas. Usa la TV como siempre: cambia de canal, abre apps.
5. Pulsa **■ Stop monitor** para terminar: la monitorización se detiene, el icono desaparece y la app de la TV se cierra. **La app sigue instalada.** La sesión se guarda en la pestaña Sesiones.

La monitorización también se detiene sola, y la app se cierra, si:

- la conexión con el PC se corta más de 30 segundos (Wi-Fi caído, PC apagado, programa cerrado de golpe);
- se desactiva la depuración en la TV;
- la VPN se revoca u otra VPN ocupa su lugar;
- la app falla.

TVSnex **nunca la reinicia por su cuenta**: lo escribe en el registro (*Monitorización detenida por la TV*) y espera a que pulses Start otra vez. Cerrar el programa también detiene la monitorización en la TV.

## 8. No fiables y Fiables

Cada destino (un dominio, o una IP cuando no se conoce el nombre) está en una de dos listas: **No fiables** (todo destino nuevo empieza aquí) y **Fiables** (los que marcaste como fiables).

![Destinos no fiables](04-untrusted.png)

1. **✓ TRUST** pasa el destino a la lista Fiables.
2. **Destino**: el dominio (de TLS, HTTP o DNS) o la IP. El color indica la peligrosidad ([capítulo 9](#9-la-escala-de-peligrosidad)).
3. **App**: la app de la TV que se conectó. *Sistema de la TV (root)* son programas nativos de la TV (por ejemplo el navegador o el HbbTV), *Resolutor DNS del sistema* son las consultas DNS de Android.
4. **Rep.**: insignias *tracker*, *malware* o *tor* de las listas de reputación.

Las demás columnas: IP resueltas, Puertos, Conn, Tráfico, Primera y Última, Org / ASN. Clic en el título de una columna para ordenar.

![Destinos fiables](05-trusted.png)

1. **✕ UNTRUST** devuelve el destino a los no fiables.
2. **✕ Quitar confianza a todas** los devuelve todos, tras una confirmación (no se puede deshacer).

La lista de fiables se guarda y vale también para las sesiones siguientes.

## 9. La escala de peligrosidad

En la lista No fiables cada fila tiene un color. TVSnex suma puntos por cada señal:

| Señal | Puntos |
|---|---|
| solo IP, sin nombre | +1 |
| organización desconocida (IP no presente en la base ASN) | +1 |
| país distinto del tuyo | +1 |
| DNS cifrado (DoH/DoT) | +1 |
| puerto inusual (no 80, 443, 53…) | +2 |
| proveedor VPN (orientativo) | +3 |
| rastreador / publicidad en lista | +4 |
| nodo de salida Tor | +4 |
| malware en lista | +5 |

Las señales genéricas llegan como mucho a 3 puntos; el fucsia y el violeta solo se alcanzan con las listas de reputación:

**0 blanco · 1 amarillo · 2 naranja · 3 rojo · 4 fucsia · 5 violeta**

En el recuadro Detalles, la línea *peligrosidad* explica qué señales han contribuido.

## 10. Detalles y Detalle IP

Selecciona una fila: el recuadro **Detalles** muestra si el destino es fiable, las conexiones (y cuántas siguen abiertas), protocolos, puertos, las IP con la fuente del nombre, la peligrosidad y las últimas conexiones. **Detalle IP** abre una ventana con todo lo que se puede saber de la IP.

![Detalle IP](06-ip-detail.png)

1. La información recogida: dominios vistos en esta IP, PTR (DNS inverso), rangos cloud (AWS, Google, Azure, Cloudflare…), RDAP / WHOIS, certificado TLS (solo con el *contacto activo* permitido en Ajustes) y los servicios con clave API, si están configurados.
2. **Guardar detalle** guarda el resultado en un archivo de texto. **Actualizar** repite la recogida.

PTR, dominios, listas cloud y RDAP no contactan con la IP; el certificado TLS sí (el PC se conecta a la IP).

## 11. Mapa

![Mapa](07-map.png)

La TV se dibuja en tu ubicación; de ahí sale una línea hacia la ciudad de cada destino: **verde** si es fiable, coloreada según la peligrosidad si no lo es. El grosor crece con el tráfico; los puntos de color son el tráfico de salida, los blancos el de entrada.

1. **Leyenda**: recuentos, escala de peligrosidad y velocidad del tráfico.
2. **+ / −** zoom (también con la rueda; arrastra para mover, doble clic para acercar).
3. **⌖** pide a Windows tu ubicación actual y lleva allí el mapa. **⌂** vuelve a tu ubicación, **◯** muestra el mundo entero.
4. **◐** colorea los países según el tráfico intercambiado.
5. **Todas / Fiables / No fiables**: qué destinos dibujar.
6. **✦ Solo conexiones nuevas**: desde ese momento solo muestra las conexiones que nacen después.
7. **Apps en el mapa**: qué apps mostrar (**Mostrar todas**, **Ocultar todas**).

Clic en una línea o un punto: los detalles del destino. Los destinos cercanos se agrupan en una bola con el número de IP. Clic derecho › **Fijar aquí mi posición**. **⧉** separa el mapa en una ventana aparte.

## 12. Grafo

![Grafo](08-graph.png)

El grafo muestra quién habla con quién: **TV → app → organización (ASN) → destino**.

1. **Leyenda** y consejos: clic para resaltar un nodo y sus vecinos, doble clic en una app u organización para plegar o desplegar la rama, arrastra los nodos, rueda para el zoom.
2. **Disposición**: **Jerárquico** (predeterminado), **Orgánico**, **Circular**, **Cuadrícula**.

Por los enlaces corren los impulsos del tráfico como en el mapa. Para ver las organizaciones hace falta la base ASN (Ajustes).

## 13. Línea temporal

![Línea temporal](09-timeline.png)

Los bytes por segundo de cada app en el tiempo: por encima del eje el tráfico de entrada (↓), por debajo el de salida (↑). Se ve enseguida qué app hace streaming y cuál habla en segundo plano. Elige la ventana (**2, 5, 15 o 30 min**); clic en una entrada de la leyenda para ocultar o mostrar una app; pasa el ratón para leer los valores.

## 14. DNS

![Consultas DNS](10-dns.png)

1. **App** que hizo la consulta. Muchas aparecen hechas por el *Resolutor DNS del sistema* de Android, no por la app.
2. **Dominio** consultado, con el tipo (A, AAAA, HTTPS…) y las respuestas.
3. **Resultado** y tiempo de respuesta.

Con el DNS privado (DoT) activo en la TV, las consultas no se ven: el dominio llega igualmente por TLS (SNI). **Vaciar** borra la lista.

## 15. Alertas

![Alertas](11-alerts.png)

1. **Tipo**: nuevo destino no fiable, nuevo país, puerto inusual, rastreador/malware, Tor/VPN, DNS cifrado.
2. **Detalle** del evento (App, Destino, IP y Puerto en las otras columnas).
3. **Vaciar** borra la lista.

## 16. Pantalla de la TV

**📺 Pantalla de la TV** muestra la pantalla de la TV en el PC y permite controlarla con ratón y teclado, usando scrcpy (descárgalo antes en Ajustes). También funciona por Wi-Fi. Los botones de arriba envían las teclas de Android: atrás, inicio, apps recientes, encendido, volumen. En algunas TV los contenidos protegidos de las apps de streaming aparecen en negro. Pulsa de nuevo el botón (**Cerrar pantalla**) para cerrarla.

## 17. Sesiones, repetición, marcadores y exportación

Cada monitorización, de Start a Stop, se guarda como **sesión**.

![Sesiones](12-sessions.png)

1. **TV y sesiones**: las sesiones guardadas, agrupadas por TV, con inicio, duración, conexiones, no fiables, alertas y repetición. Selecciona una: a la derecha aparece el detalle.
2. **Comparar**: selecciona dos sesiones con **Ctrl+clic** y pulsa Comparar: destinos en común, nuevos y desaparecidos, nuevas apps, nuevos países.
3. **▶ Repetir** (con la monitorización detenida): todas las vistas recorren la sesión como en directo. En la barra inferior: reproducir/pausa, velocidad 1x/10x/60x, el cursor del tiempo con los marcadores y **■ Salir de la repetición**.
4. **Informe** crea el informe HTML de la sesión seleccionada y lo abre en el navegador (para un PDF: *Imprimir › Guardar como PDF*).

**🔖 Marcador** (con la monitorización en marcha) marca un momento con una nota, por ejemplo «he abierto Netflix», y una captura de la TV.

**Exportar CSV · JSON · pcapng** guarda las conexiones de la sesión (pcapng se abre con Wireshark, solo metadatos). **🗑 Limpiar todo**, con la monitorización detenida, borra los datos de la sesión actual; las sesiones guardadas y la lista de fiables se conservan.

Mapa, Grafo, Detalles y Apps en el mapa tienen el botón **⧉**: el panel se separa en una ventana aparte (por ejemplo en un segundo monitor). **⇲ Volver a acoplar** lo devuelve a su sitio.

## 18. Los registros guardados en la TV

La app también guarda en la TV, en `/sdcard/Android/data/com.tvsnex.agent/files/logs/`:

- `connections-AAAAMMDD-hhmmss.csv` — una fila por conexión: hora, app, nombre de la app, protocolo, dominio, IP, puerto, fuente del dominio;
- `events-AAAAMMDD-hhmmss.jsonl` — todos los eventos, uno por línea.

Se descargan al PC con la línea de comandos: `python pc/tvsnex.py pull` (en `pc/logs/`). Los archivos rotan a los 20 MB y en la TV se guardan como máximo 300 MB; al desinstalar la app se borran.

## 19. Info y licencias

Clic en **Info y licencias** en la barra inferior: versión, autor, licencia (GPL-3.0), datos y componentes de terceros con sus licencias, y los **Términos de uso**.

![Info y licencias](16-about.png)

## 20. Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| Ninguna TV conectada | Ajustes › TV por Wi-Fi › Conectar, con la depuración activa en la TV ([capítulo 2](#2-activar-la-depuración-en-la-tv)); o conecta el cable USB y pulsa F5. |
| TV no autorizada | Confirma «¿Permitir depuración?» en la TV marcando «Permitir siempre desde este ordenador». |
| conexión a … fallida | Comprueba la IP de la TV y que la depuración de red esté activa; TV y PC deben estar en la misma red. Tras reiniciar la TV a veces hay que volver a activar la depuración de red. |
| adb no encontrado | Ajustes › ADB › Descargar / actualizar desde Google. |
| La VPN no está activa | Si pulsaste Cancelar en la TV, pulsa Stop y luego Start. Si aparece una solicitud de conexión VPN, confírmala; si hay otra VPN activa, desactívala. |
| Monitorización detenida por la TV | La monitorización en la TV se detuvo (conexión perdida, depuración desactivada, fallo): pulsa Start. |
| No aparece el icono VPN | Ajustes › Agente Android › Instalar ahora (concede el permiso de superposición), luego Start. |
| App «Sistema de la TV (root)» | Algunas apps de la TV (por ejemplo RaiPlay o el HbbTV en Philips) funcionan en el navegador nativo de la TV: Android no sabe decir qué app es, pero el dominio es correcto. |
| Windows no detecta la ubicación | Activa en Windows *Privacidad y seguridad › Ubicación* (servicios de ubicación y acceso para aplicaciones de escritorio), o elige la ubicación con clic derecho en el mapa. |
| Falta la base de datos de ciudades | Ajustes › Base de datos de ciudades de IP › Descargar / actualizar. |
