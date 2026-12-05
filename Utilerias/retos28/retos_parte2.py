"""
=====================================================================
  🐍  RETOS DE PYTHON PARA PRINCIPIANTES · PARTE 2  🐍
=====================================================================

¿CÓMO FUNCIONA?  (igual que en la parte 1)
  1. Cada reto es una función. Borra la palabra `pass` y escribe tu
     código en su lugar.
  2. Usa `return` para devolver el resultado (¡no `print`!).
  3. Guarda el archivo y ejecútalo en la terminal:

         python retos_parte2.py        -> revisa TODOS los retos
         python retos_parte2.py 3      -> revisa solo el BLOQUE 3
         python retos_parte2.py jugar  -> juega el bonus

  4. Verás:  ✅ correcto   ❌ incorrecto   ⏳ pendiente   💥 error

PLAN DE LA CLASE (3 horas aprox.)
  Bloque 1 · Variables y operaciones ........ 20 min
  Bloque 2 · Condicionales (if / elif / else)  30 min
  Bloque 3 · Bucles (for / while) ........... 35 min
  ☕ Descanso ................................ 10 min
  Bloque 4 · Listas y textos ................ 35 min
  Bloque 5 · Diccionarios ................... 30 min
  Bloque 6 · Reto final + juego bonus ....... 20 min

Ya tienes experiencia de la parte 1... ¡ahora subimos un poquito
el nivel! 🚀
=====================================================================
"""


# =====================================================================
#  BLOQUE 1 · VARIABLES Y OPERACIONES
# =====================================================================

def iniciales(nombre, apellido):
    """
    Reto 1.1 ⭐
    Devuelve las iniciales en mayúsculas, cada una seguida de un punto.
        iniciales("ana", "lópez")  ->  "A.L."
    Pista: nombre[0] te da la primera letra y .upper() la hace mayúscula.
    """
    pass


def precio_con_iva(precio):
    """
    Reto 1.2 ⭐
    Devuelve el precio con el 16% de IVA incluido.
        precio_con_iva(100)  ->  116.0
    Pista: precio + precio * 16 / 100
    """
    pass


def propina(cuenta, porcentaje):
    """
    Reto 1.3 ⭐
    Devuelve cuánto hay que dejar de propina.
        propina(500, 10)  ->  50.0
    """
    pass


def minutos_a_horas(minutos):
    """
    Reto 1.4 ⭐⭐
    Convierte minutos a un texto con horas y minutos.
        minutos_a_horas(125)  ->  "2 h 5 min"
    Pista: recuerda  //  y  %  de la parte 1.
    """
    pass


# =====================================================================
#  BLOQUE 2 · CONDICIONALES
# =====================================================================

def signo(numero):
    """
    Reto 2.1 ⭐
    Devuelve "positivo", "negativo" o "cero".
        signo(5)   ->  "positivo"
        signo(-3)  ->  "negativo"
        signo(0)   ->  "cero"
    """
    pass


def puede_votar(edad):
    """
    Reto 2.2 ⭐
    Devuelve True si la persona tiene 18 años o más.
        puede_votar(18)  ->  True
        puede_votar(15)  ->  False
    """
    pass


def precio_boleto(edad):
    """
    Reto 2.3 ⭐⭐
    El cine cobra según la edad:
        menores de 12 años  -> 50
        65 años o más       -> 40
        todos los demás     -> 80
        precio_boleto(8)   ->  50
        precio_boleto(30)  ->  80
    """
    pass


def tipo_triangulo(a, b, c):
    """
    Reto 2.4 ⭐⭐⭐
    Recibe los tres lados de un triángulo y devuelve:
        "equilatero"  si los tres lados son iguales
        "isosceles"   si solo dos lados son iguales
        "escaleno"    si los tres son diferentes
        tipo_triangulo(3, 3, 3)  ->  "equilatero"
        tipo_triangulo(3, 3, 5)  ->  "isosceles"
        tipo_triangulo(3, 4, 5)  ->  "escaleno"
    Pista: ¡ojo! los lados iguales pueden ser a y c, o b y c.
    """
    pass


# =====================================================================
#  BLOQUE 3 · BUCLES
# =====================================================================

