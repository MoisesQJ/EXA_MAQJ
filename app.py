from flask import Flask, jsonify, request
app = Flask(__name__)

#1
@app.route("/")
def inicio():
    return "<h1>Bienvenido al sistema de productos</h1>"

@app.route("/acerca")
def acerca():
    return jsonify({
        "aplicacion": "Gestion de productos",
        "version": 1.0,
        "autor": "Moises Alex Quispe Jurado"
    })

#2
productos=[
    {'id':1,'nombre':'Laptop','precio':5500},
    {'id':2,'nombre':'Mouse','precio':150},
    {'id':3,'nombre':'Teclado','precio':250},
]

@app.route("/productos",methods=['GET'])
def listar_productos():
    return jsonify(productos)

# GET - obtener una producto especificada
@app.route("/productos/<int:id>",methods=['GET'])
def obtener_producto(id):
    producto=None
    for p in productos:
        if p['id'] == id:
            producto=p
            break
    if producto:
        return jsonify(producto)
    return jsonify({'error':'producto no encontrado'}),404

# POST - crear o insertar un producto
@app.route("/productos/",methods=['POST'])
def crear_producto():
    nuevo_producto={
        'id':len(productos)+1,
        'nombre':request.json.get('nombre',''),
        'precio':request.json.get('precio','')
    }
    productos.append(nuevo_producto)
    return jsonify(nuevo_producto,{'mensaje':'producto agregado'}), 201


#para insertar en la pagina req bin
#{"nombre":"Laptop","precio":5500}
#{"nombre":"audifonos","precio":550}

# DELETE - eliminar producto
@app.route("/productos/<int:id>",methods=['DELETE'])
def eliminar_producto(id):
    global productos
    productos= [p for p in productos if p['id'] != id ]
    return jsonify({'mensaje':'producto eliminada'}), 200


if __name__=="__main__":
    app.run(debug=True)
