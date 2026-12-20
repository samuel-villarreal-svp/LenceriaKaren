from flask import Flask, request
from urllib.parse import quote


app = Flask(__name__)


MI_NUMERO_WHATSAPP = "3114497665"


productos = [
    {
        "id": 1,
        "nombre": "Cobija Ovejera",
        "imagen":"/static/Ovejera principal.jpeg",
         "imagenes":[   
             "/static/Ovejera 1.jpeg",
            "/static/Ovejera 2.jpeg",
            "/static/ovejera 3.jpeg"
        ],    
        "descripcion_corta": "Suave, cálida y acogedora, ideal para descansar en casa",
        "descripcion_larga": "Nuestra cobija ovejera está fabricada con materiales de alta calidad, ofreciendo una textura extremadamente suave y peludita que brinda una sensación de confort única. Es muy abrigada, ideal para las noches frías, tardes de descanso en el sofá o para usarla en la cama. Su diseño es ligero pero muy resistente, no se deforma fácilmente y mantiene su suavidad después de varios lavados. Perfecta para relajarte, ver televisión o dormir con mucho calor y comodidad, también es una excelente opción para regalar.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela ovejera de alta calidad<br>✅ Textura: Peludita y agradable al tacto<br>✅ Característica principal: Alta retención de calor<br>✅ Uso recomendado: Cama, sofá, descanso en casa<br>✅Ventaja: Resistente al lavado, no pierde su forma ni su suavidad",
        "precio": "$60.000"
    },
    {
        "id": 2,
        "nombre": "Cubrelecho Térmico",
        "imagen": "/static/cubrelecho1.jpeg",
        "imagenes":[   
                     "/static/cubrelecho2.jpeg",
                    "/static/cubrelecho3.jpeg",
                    "/static/cubrelecho5.jpeg"
                ], 
        "descripcion_corta": "Elegante, abrigado, suave, mantiene tu cama caliente toda la noche",
        "descripcion_larga": "Nuestro cubrelecho térmico está diseñado para brindarte calor constante y confort durante las noches frías. Fabricado con telas suaves al tacto que retienen el calor corporal de forma eficiente, sin necesidad de aparatos eléctricos. Es ligero, elegante y combina con cualquier decoración de tu habitación. Su material es transpirable, resistente y no se deforma con el uso ni los lavados.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela térmica de alta calidad<br>✅ Función: Retiene el calor corporal naturalmente<br>✅ Característica: Sin cables, sin electricidad, seguro y silencioso<br>✅ Uso: Cubrecama decorativo y abrigo adicional<br>✅ Ventaja: Transpirable, resistente al lavado, no se deforma",
        "precio": "$170.000"
    },
    {
        "id": 3,
        "nombre": "Sábanas",
        "imagen": "/static/sabana.jpeg",
        "imagenes":[   
                     "/static/sabana1.jpeg",
                    "/static/sabana2.jpeg",
                    "/static/sabana3.jpeg"
                ], 
        "descripcion_corta": "Frescas, suaves y resistentes, para un descanso cómodo toda la noche",
        "descripcion_larga": "Nuestras sábanas están fabricadas con telas de excelente calidad, suaves al tacto y muy frescas para tus noches de descanso. Se ajustan con facilidad a tu cama, manteniéndose en su lugar sin arrugarse fácilmente.Son resistente al lavado, no se deforman ni pierden su suavidad con el paso del tiempo. Disponible en varios colores para combinar con tu habitación.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela suave de alta calidad<br>✅ Sensación: Fresca y ligera al tacto<br>✅ Característica: Fácil de lavar, no se arruga fácilmente<br>✅ Uso: Cama individual, doble o matrimonial<br>✅ Ventaja: Resistente, duradera y mantiene su suavidad",
        "precio":"Desde $25.000"
    },
    {
        "id": 4,
        "nombre": "Cortinas de habitación",
        "imagen": "/static/cortina1.jpeg",
        "imagenes":[   
                     "/static/cortina2.jpeg",
                    "/static/cortina3.jpeg",
                    "/static/cortina4.jpeg"
                ], 
        "descripcion_corta": "Transforma el descanso en tu habitación con nuestras cortinas diseñadas para brindar privacidad, confort y estilo",
        "descripcion_larga": "Dale un cambio totalmente nuevo a tu habitación con estas hermosas cortinas. Te ayudan a regular la luz del sol cuando quieras descansar y te brindan toda la privacidad que necesitas. Son muy bonitas, se lavan con facilidad y no pierden su color con el paso del tiempo.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela gruesa y de buena calidad<br>✅ Función: Regular la luz y dar privacidad<br>✅ Colores y Diseños: Muchos modelos para elegir<br>✅ Mantenimiento: Se lavan sin problema<br>✅ Ventaja: Atractivas y decorativas para tu hogar",
        "precio": "$45.000"
    },
    {
        "id": 5,
        "nombre": "Colchas",
        "imagen": "/static/colcha1.jpeg",
        "imagenes":[   
                     "/static/colcha2.jpeg",
                    "/static/colcha3.jpeg",
                    "/static/colcha4.jpeg"
                ], 
        "descripcion_corta": "Colchas doble faz de alta calidad, el equilibrio perfecto entre estilo y descanso",
        "descripcion_larga": "Nuestras colchas combinan belleza y confort para tu habitación. Están fabricadas con telas suaves, ideales para decorar tu cama y darle un toque especial a tu cuarto. Son ligeras, fáciles de lavar y mantienen sus colores vivos por mucho tiempo.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela suave de alta calidad<br>✅ Función: Decorar y dar abrigo ligero<br>✅ Diseño: Varios modelos y colores<br>✅ Mantenimiento: Fácil de lavar<br>✅ Ventaja: No pierde el color ni se deforma",
        "precio": "$70.000"
    },
    {
        "id": 7,
        "nombre": "Toallas",
        "imagen": "/static/toalla1.jpeg",
        "imagenes":[   
                     "/static/toalla2.jpeg",
                    "/static/toalla3.jpeg",
                    "/static/toalla4.jpeg"
                ], 
        "descripcion_corta": "Suavidad envolvente y máxima absorción para tu baño",
        "descripcion_larga": "Nuestras toallas están fabricadas con materiales de alta calidad, muy suaves al tacto y con una gran capacidad de absorción para secarte rápidamente después del baño. Son resistentes a los lavados, manteniendo su suavidad y color por mucho tiempo. Disponibles en varios tamaños y colores para toda la familia.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela absorbente de alta calidad<br>✅ Característica: Secan rápidamente<br>✅ Diseño: Varios colores y tamaños<br>✅ Mantenimiento: Resistentes al lavado<br>✅ Ventaja: Conservan su suavidad por mucho tiempo",
        "precio": "Desde $15.000"
    },
    {
        "id": 8,
        "nombre": "Alfombra Peluda",
        "imagen": "/static/alfombra1.jpeg",
        "imagenes":[   
                     "/static/alfombra2.jpeg",
                    "/static/alfombra3.jpeg",
                    "/static/alfombra4.jpeg"
                ], 
        "descripcion_corta": "Transforma cualquier rincón de tu casa en un espacio acogedor con nuestra alfombra peluda de tacto  extra suave",
        "descripcion_larga": "Hermosa alfombra peluda que aporta calidez y un toque acogedor a cualquier espacio de tu hogar. Es muy suave al pisarla, resistente y fácil de limpiar. Disponible en muchos colores para combinar perfectamente con la decoración de tu habitación, sala o estudio.<br><br><strong>Especificaciones:</strong><br>✅ Material: Fibra peluda de alta calidad<br>✅ Sensación: Extra suave<br>✅ Diseño: Varios colores de 1.50m x 2,00m<br>✅ Mantenimiento: Fácil de limpiar",
        "precio": "$70.000"
    },
    {
        "id": 9,
        "nombre": "Cobija Semitérmica",
        "imagen": "/static/semi1.jpeg",
        "imagenes":[   
                     "/static/semi2.jpeg",
                    "/static/semi3.jpeg",
                    "/static/semi4.jpeg"
                ], 
        "descripcion_corta": "Cobija delgada, viajera y liviana",
        "descripcion_larga": "Práctica cobija delgada viajera semitérmica, muy liviana y fácil de doblar para llevar en tu maleta o bolso. Brinda un abrigo equilibrado en viajes. Ocupa muy poco espacio",
        "precio": "$15.000"
    },
        
]


