# Mascot Sticker Packs

Una skill de agente para convertir la referencia de una mascota o personaje
en un paquete consistente de variantes: PNG transparentes, GIFs en bucle y
stickers animados listos para WhatsApp, Telegram, LINE, Discord y Slack.

**Sin APIs de pago.** La generación usa la herramienta de imagen disponible
en la sesión del agente; el recorte, la animación, la validación y el
empaquetado se hacen localmente con Python 3 + Pillow y ffmpeg.

## Qué incluye

- `SKILL.md` — el flujo completo: plan en manifest, biblia/bloqueo del
  personaje, generación, recorte, presets de movimiento, validación,
  revisión visual y empaquetado.
- `references/character-bible-template.md` — plantilla de identidad del
  personaje, con el ejemplo del panda de Mate+.
- `references/platforms.md` — especificaciones por plataforma con fecha
  de revisión.
- `assets/manifest-template.json` — plantilla de plan del paquete.
- `scripts/validate_pack.py` — validador local (formato, dimensiones,
  transparencia, cuadros y peso contra el límite de la plataforma).

## Uso

Instala la carpeta como skill de tu agente (por ejemplo en
`~/.claude/skills/mascot-sticker-packs/` o `~/.codex/skills/`) y pide algo
como:

> Crea 8 variantes de este personaje, manteniendo su apariencia y su
> playera, en GIF sin fondo y stickers de WhatsApp.

Valida un paquete generado con:

```bash
python3 scripts/validate_pack.py <carpeta> --platform whatsapp
```

## Origen

Nació del trabajo con el panda de Mate+ (variantes, GIFs sin fondo y
stickers de WhatsApp) y se mejoró estudiando skills públicas de stickers
y mascotas, adaptando sus buenas prácticas sin depender de servicios de
pago.

Solo crea paquetes de personajes sobre los que tengas derechos de uso.
La aprobación en tiendas de stickers la decide cada plataforma.
