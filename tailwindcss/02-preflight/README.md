# 02. Conceptos Base y Preflight - Implementación

Este proyecto implementa los conceptos del tutorial **02-Conceptos-Base-Preflight.md** sobre el sistema Preflight de Tailwind CSS.

## 📁 Estructura del Proyecto

```
02-preflight/
├── sin-tailwind.html                    # Ejemplo sin Tailwind (estilos del navegador)
├── con-tailwind-preflight.html          # Ejemplo con Tailwind y Preflight
├── con-utility-classes.html             # Ejemplo usando Utility Classes
├── comparativa.html                     # Comparativa visual lado a lado
├── src/
│   ├── index.html                       # Ejemplo con @layer base
│   └── css/
│       ├── tailwind.css                 # Configuración con @layer base
│       └── estilos.css                  # CSS generado
├── package.json                         # Configuración del proyecto
└── README.md                            # Esta documentación
```

## 🎯 Conceptos Implementados

### 1. **Preflight Reset**
Preflight es el sistema de reset CSS de Tailwind que elimina todos los estilos predeterminados del navegador.

**¿Por qué?**
- ✅ **Consistencia**: Tu web se ve igual en todos los navegadores
- ✅ **Control Total**: No hay estilos "sorpresa" del navegador
- ✅ **Lienzo en Blanco**: Empiezas desde cero

### 2. **Comparativa: Con y Sin Preflight**

| Elemento | Sin Tailwind | Con Tailwind (Preflight) |
|----------|--------------|--------------------------|
| `<h1>` | Grande, negrita, con margen | Tamaño base, peso normal, sin margen |
| `<ul>` | Tiene bullets y padding | Sin bullets, sin padding |
| `<a>` | Azul y subrayado | Hereda color, sin subrayado |
| `<button>` | Estilo del navegador | Sin estilo |

### 3. **Tres Enfoques de Estilizado**

#### A. Sin Tailwind (Estilos del Navegador)
```html
<h1>Título</h1>
<!-- Se ve grande y negrita automáticamente -->
```

#### B. Con Utility Classes
```html
<h1 class="text-4xl font-bold mb-4 text-blue-600">Título</h1>
<!-- Control explícito de cada aspecto -->
```

#### C. Con @layer base (Estilos Globales)
```css
@layer base {
  h1 {
    @apply text-4xl font-bold mb-4 text-blue-600;
  }
}
```
```html
<h1>Título</h1>
<!-- Se aplica automáticamente el estilo definido en @layer base -->
```

## 📂 Archivos del Proyecto

### 1. `sin-tailwind.html`
**Propósito:** Mostrar cómo se ven los elementos HTML con los estilos predeterminados del navegador.

**Características:**
- No incluye Tailwind CSS
- Muestra H1, H2, listas, enlaces, botones con estilos nativos
- Sirve como referencia de "antes"

### 2. `con-tailwind-preflight.html`
**Propósito:** Demostrar el efecto de Preflight (reset CSS de Tailwind).

**Características:**
- Incluye Tailwind CSS via CDN
- Los elementos NO tienen clases aplicadas
- Muestra cómo Preflight resetea todos los estilos
- Los elementos se ven "planos" sin estilo

### 3. `con-utility-classes.html`
**Propósito:** Mostrar cómo usar Utility Classes para estilizar elementos.

**Características:**
- Diseño completo usando solo clases de utilidad
- Ejemplos de:
  - Tipografía (`text-4xl`, `font-bold`)
  - Colores (`text-blue-600`, `bg-gray-50`)
  - Espaciado (`p-8`, `mb-4`, `space-y-2`)
  - Listas (`list-disc`, `list-inside`)
  - Botones con hover effects
  - Transiciones y animaciones

### 4. `comparativa.html`
**Propósito:** Comparación visual lado a lado.

**Características:**
- Layout de dos columnas con iframes
- Muestra `sin-tailwind.html` vs `con-tailwind-preflight.html`
- Facilita la comprensión del impacto de Preflight

### 5. `src/index.html` + `src/css/tailwind.css`
**Propósito:** Demostrar el uso de `@layer base` para estilos globales.

**Características:**
- Configuración CLI de Tailwind
- Estilos globales definidos en `@layer base`
- Los elementos se estilizan automáticamente sin clases
- Permite sobrescribir con clases específicas

## 🚀 Cómo Usar

### Archivos CDN (Apertura Directa)

Puedes abrir estos archivos directamente en tu navegador:

```bash
# Comparativa visual
comparativa.html

# Ejemplos individuales
sin-tailwind.html
con-tailwind-preflight.html
con-utility-classes.html
```

### Ejemplo con @layer base (Requiere Compilación)

1. **Iniciar el compilador:**
   ```bash
   npm run tailwind
   ```

2. **Abrir en el navegador:**
   ```bash
   src/index.html
   ```

3. **Editar estilos globales:**
   Modifica `src/css/tailwind.css` y los cambios se aplicarán automáticamente.

## 📝 Código de Ejemplo: @layer base

### `src/css/tailwind.css`

