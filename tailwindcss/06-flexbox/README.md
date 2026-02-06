# 06. Flexbox en Tailwind CSS

## 📚 Descripción

Este módulo cubre el sistema **Flexbox** de Tailwind CSS, un sistema de layout unidimensional que facilita la alineación y distribución de elementos en un contenedor.

## 🎯 Contenido del Tutorial

### 1. **Activar Flexbox**
- Clase `flex` para convertir un elemento en contenedor flex
- Diferencia entre display block y flex

### 2. **Dirección (flex-direction)**
- `flex-row` - Fila horizontal (por defecto)
- `flex-row-reverse` - Fila horizontal invertida
- `flex-col` - Columna vertical
- `flex-col-reverse` - Columna vertical invertida

### 3. **Alineación Vertical (items-)**
Controla el eje transversal:
- `items-start` - Alinea al inicio
- `items-center` - Centra verticalmente
- `items-end` - Alinea al final
- `items-stretch` - Estira para ocupar toda la altura
- `items-baseline` - Alinea por línea base del texto

### 4. **Distribución Horizontal (justify-)**
Controla el eje principal:
- `justify-start` - Agrupa al inicio
- `justify-center` - Centra horizontalmente
- `justify-end` - Agrupa al final
- `justify-between` - Espacio entre elementos
- `justify-around` - Espacio alrededor de elementos
- `justify-evenly` - Espacio uniforme

### 5. **Espaciado (gap-)**
- `gap-{n}` - Espacio entre todos los hijos
- `gap-x-{n}` - Espacio horizontal
- `gap-y-{n}` - Espacio vertical

### 6. **Navbar Completo**
Ejemplo práctico combinando:
- `flex`
- `items-center`
- `justify-between`
- `gap-`

### 7. **Alineación Individual (self-)**
Sobrescribe la alineación de un solo hijo:
- `self-start`
- `self-center`
- `self-end`
- `self-stretch`

### 8. **Orden (order-)**
Cambia el orden visual sin modificar el HTML:
- `order-0` (por defecto)
- `order-1`, `order-2`, etc.

### 9. **Crecimiento y Encogimiento**
- `flex-1` - Crece y encoge proporcionalmente
- `flex-auto` - Crece según contenido
- `flex-none` - No crece ni encoge
- `flex-grow` - Permite crecimiento
- `flex-shrink` - Permite encogimiento

### 10. **Ajuste de Línea (flex-wrap)**
- `flex-nowrap` - Todo en una línea (por defecto)
- `flex-wrap` - Permite múltiples líneas
- `flex-wrap-reverse` - Múltiples líneas invertidas

### 11. **Ejemplo Práctico**
Grid de cards responsive usando Flexbox

## 🚀 Cómo Usar

1. Abre `index.html` en tu navegador
2. Explora cada sección para ver ejemplos visuales
3. Inspecciona el código para ver las clases utilizadas
4. Experimenta modificando las clases en el navegador

## 💡 Conceptos Clave

### Eje Principal vs Eje Transversal
- **Eje Principal**: La dirección del flex (`flex-row` = horizontal, `flex-col` = vertical)
- **Eje Transversal**: Perpendicular al eje principal

### justify- vs items-
- `justify-` controla el **eje principal** (horizontal en `flex-row`)
- `items-` controla el **eje transversal** (vertical en `flex-row`)

### Patrón Común: Navbar
```html
<nav class="flex items-center justify-between px-10">
  <div>Logo</div>
  <div class="flex gap-10">Enlaces</div>
  <button>CTA</button>
</nav>
```

### Patrón Común: Centrado Perfecto
```html
<div class="flex items-center justify-center h-screen">
  <div>Contenido centrado</div>
</div>
```

## 🎨 Características del Diseño

- ✨ Gradientes modernos
- 🎯 Ejemplos visuales claros
- 📱 Diseño responsive
- 🌈 Código de colores por sección
- 💻 Snippets de código incluidos

## 📖 Recursos Adicionales

- [Documentación oficial de Tailwind - Flexbox](https://tailwindcss.com/docs/flex)
- [CSS Tricks - A Complete Guide to Flexbox](https://css-tricks.com/snippets/css/a-guide-to-flexbox/)
- [Flexbox Froggy](https://flexboxfroggy.com/) - Juego para practicar Flexbox

## ✅ Checklist de Aprendizaje

- [ ] Entiendo cómo activar Flexbox con `flex`
- [ ] Puedo cambiar la dirección con `flex-row` y `flex-col`
- [ ] Sé usar `items-center` para centrar verticalmente
- [ ] Sé usar `justify-between` para distribuir elementos
- [ ] Entiendo la diferencia entre `gap-`, `gap-x-` y `gap-y-`
- [ ] Puedo crear un navbar básico con Flexbox
- [ ] Entiendo `self-` para alineación individual
- [ ] Sé usar `order-` para reordenar elementos
- [ ] Entiendo `flex-1`, `flex-auto` y `flex-none`
- [ ] Sé usar `flex-wrap` para layouts responsive

## 🎯 Ejercicios Sugeridos

1. **Navbar Personalizado**: Crea tu propio navbar con logo, menú y botón
2. **Card Layout**: Crea un grid de 3 cards usando Flexbox
3. **Footer**: Diseña un footer con múltiples columnas
4. **Sidebar**: Crea un layout con sidebar y contenido principal
5. **Galería**: Haz una galería de imágenes con `flex-wrap`

## 🔗 Siguiente Tema

**07. Responsive Design** - Aprende a hacer tus diseños adaptables a diferentes tamaños de pantalla usando breakpoints de Tailwind.
