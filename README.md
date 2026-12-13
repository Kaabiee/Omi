# 🐱 Omi — La aventura de los gatos

En este juego de plataformas, Omi recorre **20 niveles en 5 mundos** para encontrar
a su hermana Vale. Juega en solitario o con un amigo que controle a Nikky.

## Cómo jugar

En GitHub, elige **Code → Download ZIP**, descomprime el archivo y abre `index.html`
en tu navegador. El juego funciona sin conexión y guarda tu progreso automáticamente.

## 🎮 Controles

| Acción | Omi | Nikky (cooperativo) |
| --- | --- | --- |
| Moverse | `A` / `D` | `←` / `→` |
| Saltar o nadar | `W` o `Espacio` | `↑` |
| Agacharse | `S` | `↓` |
| Correr (mantener) o lanzar estambre | `J`, `X` o `Z` | `Shift` o `Enter` |

En solitario también puedes mover a Omi con las flechas. Usa `Esc` o `P` para pausar.
El juego admite mando y controles táctiles. Puedes cambiar las teclas en **Opciones → Controles**.

## Desarrollo

Usa solo **pnpm**. Con `pnpm start` inicias el servidor local y con `pnpm test` ejecutas las pruebas.

Edita los niveles, el guion y la música directamente en el bloque `DESIGN_DATA` de `index.html`,
sin aplicar parches al iniciar el juego.

[Historial de versiones](versiones/historial.md)
