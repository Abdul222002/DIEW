# 📚 Libro Alado - E-commerce de Libros

Sitio web de comercio electrónico para la venta de libros y merchandising, con diseño moderno y experiencia de usuario optimizada.

---

## 🛠️ Tecnologías Utilizadas

- **HTML5** - Estructura semántica del sitio
- **CSS3** - Estilos, layouts (Grid/Flexbox) y animaciones
- **JavaScript** - Interactividad (futuras funcionalidades)
- **Google Fonts** - Tipografías Inter y Outfit
- **Figma** - Diseño de wireframes y mockups

---

## 📁 Estructura del Proyecto

```
EjercicioFigmaHTML/
├── index.html          # Página de inicio
├── tienda.html         # Catálogo de productos
├── css/
│   └── styles.css      # Estilos principales (840+ líneas)
├── images/             # Portadas de libros, tazas, logo
└── README.md
```

---

## ✨ Características

### Diseño Visual
- Logo grande (70px) con bordes redondeados
- Paleta violeta coherente (#940BEB, #C511EB, #E385F6)
- Sistema de variables CSS para consistencia
- Gradientes y sombras suaves

### Efectos Hover
- **Logo**: Escala y sombra
- **Navegación**: Subrayado animado
- **Ubicaciones**: Elevación con borde violeta
- **Filtros**: Desplazamiento lateral
- **Botones carrito**: Elevación y sombra

### Catálogo
- **12 libros** con títulos, autores y precios únicos (11,50€ - 24,90€)
- **6 tazas** de merchandising (15,50€)
- **Botones "Añadir al carrito"** (🛒) en todas las tarjetas

---

## � Responsividad y Diseño Adaptativo

El sitio web es completamente responsive, adaptándose a diferentes tamaños de pantalla mediante técnicas modernas de CSS. Esto asegura una experiencia óptima en dispositivos móviles, tablets y desktops.

### Fundamentos Técnicos
- **Meta Viewport**: Etiqueta `<meta name="viewport" content="width=device-width, initial-scale=1.0">` en el HTML para control de escala en móviles.
- **CSS Grid**: Layout principal del catálogo usando `grid-template-columns` para columnas flexibles.
- **Media Queries**: Ajustes automáticos del layout según el ancho de pantalla.

### Breakpoints Implementados
- **Desktop (>768px)**: 4 columnas de productos para máxima visualización.
- **Tablet (481px - 768px)**: 2 columnas para mantener legibilidad.
- **Móvil (≤480px)**: 1 columna por producto para facilitar la interacción táctil.

### Beneficios
- Experiencia de usuario fluida en todos los dispositivos.
- Sin necesidad de zoom o scroll horizontal.
- Mejora el SEO móvil y la accesibilidad.

---

## �🔧 Proceso de Desarrollo

### 1. Diseño en Figma
- Wireframes de baja fidelidad
- Mockups de alta fidelidad
- Definición de paleta y tipografías

### 2. Desarrollo Frontend
- Estructura HTML semántica
- CSS Grid para layout de productos (4 columnas)
- Sistema de variables CSS
- Componentes reutilizables (`.product-card`)

### 3. Mejoras UX/UI
- Efectos hover en elementos interactivos
- Transiciones suaves (0.3s ease)
- Optimización de espaciados y jerarquía visual
- Precio como texto (no botón)
- Badge sin opacar títulos

### 4. Contenido
- 12 títulos de libros únicos y específicos
- Precios variados y realistas
- Nombres correctos para productos de merchandising

---

## 🤖 Desarrollo Asistido por IA

Este proyecto fue desarrollado con la asistencia de **Antigravity (Google DeepMind)**, una IA de programación avanzada.

### Herramientas de IA Utilizadas

#### 1. **Generación y Edición de Código**
- Creación automática de HTML y CSS desde cero
- Refactorización y optimización de código
- Implementación de efectos hover y animaciones

#### 2. **Browser Subagent** 🌐
- **Navegación automatizada**: Apertura y prueba de páginas web
- **Verificación visual**: Screenshots de elementos específicos
- **Testing de interacciones**: Simulación de hover en botones, links, filtros
- **Inspección DOM**: Extracción y verificación de títulos de productos
- **Búsqueda de errores**: Detección de referencias a "audio premium"
- **Scroll y captura**: Navegación completa por ambas páginas
- **Grabaciones**: Videos `.webp` de todas las interacciones

Ejemplo de uso del Browser Subagent:
```javascript
// Verificar títulos de libros
Array.from(document.querySelectorAll('h3')).map(h3 => h3.innerText)

// Buscar referencias no deseadas
document.body.innerText.toLowerCase().includes('audio')
```

#### 3. **Gestión de Archivos**
- Creación de estructura de proyecto
- Edición múltiple de archivos HTML/CSS
- Generación de README.md y documentación

#### 4. **Verificación y Testing**
- Pruebas automáticas en navegador
- Verificación de los 12 títulos de libros
- Comprobación de botones de carrito (18 productos)
- Validación de efectos hover

### Proceso de Colaboración Humano-IA

1. **Usuario define requisitos** → "Quiero cambiar los títulos de los libros..."
2. **IA crea plan de implementación** → Documentación en `implementation_plan.md`
3. **Usuario revisa y aprueba** → Feedback y ajustes
4. **IA implementa cambios** → Edición de HTML/CSS
5. **IA verifica automáticamente** → Browser testing
6. **IA documenta resultados** → `walkthrough.md` con screenshots

### Ventajas del Desarrollo con IA

- ✅ **Velocidad**: Implementación rápida de cambios complejos
- ✅ **Consistencia**: Sistema de diseño coherente automáticamente
- ✅ **Testing automatizado**: Verificación visual instantánea
- ✅ **Documentación**: README y walkthroughs generados automáticamente
- ✅ **Iteración rápida**: Ajustes inmediatos basados en feedback

---

## 📊 Estadísticas del Proyecto

- **840+ líneas** de CSS
- **450+ líneas** de HTML (2 páginas)
- **18 productos** (12 libros + 6 tazas)
- **6 tipos** de efectos hover
- **20+ variables** CSS
- **21 imágenes** (libros, tazas, logo)

---

## 🚀 Instalación

1. Clonar o descargar el proyecto
2. Abrir `index.html` en un navegador moderno
3. Navegar a `tienda.html` desde el menú

No requiere instalación de dependencias ni servidor local.

---

## 👤 Autor

**Abdul - 2 DAW**  
Proyecto de diseño web desarrollado con asistencia de IA

---

## 📄 Licencia

Proyecto educativo sin fines comerciales.

---

**Última actualización**: Enero 2026
