# 03. Colores y Personalización - Implementación

Este proyecto implementa los conceptos del tutorial **03-Colores-y-Personalizacion.md** sobre el sistema de colores de Tailwind CSS.

## 📁 Estructura del Proyecto

```
03-colores/
├── index.html                           # Página de navegación principal
├── 01-colores-basicos.html              # Paleta de colores e intensidades
├── 02-opacidad-transparencia.html       # Transparencia y efectos
├── 03-herencia-estilos.html             # Herencia de propiedades CSS
├── 04-valores-personalizados.html       # Arbitrary values (colores custom)
├── 05-iconos-svg.html                   # Iconos SVG con Tailwind
├── package.json                         # Configuración del proyecto
└── README.md                            # Esta documentación
```

## 🎯 Conceptos Implementados

### 1. **Uso Básico de Colores**
**Archivo:** `01-colores-basicos.html`

Los colores en Tailwind se aplican combinando:
- **Propiedad**: `text-`, `bg-`, `border-`
- **Color**: `red`, `blue`, `green`, `purple`, etc.
- **Intensidad**: `50` (más claro) a `950` (más oscuro)

**Ejemplos:**
```html
<!-- Texto -->
<p class="text-pink-600">Texto rosa</p>

<!-- Fondo -->
<div class="bg-red-900">Fondo rojo oscuro</div>

<!-- Borde -->
<div class="border-4 border-blue-500">Borde azul</div>
```

**Implementado:**
- ✅ Colores de texto (text-*)
- ✅ Colores de fondo (bg-*)
- ✅ Colores de borde (border-*)
- ✅ Intensidades de 50 a 950
- ✅ Paleta completa de colores

### 2. **Opacidad y Transparencia**
**Archivo:** `02-opacidad-transparencia.html`

Usa la sintaxis `/` para añadir transparencia:

```html
<!-- Texto con 50% de opacidad -->
<p class="text-pink-600/50">Texto semi-transparente</p>

<!-- Fondo con 90% de opacidad -->
<div class="bg-black/90">Fondo casi opaco</div>
```

**Implementado:**
- ✅ Opacidad en texto (text-color/opacity)
- ✅ Opacidad en fondos (bg-color/opacity)
- ✅ Efectos de capas superpuestas
- ✅ Tabla de referencia de opacidades
- ✅ Ejemplos creativos con transparencia

### 3. **Agrupación y Herencia de Estilos**
**Archivo:** `03-herencia-estilos.html`

**Propiedades que SÍ se heredan:**
- `text-color` - Color de texto
- `font-bold` - Peso de fuente
- `italic` - Estilo de fuente
- `text-center` - Alineación de texto
- `uppercase` - Transformación de texto

**Propiedades que NO se heredan:**
- `bg-color` - Color de fondo
- `padding` - Espaciado interno
- `margin` - Espaciado externo
- `border` - Bordes
- `width/height` - Dimensiones

**Ejemplo:**
```html
<div class="text-green-500 bg-black">
    <p>Este texto hereda el color verde</p>
    <p>Este también</p>
    <!-- El bg-black NO se hereda a los hijos -->
</div>
```

**Implementado:**
- ✅ Ejemplos de herencia de texto
- ✅ Ejemplos de NO herencia de caja
- ✅ Comparativas visuales
- ✅ Casos prácticos

### 4. **Valores Personalizados (Arbitrary Values)**
**Archivo:** `04-valores-personalizados.html`

Usa corchetes `[]` para colores que no están en la paleta de Tailwind:

```html
<!-- Color hexadecimal personalizado -->
<h1 class="bg-[#2E86AB] text-white">Color personalizado</h1>

<!-- Color de Facebook -->
<div class="bg-[#1877f2]">Facebook Blue</div>

<!-- RGB -->
<div class="bg-[rgb(255,107,107)]">Color RGB</div>

<!-- RGBA con transparencia -->
<div class="bg-[rgba(0,0,0,0.7)]">RGBA</div>
```

**Implementado:**
- ✅ Colores de marcas famosas (Facebook, Twitter, Instagram, etc.)
- ✅ Diferentes formatos (HEX, RGB, RGBA, HSL)
- ✅ Combinaciones creativas
- ✅ Guía de cuándo usar arbitrary values

### 5. **Iconos SVG con Tailwind**
**Archivo:** `05-iconos-svg.html`

**Pasos para usar SVG:**
1. Copia el código SVG
2. **Elimina** atributos en línea: `width`, `height`, `fill`
3. **Añade** clases de Tailwind: `w-*`, `h-*`, `fill-*`

**Ejemplo:**
```html
<svg
    xmlns="http://www.w3.org/2000/svg"
    viewBox="0 0 24 24"
    class="w-12 h-12 fill-[#1877f2]"
>
    <path d="M20 3H4a1..."></path>
</svg>
```

**Implementado:**
- ✅ Iconos de redes sociales con colores de marca
- ✅ Diferentes tamaños (w-6 a w-24)
- ✅ Botones con iconos
- ✅ Ejemplos de código

## 🚀 Cómo Usar

### Todos los archivos usan CDN (Apertura Directa)

```bash
# Página de índice con navegación
03-colores/index.html

# Ejemplos individuales
03-colores/01-colores-basicos.html
03-colores/02-opacidad-transparencia.html
03-colores/03-herencia-estilos.html
03-colores/04-valores-personalizados.html
03-colores/05-iconos-svg.html
```

## 📊 Tabla de Referencia: Intensidades de Color

