import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import Aluno, Nota


def pagina_inicial(request):
    return render(request, "index.html")


def _ler_json(request):
    try:
        return json.loads(request.body), None
    except json.JSONDecodeError:
        return None, JsonResponse({"error": "JSON invalido"}, status=400)


def _buscar_aluno(aluno_id):
    try:
        return Aluno.objects.prefetch_related("notas").get(pk=aluno_id), None
    except Aluno.DoesNotExist:
        return None, JsonResponse({"erro": "Aluno nao encontrado"}, status=404)


def _buscar_nota(nota_id):
    try:
        return Nota.objects.select_related("aluno").get(pk=nota_id), None
    except Nota.DoesNotExist:
        return None, JsonResponse({"erro": "Nota nao encontrada"}, status=404)


@csrf_exempt
@require_http_methods(["GET", "POST"])
def api_alunos(request):
    if request.method == "GET":
        dados = [a.to_dict() for a in Aluno.objects.prefetch_related("notas").all()]
        return JsonResponse(dados, safe=False)

    payload, erro = _ler_json(request)
    if erro:
        return erro

    nome, idade = payload.get("nome"), payload.get("idade")
    matricula = payload.get("matricula", "")

    if not nome or not isinstance(idade, int):
        return JsonResponse({"error": "Dados invalidos."}, status=400)

    novo = Aluno.objects.create(nome=nome, idade=idade, matricula=str(matricula)[:20])
    return JsonResponse(novo.to_dict(), status=201)


@csrf_exempt
@require_http_methods(["DELETE", "PATCH"])
def aluno_detalhe(request, aluno_id):
    aluno, erro = _buscar_aluno(aluno_id)
    if erro:
        return erro

    if request.method == "DELETE":
        aluno.delete()
        return JsonResponse({"mensagem": "Aluno removido"})

    payload, erro = _ler_json(request)
    if erro:
        return erro

    if payload.get("nome"):
        aluno.nome = payload["nome"]
    if isinstance(payload.get("idade"), int):
        aluno.idade = payload["idade"]
    if payload.get("matricula") is not None:
        aluno.matricula = str(payload["matricula"])[:20]
    aluno.save()

    aluno = Aluno.objects.prefetch_related("notas").get(pk=aluno_id)
    return JsonResponse(aluno.to_dict())


@csrf_exempt
@require_http_methods(["POST"])
def api_notas(request, aluno_id):
    aluno, erro = _buscar_aluno(aluno_id)
    if erro:
        return erro

    payload, erro = _ler_json(request)
    if erro:
        return erro

    valor = payload.get("valor")
    descricao = payload.get("descricao", "")

    if not isinstance(valor, (int, float)):
        return JsonResponse({"error": "Valor de nota invalido."}, status=400)

    valor = float(valor)
    if valor < 0 or valor > 10:
        return JsonResponse({"error": "A nota deve estar entre 0 e 10."}, status=400)

    Nota.objects.create(aluno=aluno, valor=valor, descricao=str(descricao)[:60])

    aluno = Aluno.objects.prefetch_related("notas").get(pk=aluno_id)
    return JsonResponse(aluno.to_dict(), status=201)


@csrf_exempt
@require_http_methods(["DELETE"])
def remover_nota(request, nota_id):
    nota, erro = _buscar_nota(nota_id)
    if erro:
        return erro

    aluno_id = nota.aluno_id
    nota.delete()

    aluno = Aluno.objects.prefetch_related("notas").get(pk=aluno_id)
    return JsonResponse(aluno.to_dict())
