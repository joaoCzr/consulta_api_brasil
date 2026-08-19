import requests
url = "https://brasilapi.com.br/api/cnpj/v1/"
print('''''
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                    BEM-VINDO AO CONSULTERMINAL              ║
║                                                              ║
║       Consultas utilizando endpoints oficiais da BrasilAPI   ║
║                                                              ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║                    MENU PRINCIPAL                            ║
║                                                              ║
║   [1]  Consulta de CNPJ                                      ║
║                                                              ║
║   [0]  Sair                                                   ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

         ''')
while True:
    try:
        escolha = int(input('Escolha uma opção!: '))
    except ValueError:
        print("digite um valor válido")
      
        continue


    except ValueError:
        print('Digite um valor válido ')

   
   


    
    if escolha ==1:
        cnpj = str(input("Digite o cpnj que deseja consultar!"))
        
        if len(cnpj) <14:
            print("digite um cnpj válido")
        else:



            consulta =url + cnpj

            request = requests.get(consulta)

            if request.status_code ==200:

                dados = request.json()
                razao_social = dados['razao_social']
                localizacao_sede = dados['uf']
                lista=[]
                for socio in dados['qsa']:
                    socios=socio['nome_socio']
                    lista.append(socios)
                    socios_formatados = ", ".join(lista)
                print(F"A EMPRESA CONSULTADA É {razao_social}, com sede localizada em {localizacao_sede}, e tem como socios {socios_formatados}")

            else:
                if request.status_code == 429:
                    print("Foram  feitos muitos requests, tente novamente mais tarde ")
                    break
                else:
                    print("erro inesperado!")
    elif escolha ==0:
            print("saindo...")
            break

    

    else:
        print("Escolha uma opção Válida!")
        
    


    
