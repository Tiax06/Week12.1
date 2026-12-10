from Pratiche.database.DAO import DAO

lista_fasi = DAO.getAllFasi()
print(len(lista_fasi))
for fase in lista_fasi:
    print(fase)

lista_tuple_archi = DAO.getArchi()
for arco in lista_tuple_archi:
    print(arco) #?????