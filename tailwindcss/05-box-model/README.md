# 05. Box Model y Layout - Implementación

Implementación completa del tutorial **05-Box-Model-y-Layout.md**.

## 📁 Estructura

```
05-box-model/
├── index.html          # Ejemplo completo interactivo
├── README.md           # Esta documentación
└── package.json        # Configuración NPM
```

## 🎯 Conceptos Implementados

### 1. **Width (Anchura)**

**Sistema numérico:** 1 unidad = 0.25rem (4px)
- `w-4` = 16px (4 × 4)
- `w-64` = 256px (64 × 4)

**Fracciones:**
- `w-1/2` = 50%
- `w-1/3` = 33.333%
- `w-full` = 100%

**Arbitrarios:**
```html
<div class="w-[500px]">500px exactos</div>
```

### 2. **Height (Altura)**

- `h-full` = 100%
- `h-screen` = 100vh (altura de ventana)
- `h-4/5` = 80%

⚠️ **Importante:** Para que `h-full` o porcentajes funcionen, el padre debe tener altura definida.

**Solución:**
```html
<body class="h-screen">
    <div class="h-4/5 bg-blue-500">
        Ahora sí funciona
    </div>
</body>
```

### 3. **Padding**

- `p-10` = 40px todos los lados
- `px-10` = horizontal (izq + der)
- `py-20` = vertical (arriba + abajo)
- `pt-4`, `pb-4`, `pl-4`, `pr-4` = individuales

### 4. **Margin**

Sintaxis idéntica a padding:
- `m-10`, `mx-10`, `my-20`
- `mt-4`, `mb-4`, `ml-4`, `mr-4`

**Centrar:**
```html
<div class="w-1/2 mx-auto">Centrado</div>
```

**Negativos:**
```html
<div class="-mt-6">Margen negativo</div>
```

### 5. **Bordes**

**Grosor:**
- `border` = 1px
- `border-2`, `border-4`, `border-8`
- `border-x-10`, `border-y-10`
- `border-t`, `border-b`, `border-l`, `border-r`

**Estilos:**
- `border-solid` (default)
- `border-dashed`
- `border-dotted`
- `border-double`

```html
<div class="border-4 border-blue-500 border-dashed">
    Borde azul discontinuo
</div>
```

### 6. **Espaciado entre Hijos (space-)**

Se aplica al **padre**:
```html
<nav class="space-y-4">
    <a href="#">Link 1</a>
    <a href="#">Link 2</a>
    <a href="#">Link 3</a>
</nav>
```

### 7. **Bordes entre Hijos (divide-)**

```html
<nav class="flex divide-x-4 divide-blue-500">
    <a href="#">Inicio</a>
    <a href="#">Acerca</a>
    <a href="#">Contacto</a>
</nav>
```

## ⚠️ Problema con `<a>` y Padding

Los `<a>` son **inline** por defecto. El padding vertical NO funciona correctamente.

**Solución:**
```html
<a href="#" class="px-8 py-4 inline-block">Enlace</a>
<!-- o -->
<a href="#" class="px-8 py-4 block">Enlace</a>
```

## 💡 Ejemplo: Card Profesional

```html
<div class="w-96 mx-auto my-8 border-2 border-gray-300 py-6 px-5 rounded-2xl space-y-6">
  <img src="imagen.jpg" class="w-full h-60 object-cover rounded-md" alt="">
  <h3 class="text-3xl font-bold">Título</h3>
  <p>Descripción...</p>
  <a href="#" class="block bg-blue-600 text-white text-center py-4 rounded-full">
    Leer más
  </a>
</div>
```

**Claves:**
- `w-96` = ancho fijo
- `mx-auto` = centrado
- `space-y-6` = separación automática entre hijos
- `object-cover` = imagen sin deformar
- `block` en `<a>` para que funcione el padding

## 🚀 Cómo Usar

```bash
# Abre:
05-box-model/index.html
```

## 📈 Progreso

- ✅ 01. Instalación y Configuración
- ✅ 02. Conceptos Base y Preflight
- ✅ 03. Colores y Personalización
- ✅ 04. Tipografía
- ✅ **05. Box Model y Layout** - **COMPLETADO** 🎉
- ⏳ 06. Flexbox - Pendiente

---

**Versión:** Tailwind CSS 4.1.18  
**Estado:** ✅ Completado
