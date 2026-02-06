# Instalación y Configuración de Tailwind CSS

Este proyecto implementa las dos metodologías de instalación de Tailwind CSS descritas en el tutorial.

## 📁 Estructura del Proyecto

```
01-instalacion/
├── metodo-cdn/
│   └── index.html              # Método 1: Instalación mediante CDN
├── src/
│   ├── css/
│   │   ├── tailwind.css        # Archivo de configuración de Tailwind
│   │   └── estilos.css         # Archivo CSS generado (no editar)
│   └── index.html              # Método 2: Instalación mediante CLI
├── node_modules/               # Dependencias de Node (generado)
├── package.json                # Configuración del proyecto
└── package-lock.json           # Lock file de dependencias
```

## 🚀 Método 1: CDN (Pruebas Rápidas)

**Ubicación:** `metodo-cdn/index.html`

### Características:
- ✅ Instalación inmediata, sin configuración
- ✅ Ideal para prototipos y aprendizaje
- ⚠️ No recomendado para producción (archivo muy pesado)

### Cómo usar:
Simplemente abre el archivo `metodo-cdn/index.html` en tu navegador.

## 🛠️ Método 2: CLI (Recomendado para Producción)

**Ubicación:** `src/index.html`

### Características:
- ✅ Instalación profesional
- ✅ CSS optimizado (solo incluye las clases que usas)
- ✅ Compilación automática con `--watch`
- ✅ Mejor rendimiento

### Instalación (Ya completada):
```bash
# 1. Inicializar proyecto
npm init -y

# 2. Instalar Tailwind CSS
npm install tailwindcss @tailwindcss/cli
```

### Cómo usar:

1. **Iniciar el compilador de Tailwind:**
   ```bash
   npm run tailwind
   ```
   Este comando quedará ejecutándose en segundo plano, vigilando cambios en tus archivos HTML.

2. **Abrir el archivo HTML:**
   Abre `src/index.html` en tu navegador.

3. **Editar y ver cambios:**
   - Modifica las clases de Tailwind en `src/index.html`
   - El archivo `src/css/estilos.css` se regenerará automáticamente
   - Recarga el navegador para ver los cambios

4. **Detener el compilador:**
   Presiona `Ctrl + C` en la terminal.

## 📝 Archivos Importantes

### `src/css/tailwind.css`
Archivo de configuración que importa Tailwind:
```css
@import "tailwindcss";
```

### `src/css/estilos.css`
Archivo CSS generado automáticamente. **NO EDITAR MANUALMENTE**.

### `package.json`
Contiene el script personalizado:
```json
"scripts": {
  "tailwind": "npx tailwindcss -i ./src/css/tailwind.css -o ./src/css/estilos.css --watch"
}
```

## 🎨 Ejemplos de Clases Utilizadas

### Método CDN:
```html
<h1 class="text-3xl font-bold text-red-500">Instalación mediante CDN</h1>
```

### Método CLI:
```html
<h1 class="text-center text-white bg-red-900 p-8 font-bold text-5xl">
  Bienvenido a Tailwind mediante CLI
</h1>
```

## 🔗 Recursos

- [Documentación oficial de Tailwind CSS](https://tailwindcss.com/docs/installation)
- [Tailwind CSS v4 Browser CDN](https://tailwindcss.com/docs/installation/using-cdn)
- [Tailwind CSS CLI](https://tailwindcss.com/docs/installation)

## ⚙️ Requisitos

- Node.js (para el método CLI)
- Navegador web moderno

## 📌 Notas Importantes

1. **Preflight**: Tailwind aplica un reset CSS automático que elimina los estilos por defecto del navegador.
2. **Watch Mode**: El flag `--watch` mantiene el proceso activo para recompilar automáticamente.
3. **Optimización**: En producción, Tailwind solo incluye las clases que realmente usas en tu HTML.

---

**Autor:** Tutorial de Tailwind CSS  
**Versión de Tailwind:** 4.1.18
