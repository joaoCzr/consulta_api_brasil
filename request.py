import requests

url = "https://brasilapi.com.br/api/cnpj/v1/"


def consulta_cnpj():
    print('''
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                    BEM-VINDO AO CONSULTERMINAL               ║
║                                                              ║
║       Consultas utilizando endpoints oficiais da BrasilAPI   ║
║                                                              ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║                    MENU PRINCIPAL                            ║
║                                                              ║
║   [1]  Consulta de CNPJ                                      ║
║                                                              ║
║   [0]  Sair                                                  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
''')

    while True:
        try:
            escolha = int(input('Escolha uma opção!: '))
        except ValueError:
            print("digite um valor válido")
            continue

        if escolha == 1:
            cnpj = str(input("Digite o cnpj que deseja consultar!"))
            if len(cnpj) < 14:
                print("digite um cnpj válido")
            else:
                consulta = url + cnpj
                request = requests.get(consulta)
                if request.status_code == 200:
                    dados = request.json()

                    # Dados principais
                    razao_social     = dados.get('razao_social', 'Não informado')
                    nome_fantasia    = dados.get('nome_fantasia') or 'Não informado'
                    cnpj_formatado   = dados.get('cnpj', 'Não informado')
                    situacao         = dados.get('descricao_situacao_cadastral', 'Não informado')
                    porte            = dados.get('descricao_porte') or dados.get('porte', 'Não informado')
                    natureza         = dados.get('natureza_juridica', 'Não informado')
                    abertura         = dados.get('data_inicio_atividade', 'Não informado')
                    capital          = dados.get('capital_social', 'Não informado')

                    # Atividade econômica
                    cnae_desc        = dados.get('cnae_fiscal_descricao', 'Não informado')

                    # Endereço
                    logradouro       = dados.get('logradouro', '')
                    numero           = dados.get('numero', '')
                    bairro           = dados.get('bairro', '')
                    municipio        = dados.get('municipio', '')
                    uf               = dados.get('uf', '')
                    cep              = dados.get('cep', '')
                    endereco = f"{logradouro}, {numero} - {bairro}, {municipio}/{uf} - CEP {cep}"

                    # Contato
                    telefone         = dados.get('ddd_telefone_1', 'Não informado')
                    email            = dados.get('email') or 'Não informado'

                    # Sócios (nome + qualificação)
                    lista = []
                    for socio in dados.get('qsa', []):
                        nome_socio    = socio.get('nome_socio', 'Não informado')
                        qualificacao  = socio.get('qualificacao_socio', '')
                        if qualificacao:
                            lista.append(f"{nome_socio} ({qualificacao})")
                        else:
                            lista.append(nome_socio)
                    socios_formatados = ", ".join(lista) if lista else "Nenhum sócio listado"

                    # Exibição
                    print("\n" + "=" * 60)
                    print(f"  RAZÃO SOCIAL:     {razao_social}")
                    print(f"  NOME FANTASIA:    {nome_fantasia}")
                    print(f"  CNPJ:             {cnpj_formatado}")
                    print(f"  SITUAÇÃO:         {situacao}")
                    print(f"  PORTE:            {porte}")
                    print(f"  NATUREZA JURÍD.:  {natureza}")
                    print(f"  ABERTURA:         {abertura}")
                    print(f"  CAPITAL SOCIAL:   R$ {capital}")
                    print(f"  ATIVIDADE:        {cnae_desc}")
                    print(f"  ENDEREÇO:         {endereco}")
                    print(f"  TELEFONE:         {telefone}")
                    print(f"  E-MAIL:           {email}")
                    print(f"  SÓCIOS:           {socios_formatados}")
                    print("=" * 60 + "\n")
                else:
                    if request.status_code == 429:
                        print("Foram feitos muitos requests, tente novamente mais tarde")
                        break
                    else:
                        print("erro inesperado!")
        elif escolha == 0:
            print("saindo...")
            break
        else:
            print("Escolha uma opção Válida!")


consulta_cnpj()