def factorial(n):
    """
    Reto 3.1 ⭐
    Devuelve el factorial de n (multiplicar del 1 al n).
        factorial(5)  ->  120      (1 * 2 * 3 * 4 * 5)
        factorial(0)  ->  1
    Pista: empieza con  resultado = 1  (¡no con 0!).
    """
    pass


def cuenta_regresiva(n):
    """
    Reto 3.2 ⭐⭐
    Devuelve una lista que cuenta desde n hasta 1 y termina con
    "Despegue!".
        cuenta_regresiva(3)  ->  [3, 2, 1, "Despegue!"]
    Pista: range(n, 0, -1) cuenta hacia atrás.
    """
    pass


def contar_digitos(numero):
    """
    Reto 3.3 ⭐⭐
    Cuenta cuántos dígitos tiene un número entero positivo
    usando un bucle WHILE (sin convertirlo a texto).
        contar_digitos(2026)  ->  4
        contar_digitos(7)     ->  1
    Pista: numero // 10 le quita el último dígito: 2026 -> 202 -> 20 -> 2 -> 0
    """
    pass


def es_primo(n):
    """
    Reto 3.4 ⭐⭐⭐
    Un número primo solo se puede dividir entre 1 y entre sí mismo.
    El 1 NO es primo.
        es_primo(7)   ->  True
        es_primo(9)   ->  False
        es_primo(1)   ->  False
    Pista: prueba dividir n entre todos los números del 2 al n - 1.
           Si alguno da residuo 0, ya no es primo.
    """
    pass


# =====================================================================
#  BLOQUE 4 · LISTAS Y TEXTOS
# =====================================================================

def minimo(numeros):
    """
    Reto 4.1 ⭐
    Devuelve el número más pequeño de la lista. ¡Sin usar min()!
        minimo([4, 17, 2, 9])  ->  2
    Pista: es como maximo() de la parte 1, pero al revés.
    """
    pass


def contar_mayores(numeros, limite):
    """
    Reto 4.2 ⭐⭐
    Cuenta cuántos números de la lista son MAYORES que el límite.
        contar_mayores([5, 12, 8, 20, 3], 7)  ->  3
    """
    pass


def quitar_duplicados(lista):
    """
    Reto 4.3 ⭐⭐
    Devuelve una lista NUEVA sin elementos repetidos, conservando
    el orden en que aparecieron por primera vez.
        quitar_duplicados([1, 2, 2, 3, 1])  ->  [1, 2, 3]
    Pista: if elemento not in nueva:
    """
    pass


def capitalizar(frase):
    """
    Reto 4.4 ⭐⭐
    Pon en mayúscula la primera letra de cada palabra. ¡Sin usar .title()!
        capitalizar("hola mundo python")  ->  "Hola Mundo Python"
    Pista: frase.split() separa palabras y " ".join(lista) las vuelve a unir.
           palabra[0].upper() + palabra[1:]
    """
    pass


def palabra_mas_larga(frase):
    """
    Reto 4.5 ⭐⭐⭐
    Devuelve la palabra más larga de la frase.
    Si hay empate, devuelve la que aparece primero.
        palabra_mas_larga("me gusta programar en python")  ->  "programar"
    Pista: len(palabra) te dice cuántas letras tiene.
    """
    pass


# =====================================================================
#  BLOQUE 5 · DICCIONARIOS
# =====================================================================

def buscar_telefono(agenda, nombre):
    """
    Reto 5.1 ⭐⭐
    `agenda` es un diccionario  nombre -> teléfono.
    Devuelve el teléfono, o "No encontrado" si el nombre no existe.
        agenda = {"Ana": "555-1234", "Luis": "555-9876"}
        buscar_telefono(agenda, "Ana")   ->  "555-1234"
        buscar_telefono(agenda, "Pepe")  ->  "No encontrado"
    Pista: if nombre in agenda:   (o investiga  agenda.get(...) )
    """
    pass


def aprobados(calificaciones):
    """
    Reto 5.2 ⭐⭐
    `calificaciones` es un diccionario  alumno -> nota.
    Devuelve una lista con los nombres de quienes sacaron 70 o más.
        aprobados({"Ana": 95, "Luis": 60, "Eva": 70})  ->  ["Ana", "Eva"]
    Pista: for alumno, nota in calificaciones.items():
    """
    pass