| Intensidad | Uso Recomendado | Contraste de Texto |
|------------|-----------------|-------------------|
| 50 | Fondos muy claros | Texto oscuro |
| 100-200 | Fondos claros | Texto oscuro |
| 300-400 | Colores suaves | Texto oscuro |
| 500 | **Color base** | Texto blanco |
| 600-700 | Colores intensos | Texto blanco |
| 800-900 | Colores muy oscuros | Texto blanco |
| 950 | Casi negro | Texto blanco |

## 🎨 Paleta de Colores de Tailwind

Tailwind incluye los siguientes colores:
- **Grises**: `slate`, `gray`, `zinc`, `neutral`, `stone`
- **Colores**: `red`, `orange`, `amber`, `yellow`, `lime`, `green`, `emerald`, `teal`, `cyan`, `sky`, `blue`, `indigo`, `violet`, `purple`, `fuchsia`, `pink`, `rose`

Cada color tiene 10 intensidades (50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950).

## 💡 Sintaxis de Colores

### Colores de la Paleta
```html
<!-- Patrón: propiedad-color-intensidad -->
<div class="text-blue-500">Texto azul medio</div>
<div class="bg-red-900">Fondo rojo oscuro</div>
<div class="border-green-600">Borde verde intenso</div>
```

### Con Opacidad
```html
<!-- Patrón: propiedad-color-intensidad/opacidad -->
<div class="text-blue-500/50">Texto azul 50% opaco</div>
<div class="bg-black/80">Fondo negro 80% opaco</div>
```

### Valores Personalizados
```html
<!-- Patrón: propiedad-[valor] -->
<div class="bg-[#1877f2]">Color hexadecimal</div>
<div class="text-[rgb(255,107,107)]">Color RGB</div>
<div class="fill-[#25D366]">Fill SVG</div>
```

## 🎯 Ejemplos de Código Destacados

### Colores de Marca
```html
<!-- Facebook -->
<button class="bg-[#1877f2] text-white px-6 py-3 rounded-lg">
    Facebook
</button>

<!-- Twitter -->
<button class="bg-[#1DA1F2] text-white px-6 py-3 rounded-lg">
    Twitter
</button>

<!-- WhatsApp -->
<button class="bg-[#25D366] text-white px-6 py-3 rounded-lg">
    WhatsApp
</button>
```

### Efectos con Transparencia
```html
<!-- Overlay oscuro sobre imagen -->
<div class="relative">
    <img src="imagen.jpg" alt="Imagen">
    <div class="absolute inset-0 bg-black/50 flex items-center justify-center">
        <h2 class="text-white text-4xl font-bold">Título sobre imagen</h2>
    </div>
</div>
```

### Herencia de Estilos
```html
<!-- El color de texto se hereda a todos los hijos -->
<div class="text-blue-600 font-bold">
    <p>Este párrafo es azul y negrita</p>
    <p>Este también</p>
    <p>Todos heredan el color y peso de fuente</p>
</div>
```

### Iconos SVG
```html
<!-- Icono con tamaño y color personalizado -->
<svg
    xmlns="http://www.w3.org/2000/svg"
    viewBox="0 0 24 24"
    class="w-16 h-16 fill-[#1877f2] hover:fill-[#166fe5] transition-colors"
>
    <path d="..."></path>
</svg>
```

## 📝 Mejores Prácticas

### 1. Contraste de Texto
```html
<!-- ✅ BIEN: Texto blanco sobre fondo oscuro -->
<div class="bg-blue-900 text-white">Buen contraste</div>

<!-- ✅ BIEN: Texto oscuro sobre fondo claro -->
<div class="bg-blue-100 text-gray-800">Buen contraste</div>

<!-- ❌ MAL: Texto claro sobre fondo claro -->
<div class="bg-blue-100 text-white">Mal contraste</div>
```

### 2. Uso de Opacidad
```html
<!-- ✅ BIEN: Overlay semi-transparente -->
<div class="bg-black/70 text-white p-6">
    Contenido legible sobre fondo semi-transparente
</div>

<!-- ✅ BIEN: Texto con opacidad para jerarquía -->
<p class="text-gray-900">Texto principal</p>
<p class="text-gray-900/60">Texto secundario</p>
```

### 3. Cuándo Usar Arbitrary Values
```html
<!-- ✅ BIEN: Color de marca específico usado pocas veces -->
<button class="bg-[#1877f2]">Facebook</button>

<!-- ⚠️ CONSIDERA: Si usas este color muchas veces, configúralo -->
<!-- En lugar de repetir bg-[#1877f2] en 20 lugares -->
```

## 🔗 Recursos

- [Documentación de Colores de Tailwind](https://tailwindcss.com/docs/customizing-colors)
- [Paleta de Colores Completa](https://tailwindcss.com/docs/customizing-colors#color-palette-reference)
- [Arbitrary Values](https://tailwindcss.com/docs/adding-custom-styles#using-arbitrary-values)
- [Boxicons (Iconos SVG)](https://boxicons.com/)

## 📈 Progreso del Tutorial

- ✅ **01. Instalación y Configuración** - Completado
- ✅ **02. Conceptos Base y Preflight** - Completado
- ✅ **03. Colores y Personalización** - **COMPLETADO** 🎉
- ⏳ **04. Tipografía** - Pendiente
- ⏳ **05. Box Model y Layout** - Pendiente
- ⏳ **06. Flexbox** - Pendiente
- ⏳ **07. Responsive Design** - Pendiente

---

**Versión de Tailwind:** 4.1.18  
**Tutorial:** 03-Colores-y-Personalizacion.md  
**Estado:** ✅ Completado
