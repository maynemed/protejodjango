from django.http import HttpResponse
from django.shortcuts import render


class Cliente:
    def __init__(self, codcli, nome, telefone):
        self.codcli = codcli
        self.nome = nome
        self.telefone = telefone


def cadastrar(request):
    if request.method == 'POST':
        codcli = request.POST.get('codcli')
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')

        cliente = Cliente(codcli, nome, telefone)

        return HttpResponse(f"Cliente cadastrado com sucesso! <br> Código: {cliente.codcli} <br> "
                            f"Nome:{cliente.nome} <br> Telefone: {cliente.telefone}")
    return render(request, 'fcadcliente.html')