sugerencias = [
    {
        "id": 13,
        "nombre": "Cobija Pato",
        "imagen": "/static/patoprincipal.jpeg",
        "imagenes":[   
                     "/static/pato1.jpeg",
                    "/static/pato2.jpeg",
                    "/static/pato3.jpeg"
                ], 
        "descripcion_corta": "Disfruta de un descanso cálido y placentero con nuestra Cobija Peluche",
        "descripcion_larga": "Hermosa cobija pato, reconocida por su gran capacidad de abrigo y su textura suave. Ideal para las noches más frías, muy ligera a pesar de dar mucho calor. Resistente al lavado, conserva su forma, su suavidad y sus colores por mucho tiempo. Perfecta para usar en la cama o en el sofá.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela pato de alta calidad<br>✅ Sensación: Suave al tacto<br>✅ Uso: Cama, sofá, descanso en casa<br>✅ Ventaja: No pierde su forma ni su calor después de lavar",
        "precio": "$25.000"
    },
    {
        "id": 14,
        "nombre": "Cobija Piña",
        "imagen": "/static/piña1.jpeg",
        "imagenes":[   
                     "/static/piña2.jpeg",
                    "/static/piña3.jpeg",
                    "/static/piña4.jpeg"
                ], 
        "descripcion_corta": "Cobija ultra suave, liviana y muy elegante para tu descanso",
        "descripcion_larga": "Hermosa cobija con textura en relieve tipo piña, ultra suave al tacto y muy decorativa para tu habitación. Es liviana, brinda calidez inmediata sin ser pesada, ideal para noches frías, tardes de descanso en el sofá o para decorar tu cama. Fácil de lavar, no suelta motas ni se destiñe y conserva su textura y suavidad por mucho tiempo.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela de alta calidad con relieve tipo piña<br>✅ Textura: En relieve, ultra suave al tacto<br>✅ Función: Abrigo ligero y decoración<br>✅ Diseño: Moderno, varios colores disponibles<br>✅ Ventaja: Liviana, fácil de lavar, no mota",
        "precio": "$35.000"
    },
    {
        "id": 15,
        "nombre": "Cobija Ganso",
        "imagen": "/static/gansoprincipal.jpeg",
        "imagenes":[   
                     "/static/ganso1.jpeg",
                    "/static/ganso 2.jpeg",
                    "/static/ganso 3.jpeg"
                ], 
        "descripcion_corta": "Cobija suave y extra abrigada para las noches frías",
        "descripcion_larga": "Nuestra cobija ganso es ideal para las noches más frías del año. Confeccionada con materiales de alta calidad, es muy suave al tacto, esponjosa y ofrece un abrigo intenso sin ser pesada. Se adapta perfectamente a la cama, al sofá o para descansar en casa. Resistente a los lavados, mantiene su volumen, su calor y su suavidad por mucho tiempo.<br><br><strong>Especificaciones:</strong><br>✅ Material: Tela de alta calidad tipo ganso<br>✅ Función: Abrigo intenso para climas fríos<br>✅ Sensación: Extra suave y esponjosa<br>✅ Uso: Cama, sofá, descanso en casa<br>✅ Ventaja: Conserva su volumen y calor después de lavar",
        "precio": "$30.000"
    }
]
@app.route("/")
def inicio():
    html_productos = ""
    for p in productos:
        html_productos += f'''
        <div class="tarjeta">
            <img src="{p['imagen']}" alt="{p['nombre']}">
            <h3>{p['nombre']}</h3>
            <p>{p['descripcion_corta']}</p>
            <p class="precio">{p['precio']}</p>
            <a class="boton" href="/producto/{p['id']}">Ver más detalles</a>
        </div>
        '''


    html_sugerencias = ""
    for s in sugerencias:
        html_sugerencias += f'''
        <div class="tarjeta">
            <img src="{s['imagen']}" alt="{s['nombre']}">
            <h3>{s['nombre']}</h3>
            <p>{s['descripcion_corta']}</p>
            <p class="precio">{s['precio']}</p>
            <a class="boton" href="/producto/{s['id']}">Ver más detalles</a>
        </div>
        '''


    pagina = f'''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lencería Karen - Catálogo</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }}
        body {{
            background-color: #f4f4f4;
        }}
        nav {{
            background-color: #F5F5DC;
            padding: 18px;
            text-align: center;
            border-bottom:3px solid gray
        }}
        nav a {{
            color: black;
            text-decoration: none;
            margin: 0 15px;
            font-size: 18px;
        }}
        nav a:hover {{
            color: #ff9800;
        }}
        header {{
            background-color: #9BFAB0;
            color: black;
            padding: 25px;
            text-align: center;
        }}
        .buscador {{
            max-width: 600px;
            margin: 25px auto;
            text-align: center;
        }}
        .buscador input {{
            width: 80%;
            padding: 12px;
            border-radius: 8px;
            border: none;
            font-size: 16px;
        }}
        .contenedor {{
            max-width: 1200px;
            margin: 30px auto;
            padding: 0 20px;
        }}
        h2 {{
            margin: 40px 0 20px;
            color: #333;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }}
        .tarjeta {{
            background: gray;
            border-radius: 12px;
            padding: 15px;
            box-shadow: 0 2px 8px #00000020;
            text-align: center;
        }}
        .tarjeta img {{
            width: 100%;
            height: 180px;
            object-fit: cover;
            border-radius: 8px;
        }}
        .tarjeta h3 {{
            margin: 12px 0 8px;
        }}
        .precio {{
            color: ;
            font-weight: bold;
            font-size: 18px;
            margin: 8px 0;
        }}
        .boton {{
            display: inline-block;
            background-color: #ff9800;
            color: black;
            padding: 10px 18px;
            border-radius: 6px;
            text-decoration: none;
            margin-top: 10px;
        }}
        .boton:hover {{
            background-color: #e68900;
        }}
        footer {{
            background-color: #222;
            color: #FFFFFF;
            text-align: center;
            padding: 15px;
            margin-top: 50px;
        }}
    </style>
</head>
<body>
    <nav>
        <a href="#inicio">Inicio</a>
        <a href="#productos">Productos</a>
        <a href="#sugerencias">Sugerencias</a>
        <a href="#contacto">Contacto</a>
    </nav>


    <header id="inicio">
        <h1>🛒 LENCERÍA KAREN</h1>
    </header>

    <div class="contenedor">
        <h2 id="productos">📦 Productos</h2>
        <div class="grid">
            {html_productos}
        </div>

        <h2 id="sugerencias">✨ Sugerencias para ti</h2>
        <div class="grid">
            {html_sugerencias}
        </div>
    </div>


    <footer id="contacto">
    <p>Lencería Karen</p>
    <p>📍 Bogotá, Carrera 12 #10-93, 2do Piso</p>
    <p>
        📞 <a href="https://wa.me/573114497665" target="_blank">3114497665</a> - 
        📞 <a href="https://wa.me/573104531587" target="_blank">3104531587</a>
</body>
</html>
    '''
    return pagina



