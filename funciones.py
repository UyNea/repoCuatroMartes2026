import random

def registrar_usuario(numero_usuarios):
    
    usuarios=[]
    for _ in range(numero_usuarios):
        usuarios={
            "nombre": input("ingrese nombre: "),
            "correo": input("ingrese el correo"),
            "contraseña": input("ingrese su contraseña")
        }
        usuarios.append(usuario)
    return(usuarios)
    
def registrar_medidas(numero_medidads):
    medidas=[]
    for _ in range(numero_medidas):
        medida= random.randint(1,450)
        medidas.append(medida)
    return medidas
        
        
def promediar_medidas(medidas):
    promedio= sum(medidas)/len(medidas)
    return promedio
    
def clasificar_promedio(promedio):
    if promedio >0 and promedio <= 250:
        return "operando a media capacidad"
    elif promedio > 250 and promedio <= 450:
        return "Operando a capacidad normal"
    elif promedio > 450:
        return "OE ESTO VA A QUEDAR COMO CHERNOBYL, APAGUE YA ESO"
    else:
        return "Ese sensor está como podrido"

    