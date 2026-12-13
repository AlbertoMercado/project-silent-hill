# Despliegue en Netlify

Un solo sitio de Netlify, con una carpeta por capítulo y una portada generada por `tools/portada.py`:
```
/                 portada con la lista de capítulos
/capitulo-1/      Capitulo 1/build/index.html
/capitulo-2/      Capitulo 2/build/index.html (+ resources/)
```
Un capítulo nuevo aparece solo en cuanto tenga `Capitulo N/fuente/_historia.twee`, salvo mientras siga a medio migrar, con su `Capitulo N/deployment/` (T-005): entonces no se publica ni sale en la portada.

## Cómo se despliega
El workflow `.github/workflows/deploy.yml` compila los capítulos con Tweego y los sube con la CLI de Netlify.
- **Vista previa:** automática en cada push a una rama `restructure/*`. Genera una URL de borrador; no toca producción. La dirección sale en el log del paso final (`Website draft URL`).
- **Producción:** solo a mano. En GitHub, Actions → `deploy` → *Run workflow* con "producción" marcada. (GitHub solo muestra ese botón cuando el workflow está en la rama por defecto; hasta integrar en `master` se puede lanzar con `gh workflow run deploy.yml --ref <rama> -f produccion=true`.) También se puede publicar una vista previa desde el panel de Netlify (Deploys → *Publish deploy*).

## Configuración (una vez)
1. En Netlify, crea el sitio arrastrando una carpeta con un `index.html` cualquiera a "Upload your project files". No importes el repositorio: Netlify no tiene Tweego y falla al compilar.
2. Crea un token en Netlify (User settings → Applications → Personal access tokens), **con caducidad**.
3. En GitHub (Settings → Secrets and variables → Actions):
   - **Secrets** → `NETLIFY_AUTH_TOKEN` (el token).
   - **Variables** (no es secreto) → `NETLIFY_SITE_ID` (el *Project ID* del sitio: Project configuration → General; no es el nombre de la URL).
4. Si falta el token, el workflow termina con un aviso y no despliega.

## Cuando caduque el token
Los despliegues fallarán con un error de autenticación (pestaña Actions). El sitio publicado sigue funcionando. Crea un token nuevo y sustituye el valor del secreto `NETLIFY_AUTH_TOKEN`; nada más cambia. Anota la fecha de caducidad.

## Seguridad
El token actúa con tu cuenta de Netlify, no solo con este sitio. Guárdalo únicamente como secreto de GitHub, no lo pegues en chats ni ficheros, y si sospechas que se ha filtrado, bórralo en Netlify y crea otro.
