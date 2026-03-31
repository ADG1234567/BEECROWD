class ColaCircular:
    def __init__(self, n):
        self.cola = [i for i in range(1,n+1)]
        self.pos = n-1

    def elimina(self, paso):
        del( self.cola[( self.pos + paso) % len(self.cola)] )

c = ColaCircular( 5 )
print( c.cola )
k = 2
c.elimina(k)
print(c.cola)
c.elimina(k)
print(c.cola)
c.elimina(k)
print(c.cola)
