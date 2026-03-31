from sys import exit
class Archivo:
    def __init__(self, nombre):   # contructor
        self.nombre = nombre
        try:
            self.f = open(nombre, 'r')
        except:
            print(f'No se pudo abrir el archivo {nombre}')
            exit()

    def __del__(self):    # destructor
        try:
            self.f.close()
        except:
            print(f"NO se pudo cerrar el archivo")
            exit()

    def muestra(self):
        archivo = open("ascii.txt", 'r')  #Abre archivo ascii
        ass = []
        for linea in archivo:
            for i in linea:
                ass.append(i)       #guardo los elementos de ascii en una lista

        cc = []
        for linea in self.f:        
            cc.append(linea)
        NumEnt = int(cc[0]) # Guarda los elementos de los textos en una lista
        n = 1 
        ll = 0

        for i in range(0, NumEnt):
            listPal = []
            for i in cc[n]:
                listPal.append(i)
            print(listPal)
            n += 1 
            pp = len(listPal)

            for a in range(0, pp):
                for elemento in ass:
                    if elemento == listPal[a]:
                        print(ass[ll], end="")
                    ll += 1
                ll = 0

poop = Archivo("entrada.txt")
poop.muestra()