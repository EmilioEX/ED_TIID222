
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None
        self.parent = None #Agregamos padres de los nodos
        self.nivel = 0

    def addChildIzq(self, valor):
        if self.izq is None:
            self.izq = Nodo(valor)
            self.izq.parent = self
            self.izq.nivel = self.nivel + 1
            return self.izq
        print("Mi hijo IZQ ya tiene valor de", self.izq.valor)
        return None

    def addChildDer(self, valor):
        if self.der is None:
            self.der = Nodo(valor)
            self.der.parent = self
            self.der.nivel = self.nivel + 1
            return self.der
        print("Mi hijo DER ya tiene valor de", self.der.valor)
        return None


class Arbol:
    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.nivel = 0
        self.nivel = 0 # último nivel construido
        self.frontera = [raiz] # nodos del último nivel

    def _pedir_valor(self, nodo, lado):
        print("(Escribe algo para asignarle un valor o solo da enter para escribir nada)")
        texto = input(f"  Hijo {lado} de {nodo.valor}: ").strip()
        return int(texto) if texto else None

    def addNivel(self):
        #Pregunta por los hijos de cada nodo del último nivel.
        #Devuelve True si se agregó al menos un nodo.
        nuevos = []
        for nodo in self.frontera:
            v = self._pedir_valor(nodo, "IZQ")
            if v is not None:
                nuevos.append(nodo.addChildIzq(v))
            v = self._pedir_valor(nodo, "DER")
            if v is not None:
                nuevos.append(nodo.addChildDer(v))

        if not nuevos:
            return False
        self.frontera = nuevos
        self.nivel += 1
        return True

"""
raiz=Nodo(1)
raiz.izq=Nodo(2)
raiz.der=Nodo(3)

raiz.izq.izq=Nodo(4)
raiz.izq.der=Nodo(5)

raiz.der.izq=Nodo(6)
raiz.der.der=Nodo(7)

def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):
    if nodo is not None:
        print("   "*nivel+prefijo+str(nodo.valor))
        imprimir_arbol(nodo.izq, nivel+1, " izquierdo")
        imprimir_arbol(nodo.der, nivel+1, " derecho")

#imprimir_arbol(raiz)

ejer=Nodo(1)
ejer.izq=Nodo(2)
ejer.der=Nodo(3)
ejer.izq.izq=Nodo(4)
ejer.izq.der=Nodo(5)
ejer.der.izq=Nodo(6)
ejer.izq.izq.izq=Nodo(7)
ejer.izq.izq.der=Nodo(8)
ejer.izq.der.der=Nodo(9)
ejer.der.izq.izq=Nodo(10)
ejer.der.izq.izq.izq=Nodo(11)
ejer.der.izq.izq.der=Nodo(12)

imprimir_arbol(ejer)

╔═══╗
║   ║
╚═══╝⫽
"""

def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):
    if nodo is not None:
        print("   " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izq, nivel + 1, "izquierdo: ")
        imprimir_arbol(nodo.der, nivel + 1, "derecho: ")

print("====== Nivel 0 ======")
valor_raiz = int(input("Ingrese el valor de su nodo Raíz: "))
arbol = Arbol(Nodo(valor_raiz))

while True:
    print(f"====== Nivel {arbol.nivel + 1} ======")
    if not arbol.addNivel():
        print("No se agregaron nodos, el árbol termina aquí.")
        break
    if input("¿Desea agregar otro nivel? (s/n): ").lower() != "s":
        break

print()
imprimir_arbol(arbol.raiz)