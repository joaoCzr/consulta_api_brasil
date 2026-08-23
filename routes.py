import requests
from flask import Blueprint, render_template, request

bp = Blueprint('main', __name__)

URL = "https://brasilapi.com.br/api/cnpj/v1/"


def buscar_cnpj(cnpj):
    if len(cnpj) < 14:
        return {'erro': 'digite um cnpj válido'}

    resposta = requests.get(URL + cnpj)

    if resposta.status_code == 429:
        return {'erro': 'Foram feitos muitos requests, tente novamente mais tarde'}
    if resposta.status_code != 200:
        return {'erro': 'erro inesperado!'}

    dados = resposta.json()

    logradouro = dados.get('logradouro', '')
    numero     = dados.get('numero', '')
    bairro     = dados.get('bairro', '')
    municipio  = dados.get('municipio', '')
    uf         = dados.get('uf', '')
    cep        = dados.get('cep', '')
    endereco   = f"{logradouro}, {numero} - {bairro}, {municipio}/{uf} - CEP {cep}"

    lista = []
    for socio in dados.get('qsa', []):
        nome_socio   = socio.get('nome_socio', 'Não informado')
        qualificacao = socio.get('qualificacao_socio', '')
        if qualificacao:
            lista.append(f"{nome_socio} ({qualificacao})")
        else:
            lista.append(nome_socio)
    socios_formatados = ", ".join(lista) if lista else "Nenhum sócio listado"

    return {
        'razao_social':  dados.get('razao_social', 'Não informado'),
        'nome_fantasia': dados.get('nome_fantasia') or 'Não informado',
        'cnpj':          dados.get('cnpj', 'Não informado'),
        'situacao':      dados.get('descricao_situacao_cadastral', 'Não informado'),
        'porte':         dados.get('descricao_porte') or dados.get('porte', 'Não informado'),
        'natureza':      dados.get('natureza_juridica', 'Não informado'),
        'abertura':      dados.get('data_inicio_atividade', 'Não informado'),
        'capital':       dados.get('capital_social', 'Não informado'),
        'cnae_desc':     dados.get('cnae_fiscal_descricao', 'Não informado'),
        'endereco':      endereco,
        'telefone':      dados.get('ddd_telefone_1', 'Não informado'),
        'email':         dados.get('email') or 'Não informado',
        'socios':        socios_formatados,
    }


@bp.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    erro = None

    if request.method == 'POST':
        cnpj = request.form.get('cnpj', '')
        cnpj_limpo = ''.join(filter(str.isdigit, cnpj))
        dados = buscar_cnpj(cnpj_limpo)
        if 'erro' in dados:
            erro = dados['erro']
        else:
            resultado = dados

    return render_template('index.html', resultado=resultado, erro=erro)
