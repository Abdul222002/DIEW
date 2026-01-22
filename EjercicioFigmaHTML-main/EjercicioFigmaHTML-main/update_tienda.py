import re

# Leer el archivo
with open('tienda.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Primera pasada: Añadir apertura del div antes del precio
pattern1 = r'(\s+)<p class="product-price">'
replacement1 = r'\1<div class="product-actions">\n\1  <p class="product-price">'
content = re.sub(pattern1, replacement1, content)

# Segunda pasada: Cerrar el div después del botón
pattern2 = r'(</button>)\r?\n(\s+)</article>'
replacement2 = r'\1\n\2</div>\n\2</article>'
content = re.sub(pattern2, replacement2, content)

# Guardar
with open('tienda.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Actualizado correctamente')
