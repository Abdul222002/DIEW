# 04. Tipografía - Implementación

Implementación completa del tutorial **04-Tipografia.md** sobre el sistema de tipografía de Tailwind CSS.

## 📁 Estructura del Proyecto

```
04-tipografia/
├── index.html                    # Página de navegación
├── 01-fuentes-basicas.html       # Sans, Serif, Mono
├── 02-google-fonts.html          # Fuentes personalizadas
├── 03-tamanos-pesos.html         # Tamaños y pesos
├── README.md                     # Esta documentación
└── package.json                  # Configuración NPM
```

## 🎯 Conceptos Implementados

### 1. **Fuentes Básicas**
**Archivo:** `01-fuentes-basicas.html`

Tailwind incluye tres familias de fuentes:
- `font-sans` - Sans-Serif (por defecto)
- `font-serif` - Serif
- `font-mono` - Monospace

```html
<p class="font-sans">Fuente Sans-Serif</p>
<p class="font-serif">Fuente Serif</p>
<p class="font-mono">Fuente Monospace</p>
```

### 2. **Google Fonts**
**Archivo:** `02-google-fonts.html`

**Pasos:**
1. Ir a [Google Fonts](https://fonts.google.com/)
2. Seleccionar fuente y estilos
3. Copiar `<link>` en el `<head>`
4. Usar `font-[Nombre_Fuente]` (con guiones bajos)

```html
<head>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans..." rel="stylesheet">
</head>
<body class="font-[Plus_Jakarta_Sans]">
```

⚠️ **Importante:** Reemplazar espacios con `_`

### 3. **Tamaños de Texto**

Escala T-shirt (xs, sm, base, lg, xl...):

| Clase | Tamaño Aproximado |
|-------|-------------------|
| `text-xs` | 12px |
| `text-sm` | 14px |
| `text-base` | 16px |
| `text-lg` | 18px |
| `text-xl` | 20px |
| `text-2xl` | 24px |
| `text-3xl` | 30px |
| `text-4xl` | 36px |
| `text-5xl` | 48px |
| `text-6xl` | 60px |

```html
<p class="text-5xl">Texto grande</p>
<p class="text-[40px]">Tamaño personalizado</p>
```

### 4. **Pesos de Fuente**

| Clase | Peso CSS |
|-------|----------|
| `font-thin` | 100 |
| `font-light` | 300 |
| `font-normal` | 400 |
| `font-medium` | 500 |
| `font-bold` | 700 |
| `font-black` | 900 |

### 5. **Estilos y Alineación**

```html
<!-- Estilo -->
<p class="italic">Cursiva</p>

<!-- Alineación -->
<p class="text-start">Izquierda</p>
<p class="text-center">Centro</p>
<p class="text-end">Derecha</p>
<p class="text-justify">Justificado</p>
```

## 🚀 Cómo Usar

Todos los archivos usan CDN:

```bash
04-tipografia/index.html
04-tipografia/01-fuentes-basicas.html
04-tipografia/02-google-fonts.html
04-tipografia/03-tamanos-pesos.html
```

## 💡 Ejemplo Combinado

```html
<h1 class="text-5xl font-medium italic text-start">
  Textos en Tailwind
</h1>
```

Combina:
- `text-5xl` - Tamaño grande
- `font-medium` - Peso medio
- `italic` - Cursiva
- `text-start` - Alineación izquierda

## 📈 Progreso del Tutorial

- ✅ 01. Instalación y Configuración
- ✅ 02. Conceptos Base y Preflight
- ✅ 03. Colores y Personalización
- ✅ **04. Tipografía** - **COMPLETADO** 🎉
- ⏳ 05. Box Model y Layout - Pendiente

---

**Versión:** Tailwind CSS 4.1.18  
**Estado:** ✅ Completado
