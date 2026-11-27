<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-claro.svg">
  <img src="assets/banner-claro.svg" alt="Héctor Vega — Secretaría de Marina, Capitanía de Puerto Regional en Veracruz">
</picture>

<div align="center">

[![Secretaría de Marina](https://img.shields.io/badge/Secretar%C3%ADa%20de%20Marina-Autoridad%20Mar%C3%ADtima%20Nacional-00002e?style=flat-square)](#)
[![Veracruz](https://img.shields.io/badge/Veracruz%2C%20M%C3%A9xico-Golfo%20de%20M%C3%A9xico-007234?style=flat-square)](#)
[![Sitio](https://img.shields.io/badge/mxhectorvega.github.io-4a90d9?style=flat-square&logo=githubpages&logoColor=white)](https://mxhectorvega.github.io)

</div>

---

## Sobre mí

Encargado del **Departamento de TIC y Meteorología** de la Capitanía de Puerto
Regional en Veracruz. Mi trabajo es que la información que sostiene la decisión
de **abrir o cerrar el puerto** llegue completa, a tiempo y verificable.

Me muevo entre tres mundos que en un puerto terminan siendo uno solo:
**infraestructura**, **redes** y **datos meteorológicos**. Cuando un sensor
falla, alguien tiene que saber por qué falló, qué mide en su lugar y con qué
confianza.

- 🧭 Operación portuaria: meteorología, oceanografía y estado de navegación
- 🖧 Infraestructura: virtualización, almacenamiento, redes y servicios
- 📊 Datos: ingesta, normalización, control de calidad y trazabilidad
- 📐 Todo lo anterior, citando la norma que lo rige

---

## Proyecto destacado

### SIMMOP Veracruz

**Sistema de Monitoreo Meteorológico y Operativo Portuario.** Integra siete
fuentes públicas en una sola base local, normaliza todo a UTC, valida cada
lectura contra rangos físicos y produce el reporte institucional de la
Capitanía.

<a href="https://github.com/mxhectorvega/simmop-veracruz">
  <img src="assets/tablero.png" alt="Tablero del SIMMOP Veracruz" width="100%">
</a>

<div align="center">

[![Repositorio](https://img.shields.io/badge/repositorio-simmop--veracruz-4a90d9?style=flat-square&logo=github&logoColor=white)](https://github.com/mxhectorvega/simmop-veracruz)
[![Licencia](https://img.shields.io/badge/licencia-MIT-c8a44a?style=flat-square)](https://github.com/mxhectorvega/simmop-veracruz/blob/main/LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://github.com/mxhectorvega/simmop-veracruz)
[![Dependencias](https://img.shields.io/badge/dependencias-ninguna-007234?style=flat-square)](https://github.com/mxhectorvega/simmop-veracruz)
[![Pruebas](https://img.shields.io/badge/pruebas-41%20en%20verde-2ea043?style=flat-square)](#)

</div>

| | |
|---|---|
| **El problema** | Las boyas de oleaje del puerto están fuera de servicio y el tablero oficial muestra los sensores en cero. Los datos vivos están dispersos en cinco portales, en husos y formatos distintos. |
| **La solución** | Una base local con siete fuentes integradas, todo en UTC, con latencia medida por observación y descartes auditables. |
| **Lo que no hace** | No mide oleaje —no existe sensor— y no decide: informa. El criterio de apertura y cierre es facultad de la Capitanía. |
| **Lo que respeta** | WMO-No. 8 · ISO 80000-3 · BIPM · RFC 3339 · WCAG 2.2 AA. Cada decisión con su norma citada. |

---

## Homelab

Donde esto corre y donde aprendo lo que después aplico.

| Nivel | Qué hay |
|---|---|
| **Virtualización** | Clúster de nodos Proxmox VE · contenedores LXC y máquinas virtuales |
| **Almacenamiento** | ZFS en espejo · NFS · respaldos con Proxmox Backup Server |
| **Red** | OPNsense como borde · segmentación, DHCP con reservas, DNS propio con filtrado · VPN de malla |
| **Servicios** | Jellyfin · Immich · Nextcloud · Home Assistant · servidores de juego · automatización |
| **Publicación** | Túnel inverso con Zero Trust: nada expuesto por puerto abierto |

El criterio es siempre el mismo: **si no se puede medir, respaldar y restaurar,
no está listo.**

---

## Herramientas

<div align="center">

**Sistemas**

![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Proxmox](https://img.shields.io/badge/Proxmox%20VE-E57000?style=flat-square&logo=proxmox&logoColor=white)
![Debian](https://img.shields.io/badge/Debian-A81D33?style=flat-square&logo=debian&logoColor=white)
![Arch](https://img.shields.io/badge/Arch-1793D1?style=flat-square&logo=archlinux&logoColor=white)

**Contenedores y almacenamiento**

![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![ZFS](https://img.shields.io/badge/ZFS-2b6cb0?style=flat-square)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)

**Red**

![OPNsense](https://img.shields.io/badge/OPNsense-D94F00?style=flat-square&logo=opnsense&logoColor=white)
![Cloudflare](https://img.shields.io/badge/Cloudflare%20Zero%20Trust-F38020?style=flat-square&logo=cloudflare&logoColor=white)
![WireGuard](https://img.shields.io/badge/WireGuard-88171A?style=flat-square&logo=wireguard&logoColor=white)

**Datos y automatización**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

</div>

---

## Actividad

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=mxhectorvega&show_icons=true&hide_border=true&include_all_commits=true&count_private=false&bg_color=00000000&title_color=c8a44a&text_color=a8bfd8&icon_color=4a90d9">
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=mxhectorvega&layout=compact&hide_border=true&langs_count=8&bg_color=00000000&title_color=c8a44a&text_color=a8bfd8">

<img src="https://streak-stats.demolab.com?user=mxhectorvega&hide_border=true&background=00000000&ring=c8a44a&fire=c8a44a&currStreakLabel=a8bfd8&sideLabels=a8bfd8&dates=8fa8c4&currStreakNum=f7f7f7&sideNums=f7f7f7">

</div>

---

<div align="center">

**mxhectorvega@gmail.com** · Veracruz, Ver. · México

<sub>Los datos con los que trabajo son públicos y de terceros; cada fuente conserva su titularidad.</sub>

</div>
