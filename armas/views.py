import json
from django.core.exceptions import ValidationError
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Time

CAMPOS = ('nome', 'ano', 'jogadores', 'conquista', 'fonte', 'favorito')
OBRIGATORIOS = ('nome', 'ano', 'jogadores', 'conquista', 'fonte')

def serializar(time):
    return {'id': time.id, **{campo: getattr(time, campo) for campo in CAMPOS}}

def validar(time, request, novo=False):
    try:
        dados = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise ValueError('Envie um JSON válido.')
    if not isinstance(dados, dict):
        raise ValueError('Envie um objeto JSON.')
    for campo in OBRIGATORIOS:
        if novo and campo not in dados:
            raise ValueError(f'O campo {campo} é obrigatório.')
    for campo in CAMPOS:
        if campo not in dados:
            continue
        valor = dados[campo]
        if campo in ('nome', 'jogadores', 'conquista', 'fonte'):
            if not isinstance(valor, str) or not valor.strip():
                raise ValueError(f'O campo {campo} é obrigatório e deve ser um texto.')
            valor = valor.strip()
        elif campo == 'ano':
            if isinstance(valor, bool) or not isinstance(valor, int) or not 2000 <= valor <= 2100:
                raise ValueError('O ano deve ser um número inteiro entre 2000 e 2100.')
        elif campo == 'favorito' and not isinstance(valor, bool):
            raise ValueError('Favorito deve ser verdadeiro ou falso.')
        setattr(time, campo, valor)
    try:
        time.full_clean()
    except ValidationError as exc:
        raise ValueError('Dados inválidos: ' + '; '.join(exc.messages))

@csrf_exempt
def times(request):
    if request.method == 'GET':
        return JsonResponse({'times': [serializar(t) for t in Time.objects.order_by('-ano', 'nome')]})
    if request.method == 'POST':
        try:
            time = Time()
            validar(time, request, novo=True)
            time.save()
        except ValueError as exc:
            return JsonResponse({'erro': str(exc)}, status=400)
        return JsonResponse(serializar(time), status=201)
    return JsonResponse({'erro': 'Método não permitido.'}, status=405)

@csrf_exempt
def time_detalhe(request, id):
    try:
        time = Time.objects.get(pk=id)
    except Time.DoesNotExist:
        return JsonResponse({'erro': 'Time não encontrado.'}, status=404)
    if request.method == 'GET':
        return JsonResponse(serializar(time))
    if request.method == 'PUT':
        try:
            validar(time, request)
            time.save()
        except ValueError as exc:
            return JsonResponse({'erro': str(exc)}, status=400)
        return JsonResponse(serializar(time))
    if request.method == 'DELETE':
        time.delete()
        return HttpResponse(status=204)
    return JsonResponse({'erro': 'Método não permitido.'}, status=405)

def pagina(request):
    return render(request, 'armas/index.html')