import json
@app.route("/producto/<int:id_producto>")
def detalle_producto(id_producto):
    todos = productos + sugerencias
    producto_encontrado = None
    for item in todos:
        if item["id"] == id_producto:
            producto_encontrado = item
            break


    if producto_encontrado is None:
        return "<h1>Producto no encontrado 😥</h1><a href='/'>Volver al inicio</a>"


    p = producto_encontrado
    imagenes_json = json.dumps(p["imagenes"])
    pagina_detalle = f'''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{p['nombre']}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }}
        body {{
            background-color: #f4f4f4;
        }}
        nav {{
            background-color: #222;
            padding: 18px;
            text-align: center;
        }}
        nav a {{
            color: white;
            text-decoration: none;
            margin: 0 15px;
            font-size: 18px;
        }}
        nav a:hover {{
            color: #ff9800;
        }}
        .contenedor {{
            max-width: 800px;
            margin: 40px auto;
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 3px 10px #00000025;
        }}
        img {{
            width: 100%;
            border-radius: 10px;
            margin-bottom: 20px;
        }}
        h1 {{
            margin-bottom: 15px;
        }}
        .precio {{
            color: #e63946;
            font-weight: bold;
            font-size: 22px;
            margin: 15px 0;
        }}
        .boton {{
            display: inline-block;
            background-color: #ff9800;
            color: white;
            padding: 12px 22px;
            border-radius: 6px;
            text-decoration: none;
            margin-top: 20px;
        }}
        .boton:hover {{
            background-color: #e68900;
        }}
        .galeria {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 15px;
    width: 100%;
}}

.galeria img {{
    width: 80%;
    height: 350px;
    object-fit: contain;
    border-radius: 10px;
}}

.flecha {{
    background-color: #e63946;
    color: white;
    border: none;
    border-radius: 50%;
    width: 45px;
    height: 45px;
    font-size: 24px;
    cursor: pointer;
    flex-shrink: 0;
}}

    </style>
</head>
<body>
    <nav>
        <a href="/">🏠 Volver al inicio</a>
    </nav>
    <div class="contenedor">
<div class="galeria">
    <button type="button" class="flecha"
        onclick="cambiarImagen(-1)">❮</button>
    <img id="imagenProducto"
         src="{p['imagenes'][0]}"
         alt="{p['nombre']}">
    <button type="button" class="flecha"
        onclick="cambiarImagen(1)">❯</button>
</div>
            <h1>{p['nombre']}</h1>
        <p>{p['descripcion_larga']}</p>
        <p class="precio">Precio: {p['precio']}</p>
        <a class="boton" href="/pedido/{p['id']}">✅ Hacer Pedido</a>
    </div>
    <script>
const imagenes = {imagenes_json};
let indiceImagen = 0;
function cambiarImagen(direccion) {{
    indiceImagen = (indiceImagen + direccion + imagenes.length)
                   % imagenes.length;
    document.getElementById("imagenProducto").src =
        imagenes[indiceImagen];
}}
</script>
</body>
</html>
    '''
    return pagina_detalle