def letra_mas_frecuente(texto):
    """
    Reto 5.3 ⭐⭐⭐
    Devuelve la letra que más se repite en el texto (ignora espacios
    y mayúsculas).
        letra_mas_frecuente("banana")      ->  "a"
        letra_mas_frecuente("Hola Mundo")  ->  "o"
    Pista: primero cuenta cada letra en un diccionario (como en
           contar_palabras de la parte 1) y luego busca la mayor.
    """
    pass


# =====================================================================
#  BLOQUE 6 · RETO FINAL 🏆
# =====================================================================

def cifrado_cesar(texto, desplazamiento):
    """
    Reto 6.1 ⭐⭐⭐⭐  (¡el código secreto de Julio César!)
    Recorre cada letra del texto `desplazamiento` lugares en el abecedario.
    Si llegas a la "z", vuelves a empezar en la "a".
    Los espacios se quedan igual. El texto viene en minúsculas.
        cifrado_cesar("abc", 1)         ->  "bcd"
        cifrado_cesar("xyz", 3)         ->  "abc"
        cifrado_cesar("hola mundo", 1)  ->  "ipmb nvoep"
    Pistas:
        abecedario = "abcdefghijklmnopqrstuvwxyz"
        abecedario.index("c")  ->  2
        (posicion + desplazamiento) % 26  ->  da la vuelta al llegar a la z
    Bonus: ¿cómo lo descifrarías? 🤔
    """
    pass


def piedra_papel_tijera():
    """
    🎮 BONUS (no se verifica automáticamente: ¡se juega!)
    Programa el juego "Piedra, papel o tijera" contra la computadora:
      1. El jugador escribe "piedra", "papel" o "tijera" con input().
      2. La computadora elige una opción al azar.
      3. Muestra quién ganó la ronda:
           piedra le gana a tijera, tijera a papel, papel a piedra.
      4. Gana quien llegue primero a 3 victorias.
    Pistas:
      import random
      compu = random.choice(["piedra", "papel", "tijera"])
      gana_a = {"piedra": "tijera", "tijera": "papel", "papel": "piedra"}
    Para jugar:  python retos_parte2.py jugar
    """
    pass


# =====================================================================
#  ⚠️  VERIFICADOR AUTOMÁTICO — No hace falta modificar nada de aquí abajo
# =====================================================================

PRUEBAS = {
    1: ("Variables y operaciones", [
        ("iniciales", ("ana", "lópez"), "A.L."),
        ("iniciales", ("Luis", "Pérez"), "L.P."),
        ("precio_con_iva", (100,), 116),
        ("precio_con_iva", (50,), 58),
        ("propina", (500, 10), 50),
        ("propina", (200, 15), 30),
        ("minutos_a_horas", (125,), "2 h 5 min"),
        ("minutos_a_horas", (60,), "1 h 0 min"),
    ]),
    2: ("Condicionales", [
        ("signo", (5,), "positivo"),
        ("signo", (-3,), "negativo"),
        ("signo", (0,), "cero"),
        ("puede_votar", (18,), True),
        ("puede_votar", (15,), False),
        ("precio_boleto", (8,), 50),
        ("precio_boleto", (12,), 80),
        ("precio_boleto", (30,), 80),
        ("precio_boleto", (65,), 40),
        ("tipo_triangulo", (3, 3, 3), "equilatero"),
        ("tipo_triangulo", (3, 3, 5), "isosceles"),
        ("tipo_triangulo", (5, 3, 5), "isosceles"),
        ("tipo_triangulo", (3, 5, 5), "isosceles"),
        ("tipo_triangulo", (3, 4, 5), "escaleno"),
    ]),
    3: ("Bucles", [
        ("factorial", (5,), 120),
        ("factorial", (0,), 1),
        ("cuenta_regresiva", (3,), [3, 2, 1, "Despegue!"]),
        ("cuenta_regresiva", (1,), [1, "Despegue!"]),
        ("contar_digitos", (2026,), 4),
        ("contar_digitos", (7,), 1),
        ("es_primo", (7,), True),
        ("es_primo", (2,), True),
        ("es_primo", (9,), False),
        ("es_primo", (1,), False),
    ]),
    4: ("Listas y textos", [
        ("minimo", ([4, 17, 2, 9],), 2),
        ("minimo", ([-5, -2, -9],), -9),
        ("contar_mayores", ([5, 12, 8, 20, 3], 7), 3),
        ("contar_mayores", ([1, 2, 3], 10), 0),
        ("quitar_duplicados", ([1, 2, 2, 3, 1],), [1, 2, 3]),
        ("quitar_duplicados", (["a", "b", "a"],), ["a", "b"]),
        ("capitalizar", ("hola mundo python",), "Hola Mundo Python"),
        ("palabra_mas_larga", ("me gusta programar en python",), "programar"),
        ("palabra_mas_larga", ("sol mar luz",), "sol"),
    ]),
    5: ("Diccionarios", [
        ("buscar_telefono", ({"Ana": "555-1234", "Luis": "555-9876"}, "Ana"),
         "555-1234"),
        ("buscar_telefono", ({"Ana": "555-1234"}, "Pepe"), "No encontrado"),
        ("aprobados", ({"Ana": 95, "Luis": 60, "Eva": 70},), ["Ana", "Eva"]),
        ("aprobados", ({"Leo": 10},), []),
        ("letra_mas_frecuente", ("banana",), "a"),
        ("letra_mas_frecuente", ("Hola Mundo",), "o"),
    ]),
    6: ("Reto final", [
        ("cifrado_cesar", ("abc", 1), "bcd"),
        ("cifrado_cesar", ("xyz", 3), "abc"),
        ("cifrado_cesar", ("hola mundo", 1), "ipmb nvoep"),
        ("cifrado_cesar", ("python", 0), "python"),
    ]),
}


