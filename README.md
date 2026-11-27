<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-claro.svg">
  <img src="assets/banner-claro.svg" alt="mxhectorvega — Linux, dotfiles, suckless, homelab">
</picture>

<div align="center">

[![Linux](https://img.shields.io/badge/Linux-Arch-1793D1?style=flat-square&logo=archlinux&logoColor=white)](#)
[![WM](https://img.shields.io/badge/WM-Hyprland%20%C2%B7%20bspwm%20%C2%B7%20sway-289c93?style=flat-square)](#)
[![Suckless](https://img.shields.io/badge/suckless-C-9aa0e0?style=flat-square)](#)
[![Homelab](https://img.shields.io/badge/homelab-self--hosted-d12f2c?style=flat-square)](#)
[![Sitio](https://img.shields.io/badge/mxhectorvega.github.io-2587cc?style=flat-square&logo=githubpages&logoColor=white)](https://mxhectorvega.github.io)

</div>

---

## Cómo llegué aquí

Nada de esto fue un plan. Fue una sucesión de *«¿por qué esto no funciona como
debería?»*, con meses entre una pregunta y la siguiente. Las fechas son las de
los repositorios: el registro real, sin adornos.

### 2020 · El taller

Mi primer repositorio es un arreglo. `fix`, el parche de `libxft-bgra` en Arch,
en junio. No empecé escribiendo software: empecé **reparando el que ya existía**.

Cuatro meses después subí cuatro repos el mismo día — `st`, `dmenu`, `tabbed` y
`surf`. Medio stack de suckless de golpe, el 4 de octubre. Ahí aprendí C: no
leyendo un manual, sino leyendo el código de otros y cambiándolo hasta que
hiciera lo que yo quería.

Dos días más tarde, `bspwm-arch`. Es el repo que más gente ha usado, y nació de
una tarde de configuración, no de una idea.

En noviembre lo mismo, en otro sitio: `bspwm-freebsd` y `bspwm-fedora`. No por
necesidad, sino por entender **qué hace que un entorno sea portable**. Y en
diciembre, `installarch` — para no repetir a mano lo que ya había hecho tres
veces — y `dwm`, mi propio gestor de ventanas.

Todo eso en seis meses.

### 2021 · Wayland y la máquina débil

El año empezó con `dwmblocks`, la barra de estado para mi `dwm`.

En octubre probé `i3`, y en noviembre me pasé a Wayland con `sway-arch`, cuando
Wayland todavía era territorio hostil: cosas que no funcionaban, aplicaciones
que no arrancaban, y aun así.

Ese mismo noviembre salió `zram-arch`. Tenía una máquina con poca memoria y
quería que funcionara igual de bien que las demás. No era un ejercicio teórico:
era mi computadora.

### 2022 · Cuando dejó de ser solo mío

`suckless` y `dotfiles`: la consolidación. Poner en un solo lugar lo que estaba
disperso en carpetas y notas.

Y pasó algo que no esperaba. La gente empezó a clonar `bspwm-arch` y `sway-arch`
para su propio escritorio. Mi configuración dejó de ser mi configuración.

### 2023 · El escritorio se me quedó chico

Tres repos marcan el cambio de interés.

`backupmc`: respaldos. Por primera vez me preocupé por **no perder datos**, y no
solo por que se vieran bien.

`hyprland`: el escritorio nuevo.

Y `dockerfiles` — *«scripts docker-compose for home server»*. Ese es el
parteaguas. Dejé de optimizar la máquina donde trabajo y empecé a construir la
infraestructura que sostiene todo lo demás.

### 2024–2025 · Mantener

La web personal, en diciembre de 2024. Y `pkg-install` en enero de 2026, para
mover paquetes entre máquinas sin volver a resolver dependencias a mano.

Años tranquilos en lo público. No todo lo que se aprende se publica — y eso
también es parte de la historia.

### 2025–2026 · Dejar de armar el escritorio

Después de años en Arch pasé a CachyOS. Y de ahí a Omarchy, donde llevo ya
varios meses.

No fue buscar algo nuevo. Fue reconocer que alguien había resuelto —y mejor— la
parte que yo llevaba años resolviendo a mano. Omarchy trae Hyprland ya pensado,
con criterio, en lugar de un escritorio que armé pieza por pieza durante meses.

Aprender a reconocer eso también es aprender. No todo hay que escribirlo uno.

### 2026 · Mis propios servicios

`jellyfin-livetv-bridge`: convertir listas M3U/HLS en un tuner con guía para
Jellyfin. Ya no es configuración — es software que resuelve un problema que
tenía y que nadie había resuelto para mí.

Y `simmop-veracruz`: ingesta, normalización y reporte de datos en tiempo real,
con cero dependencias.

Pero el cambio que más me importa no está en ningún repositorio. Es correr mis
propios servicios: mi instancia de IA, mis fotos, mis archivos, mis descargas,
mis respaldos.

No por desconfianza a lo que es gratis, sino por una razón simple: **si el
servicio es mío, la información es mía**. Control total sobre mis datos, y la
tranquilidad de saber exactamente dónde están.

Seis años después sigo haciendo lo mismo que el primer día — arreglar lo que no
funciona — pero ahora el problema es otro.

### Lo que no cambió

Sigo prefiriendo el software que cabe en la cabeza. Sigo compilando mis propias
herramientas. Sigo creyendo que **si no se puede respaldar y restaurar, no está
listo**.

Y sigo empezando por el *«¿por qué?»*.

---

## En qué ando

- 🐧 **Linux a fondo** — Omarchy de diario, con Arch por debajo. Antes Arch,
  CachyOS, FreeBSD, Fedora y Debian. Cuando algo no me gusta, lo parcheo o lo
  escribo.
- 🪟 **Ricing y dotfiles** — gestores de ventanas minimalistas, barras de estado
  propias, temas e iconos. La configuración *es* el proyecto.
- 🧩 **Suckless** — `dwm`, `dmenu`, `st`, `surf`, `tabbed`, `dwmblocks`:
  parcheados, compilados y versionados.
- 🏠 **Homelab** — virtualización, almacenamiento en espejo, red segmentada y
  servicios self-hosted.
- 📺 **Streaming** — OBS, escenas y automatización. De ahí salió el puente de
  Live TV.
- 📊 **Datos y automatización** — Python para lo que hay que medir, normalizar y
  vigilar.

---

## Proyectos

### Ricing y dotfiles

| Repo | Qué es |
|---|---|
| [**bspwm-arch**](https://github.com/mxhectorvega/bspwm-arch) `18★` | Configuraciones personales de ArchLinux. El más adoptado. |
| [**sway-arch**](https://github.com/mxhectorvega/sway-arch) `8★` | Configuración de Sway (Wayland) cómoda y lista para usar. |
| [**bspwm-freebsd**](https://github.com/mxhectorvega/bspwm-freebsd) `5★` | El mismo entorno, sobre FreeBSD. |
| [**hyprland**](https://github.com/mxhectorvega/hyprland) `4★` | Hyprland + Waybar + wofi + mako. Mi escritorio actual. |
| [**bspwm-fedora**](https://github.com/mxhectorvega/bspwm-fedora) `3★` | Y sobre Fedora. |
| [**temas**](https://github.com/mxhectorvega/temas) `2★` | Colección de temas e iconos. |
| [**dotfiles**](https://github.com/mxhectorvega/dotfiles) | El resto: zsh, vim, tmux, Xresources. |

### Suckless (C)

Parcheados, compilados y versionados. Software que se lee entero.

[`dwm`](https://github.com/mxhectorvega/dwm) ·
[`dmenu`](https://github.com/mxhectorvega/dmenu) ·
[`st`](https://github.com/mxhectorvega/st) ·
[`dwmblocks`](https://github.com/mxhectorvega/dwmblocks) ·
[`surf`](https://github.com/mxhectorvega/surf) ·
[`tabbed`](https://github.com/mxhectorvega/tabbed)

### Herramientas

| Repo | Qué es |
|---|---|
| [**installarch**](https://github.com/mxhectorvega/installarch) `6★` | Instalador automatizado de entornos minimalistas. |
| [**zram-arch**](https://github.com/mxhectorvega/zram-arch) `4★` | ZRAM optimizado para equipos con poca memoria. |
| [**fix**](https://github.com/mxhectorvega/fix) `1★` | Arreglo de `libxft-bgra` en Arch. Mi primer repo. |

### Self-hosting

| Repo | Qué es |
|---|---|
| [**jellyfin-livetv-bridge**](https://github.com/mxhectorvega/jellyfin-livetv-bridge) | Convierte listas M3U/HLS en un tuner con guía para Jellyfin. |
| [**backupmc**](https://github.com/mxhectorvega/backupmc) | Respaldos automatizados para servidor de Minecraft. |
| [**simmop-veracruz**](https://github.com/mxhectorvega/simmop-veracruz) | Ingesta y reporte de datos en tiempo real, con cero dependencias. |

---

## Homelab

Donde esto corre y donde aprendo lo que después aplico.

| Nivel | Qué hay |
|---|---|
| **Virtualización** | Nodos Proxmox VE · contenedores LXC y máquinas virtuales |
| **Almacenamiento** | ZFS en espejo · NFS · respaldos con Proxmox Backup Server |
| **Red** | Borde con OPNsense · segmentación, DHCP con reservas, DNS propio con filtrado · VPN de malla |
| **Servicios** | Jellyfin · Immich · Nextcloud · Home Assistant · **instancia propia de IA** · servidores de juego |
| **Publicación** | Túnel inverso con Zero Trust: nada expuesto por puerto abierto |

---

## Herramientas

<div align="center">

**Sistemas**

![Omarchy](https://img.shields.io/badge/Omarchy-289c93?style=flat-square)
![Arch](https://img.shields.io/badge/Arch-1793D1?style=flat-square&logo=archlinux&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![FreeBSD](https://img.shields.io/badge/FreeBSD-AB2B28?style=flat-square&logo=freebsd&logoColor=white)
![Debian](https://img.shields.io/badge/Debian-A81D33?style=flat-square&logo=debian&logoColor=white)

**Escritorio**

![Hyprland](https://img.shields.io/badge/Hyprland-289c93?style=flat-square)
![Wayland](https://img.shields.io/badge/Wayland-FFBC00?style=flat-square&logo=wayland&logoColor=black)
![Vim](https://img.shields.io/badge/Vim-019733?style=flat-square&logo=vim&logoColor=white)
![zsh](https://img.shields.io/badge/zsh-4EAA25?style=flat-square&logo=gnubash&logoColor=white)

**Infraestructura**

![Proxmox](https://img.shields.io/badge/Proxmox%20VE-E57000?style=flat-square&logo=proxmox&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![ZFS](https://img.shields.io/badge/ZFS-2587cc?style=flat-square)
![OPNsense](https://img.shields.io/badge/OPNsense-D94F00?style=flat-square&logo=opnsense&logoColor=white)
![Zero Trust](https://img.shields.io/badge/Zero%20Trust-F38020?style=flat-square&logo=cloudflare&logoColor=white)

**Código y datos**

![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Lua](https://img.shields.io/badge/Lua-2C2D72?style=flat-square&logo=lua&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

</div>

---

## Actividad

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=mxhectorvega&show_icons=true&hide_border=true&include_all_commits=true&count_private=false&bg_color=00000000&title_color=2587cc&text_color=8b949e&icon_color=289c93">
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=mxhectorvega&layout=compact&hide_border=true&langs_count=8&bg_color=00000000&title_color=2587cc&text_color=8b949e">

<img src="https://streak-stats.demolab.com?user=mxhectorvega&hide_border=true&background=00000000&ring=2587cc&fire=d12f2c&currStreakLabel=8b949e&sideLabels=8b949e&dates=6e7681&currStreakNum=dddddd&sideNums=dddddd">

</div>

---

<div align="center">

**mxhectorvega@gmail.com** · [mxhectorvega.github.io](https://mxhectorvega.github.io) · Veracruz, México

<sub>Si algo de aquí te sirvió, abre un issue o mándame un correo.</sub>

</div>