@app.route("/pedido/<int:id_producto>", methods=["GET", "POST"])
def formulario_pedido(id_producto):
    todos = productos + sugerencias
    producto_encontrado = None
    for item in todos:
        if item["id"] == id_producto:
            producto_encontrado = item
            break


    if producto_encontrado is None:
        return "<h1>Producto no encontrado 😥</h1><a href='/'>Volver al inicio</a>"


    p = producto_encontrado


    if request.method == "POST":
        nombre = request.form.get("nombre")
        telefono = request.form.get("telefono")
        direccion = request.form.get("direccion")
        cantidad = request.form.get("cantidad")


        mensaje = f"""NUEVO PEDIDO 🛒
Producto: {p['nombre']}
Precio: {p['precio']}
Cantidad: {cantidad}


Datos del cliente:
Nombre: {nombre}
Teléfono: {telefono}
Dirección: {direccion}
"""
        from urllib.parse import quote
        mensaje_codificado = quote(mensaje)
        link_whatsapp = f"https://wa.me/{MI_NUMERO_WHATSAPP}?text={mensaje_codificado}"


        resultado = f'''
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
.contenedor{{max-width:600px; margin:40px auto; background:white; padding:30px; border-radius:15px; text-align:center;}}
.boton {{display: inline-block; background-color: #25D366; color: white; padding: 14px 22px; border-radius: 6px; text-decoration: none; margin-top: 20px; font-weight:bold;}}
.boton:hover {{background-color:#1da852;}}
.boton_volver {{display: inline-block; background-color: #ff9800; color: white; padding: 12px 18px; border-radius: 6px; text-decoration: none; margin-top: 15px;}}
</style>
</head>
<body style="background:#f4f4f4;">
<div class="contenedor">
    <h2>✅ Pedido Recibido!</h2>
    <p>Abre WhatsApp y envíanos el pedido:</p>
    <a class="boton" target="_blank" href="{link_whatsapp}">💬 ENVIAR PEDIDO POR WHATSAPP</a>
    <br>
    <a class="boton_volver" href="/">⬅️ Volver al catálogo</a>
</div>
</body>
</html>
        '''
        return resultado


    formulario = f'''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hacer Pedido - {p['nombre']}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }}
        body {{
            background-color: #f4f4f4;
        }}
        nav {{
            background-color: #222;
            padding: 18px;
            text-align: center;
        }}
        nav a {{
            color: white;
            text-decoration: none;
            margin: 0 15px;
            font-size: 18px;
        }}
        nav a:hover {{
            color: #ff9800;
        }}
        .contenedor {{
            max-width: 600px;
            margin: 40px auto;
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 3px 10px #00000025;
        }}
        h2 {{
            text-align:center;
            margin-bottom:25px;
        }}
        label {{
            display:block;
            margin:12px 0 5px;
            font-weight:bold;
        }}
        input {{
            width:100%;
            padding:12px;
            border:1px solid #ccc;
            border-radius:8px;
            font-size:16px;
        }}
        .boton {{
            display: block;
            width:100%;
            background-color: #ff9800;
            color: white;
            padding: 14px;
            border: none;
            border-radius: 6px;
            font-size:18px;
            margin-top: 20px;
            cursor:pointer;
        }}
        .boton:hover {{
            background-color: #e68900;
        }}
    </style>
</head>
<body>
    <nav>
        <a href="/">🏠 Volver al inicio</a>
    </nav>
    <div class="contenedor">
        <h2>📝 Formulario de Pedido</h2>
        <p style="text-align:center; margin-bottom:20px;"><strong>Producto:</strong> {p['nombre']} | {p['precio']}</p>
        <form method="POST">
            <label>Nombre Completo:</label>
            <input type="text" name="nombre" required>


            <label>Teléfono:</label>
            <input type="tel" name="telefono" required>


            <label>Dirección de Entrega:</label>
            <input type="text" name="direccion" required>


            <label>Cantidad:</label>
            <input type="number" name="cantidad" min="1" value="1" required>


            <button class="boton" type="submit"> Enviar Pedido</button>
        </form>
    </div>
</body>
</html>
    '''
    return formulario




if __name__ == "__main__":
    app.run(debug=True)