def _iguales(obtenido, esperado):
    # Permite 116 == 116.0 y pequeñas diferencias de decimales
    if isinstance(esperado, (int, float)) and not isinstance(esperado, bool):
        if isinstance(obtenido, bool) or not isinstance(obtenido, (int, float)):
            return False
        return abs(obtenido - esperado) < 1e-9
    return obtenido == esperado


def verificar(funciones, bloque=None):
    bloques = [bloque] if bloque else sorted(PRUEBAS)
    total = correctas = 0
    estado_por_reto = {}

    for b in bloques:
        titulo, pruebas = PRUEBAS[b]
        print(f"\n━━━ BLOQUE {b} · {titulo} ━━━")
        for nombre, args, esperado in pruebas:
            total += 1
            funcion = funciones.get(nombre)
            llamada = f"{nombre}({', '.join(repr(a) for a in args)})"
            try:
                obtenido = funcion(*args)
            except Exception as e:
                print(f"  💥 {llamada}  ->  error: {type(e).__name__}: {e}")
                estado_por_reto[nombre] = False
                continue
            if obtenido is None and esperado is not None:
                print(f"  ⏳ {llamada}  ->  pendiente (¿olvidaste el return?)")
                estado_por_reto.setdefault(nombre, False)
            elif _iguales(obtenido, esperado):
                print(f"  ✅ {llamada}  ->  {obtenido!r}")
                correctas += 1
                estado_por_reto.setdefault(nombre, True)
            else:
                print(f"  ❌ {llamada}  ->  obtuve {obtenido!r}, esperaba {esperado!r}")
                estado_por_reto[nombre] = False

    retos_ok = sum(estado_por_reto.values())
    print("\n" + "═" * 55)
    print(f"  Pruebas superadas: {correctas}/{total}")
    print(f"  Retos completados: {retos_ok}/{len(estado_por_reto)}")
    barra = int(20 * correctas / total) if total else 0
    print(f"  [{'█' * barra}{'░' * (20 - barra)}] {100 * correctas // total}%")
    if correctas == total:
        print("  🏆 ¡INCREÍBLE! Completaste todos los retos de la parte 2. 🎉")
    print("═" * 55)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "jugar":
        piedra_papel_tijera()
    elif len(sys.argv) > 1 and sys.argv[1].isdigit() and int(sys.argv[1]) in PRUEBAS:
        verificar(globals(), int(sys.argv[1]))
    else:
        verificar(globals())