```css
@import "tailwindcss";

/* Estilos globales usando @layer base */
@layer base {
  h1 {
    @apply text-4xl font-bold mb-4 text-blue-600;
  }
  
  h2 {
    @apply text-2xl font-semibold mb-2 text-gray-700;
  }
  
  h3 {
    @apply text-xl font-semibold mb-3 text-gray-800;
  }
  
  p {
    @apply text-base text-gray-600 mb-4 leading-relaxed;
  }
  
  a {
    @apply text-blue-500 hover:text-blue-700 underline transition-colors duration-200;
  }
  
  ul {
    @apply list-disc list-inside space-y-2 text-gray-700 mb-4;
  }
  
  button {
    @apply bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-4 rounded transition-colors duration-200 cursor-pointer;
  }
}
```

### Ventajas de @layer base

✅ **No repetir clases:** Define una vez, aplica en todos lados
✅ **Consistencia:** Todos los H1 se ven igual automáticamente
✅ **Mantenibilidad:** Cambios centralizados
✅ **Sobrescribible:** Puedes usar clases específicas para casos especiales

### Sobrescribir Estilos Globales

Usa el modificador `!` (important) para sobrescribir:

```html
<!-- Este H1 usa el estilo global -->
<h1>Título Normal</h1>

<!-- Este H1 sobrescribe el color -->
<h1 class="!text-red-600">Título Rojo</h1>
```

## 🎨 Clases de Utilidad Usadas

### Tipografía
- `text-4xl`, `text-2xl`, `text-xl` - Tamaños de texto
- `font-bold`, `font-semibold` - Peso de fuente
- `leading-relaxed` - Altura de línea

### Colores
- `text-blue-600`, `text-gray-700` - Colores de texto
- `bg-gray-50`, `bg-white` - Colores de fondo
- `border-gray-300` - Colores de borde

### Espaciado
- `p-8`, `py-2`, `px-4` - Padding
- `mb-4`, `mb-2`, `my-6` - Margin
- `space-y-2` - Espaciado entre elementos hijos

### Layout
- `max-w-4xl` - Ancho máximo
- `mx-auto` - Centrar horizontalmente
- `flex`, `gap-4` - Flexbox

### Efectos
- `rounded`, `rounded-lg` - Bordes redondeados
- `shadow-lg` - Sombras
- `hover:bg-blue-600` - Efectos hover
- `transition-colors duration-200` - Transiciones

### Listas
- `list-disc` - Bullets circulares
- `list-inside` - Bullets dentro del contenedor
- `space-y-2` - Espaciado vertical entre items

## 💡 Conceptos Clave

### 1. Preflight es Automático
Cuando instalas Tailwind, Preflight se aplica automáticamente. No necesitas configurarlo.

### 2. Control Explícito
Con Tailwind, debes ser explícito sobre los estilos. Esto elimina sorpresas pero requiere más clases inicialmente.

### 3. @layer base es Opcional
Puedes usar `@layer base` si quieres estilos globales, pero no es obligatorio. Muchos proyectos usan solo utility classes.

### 4. Sobrescritura con !important
El modificador `!` añade `!important` a la regla CSS, permitiendo sobrescribir estilos globales.

## 🔧 Configuración del Proyecto

### package.json

```json
{
  "name": "02-preflight",
  "version": "1.0.0",
  "scripts": {
    "tailwind": "npx tailwindcss -i ./src/css/tailwind.css -o ./src/css/estilos.css --watch"
  },
  "dependencies": {
    "@tailwindcss/cli": "^4.1.18",
    "tailwindcss": "^4.1.18"
  }
}
```

## 📊 Comparativa de Enfoques

| Enfoque | Ventajas | Desventajas | Cuándo Usar |
|---------|----------|-------------|-------------|
| **Sin Tailwind** | Rápido para prototipos | Inconsistente entre navegadores | Nunca con Tailwind |
| **Utility Classes** | Control total, no hay conflictos | Muchas clases en HTML | Proyectos pequeños/medianos |
| **@layer base** | DRY, menos clases en HTML | Menos flexible | Proyectos grandes con patrones repetitivos |

## 🎯 Recomendaciones

1. **Empieza con Utility Classes:** Aprende primero cómo funcionan las clases de utilidad
2. **Usa @layer base para patrones:** Si repites las mismas clases muchas veces, considera @layer base
3. **Combina ambos enfoques:** Usa @layer base para elementos base y utility classes para casos específicos
4. **Revisa la comparativa:** Abre `comparativa.html` para entender visualmente el impacto de Preflight

## 🔗 Recursos

- [Documentación de Preflight](https://tailwindcss.com/docs/preflight)
- [Directiva @layer](https://tailwindcss.com/docs/adding-custom-styles#using-css-and-layer)
- [Directiva @apply](https://tailwindcss.com/docs/functions-and-directives#apply)

## ⚙️ Estado del Proyecto

✅ **Proceso de compilación activo** (para `src/index.html`)
```
≈ tailwindcss v4.1.18
Done in 65ms
```

---

**Versión de Tailwind:** 4.1.18  
**Tutorial:** 02-Conceptos-Base-Preflight.md  
**Estado:** ✅ Completado
