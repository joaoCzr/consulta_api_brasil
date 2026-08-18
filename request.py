import requests
url = "https://brasilapi.com.br/api/cnpj/v1/"
print('''
                    =================================  
                    BEM VINDO AO PROGRAMA API VIA CLI
                    =================================

                    - PRA COMEÇAR ESCOLHAR UMA OPÇÃO-
                    1- Consulta de cnpj: 
''')
try:
    escolha = int(input('Digite o número da sua escolha: '))

except ValueError:
    print('Digite um valor válido ')



if escolha ==1:
    cnpj = str(input("Digite o cpnj que deseja consultar!"))


    consulta =url + cnpj

    request = requests.get(consulta)

    dados = request.json()

    
    razao_social = dados['razao_social']
    localizacao_sede = dados['uf']
    lista=[]
    for socio in dados['qsa']:
        socios=socio['nome_socio']
        lista.append(socios)
        socios_formatados = ", ".join(lista)


    





    print(F"A EMPRESA CONSULTADA É {razao_social}, com sede localizada em {localizacao_sede}, e tem como socios {socios_formatados}")


    
    


    
