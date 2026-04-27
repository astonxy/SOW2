def codigo_valido(codigo):
    return codigo.isdigit() and len(codigo) == 6


def cadastrar_produto(carga, codigo, descricao, quantidade_nf):
    carga[codigo] = {
        "descricao": descricao,
        "quantidade_nf": quantidade_nf,
        "quantidade_recebida": 0,
        "status": "PENDENTE"
    }


def conferir_produto(carga, codigo, quantidade):
    if not codigo_valido(codigo):
        return "Código inválido"

    if codigo not in carga:
        return "Produto não cadastrado"

    p = carga[codigo]
    p["quantidade_recebida"] += quantidade

    if p["quantidade_recebida"] == p["quantidade_nf"]:
        p["status"] = "OK"
    elif p["quantidade_recebida"] < p["quantidade_nf"]:
        p["status"] = "FALTOU"
    else:
        p["status"] = "SOBROU"

    return f"{p['descricao']} | NF: {p['quantidade_nf']} | Recebido: {p['quantidade_recebida']} | {p['status']}"


def gerar_relatorio(carga):
    faltou, sobrou, nao_veio = [], [], []

    for codigo, p in carga.items():
        linha = f"{codigo} - {p['descricao']} | NF {p['quantidade_nf']} | Recebido {p['quantidade_recebida']}"

        if p["quantidade_recebida"] == 0:
            nao_veio.append(linha)
        elif p["quantidade_recebida"] < p["quantidade_nf"]:
            faltou.append(linha)
        elif p["quantidade_recebida"] > p["quantidade_nf"]:
            sobrou.append(linha)

    return faltou, sobrou, nao_veio
