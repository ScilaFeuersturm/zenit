# Despliegue en Render

`render.yaml` define tres servicios en Virginia; la base de datos está en Neon:

- `zenit-web`: landing pública, sitio estático.
- `zenit-app`: versión web de la app Expo, sitio estático con fallback SPA.
- `zenit-api`: FastAPI en Docker, un worker para conservar el funcionamiento del chat.
- Base de datos: PostgreSQL en [Neon](https://neon.tech) (plan gratuito, región AWS us-east-1). Su URL se carga a mano en **zenit-api → Environment → `DATABASE_URL`**; no se guarda en Git.

Las URLs públicas se enlazan mediante variables de Render. No se incluyen secretos en Git. Render genera `SECRET_KEY`. Las credenciales iniciales se configuran como variables secretas de Render.

## Primer acceso

La cuenta inicial se define con `FIRST_ADMIN_EMAIL` y `FIRST_ADMIN_PASSWORD` en **zenit-api → Environment** dentro del Dashboard. No publiques esa contraseña. El arranque crea esa cuenta si no existe, incluso si ya hay otros administradores. Si cambiás las variables `FIRST_ADMIN_*` después del primer arranque, el usuario existente no se modifica automáticamente. Desde **Equipo**, un administrador puede crear más administradores o empleados. La API exige rol administrador para listar o crear esas cuentas.

## Plan gratuito

La API usa el plan Free y puede demorar en responder después de un período sin tráfico. Comparte el cupo de horas gratuitas del workspace con sus otras APIs.

La base se mudó de Render a Neon el 2/12/2026 porque PostgreSQL Free de Render vence a los 30 días; el plan gratuito de Neon no vence, pero tiene límite de espacio y la base se suspende sin uso (la primera consulta tarda un poco más).

La página institucional presenta Zenit, sus experiencias y el contacto, con enlaces al Instagram público. La entrada web de la app sin sesión abre esa página; el login sigue disponible en `/login`. Android muestra una bienvenida institucional antes de ingresar.

## Desarrollo local

La configuración local sigue usando los valores de `frontend/app.json` y `backend/.env`. Para apuntar Expo a otra API, configurá `EXPO_PUBLIC_API_URL` al iniciar o exportar la app. La URL WebSocket se deriva automáticamente de esa URL.

La landing se puede servir directamente, o generar con `APP_URL=https://... API_URL=https://... node build.cjs` desde `zenitapp/landing`.

Los cambios preparados para Render están en GitHub; la carpeta original del Escritorio no fue modificada.
