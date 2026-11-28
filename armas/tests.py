import json
from django.test import TestCase
from .models import Time


class ApiTests(TestCase):
    def setUp(self):
        self.dados = {'nome': 'NAVI', 'ano': 2024, 'jogadores': 'b1t, jL', 'conquista': 'Time do ano', 'fonte': 'https://example.com'}
        self.time = Time.objects.create(**self.dados)

    def enviar(self, metodo, url, dados):
        return getattr(self.client, metodo)(url, data=json.dumps(dados), content_type='application/json')

    def test_fluxo_e_erros(self):
        self.assertEqual(self.client.get('/').status_code, 200)
        self.assertEqual(len(self.client.get('/api/times/').json()['times']), 1)
        self.assertEqual(self.client.get(f'/api/times/{self.time.id}/').status_code, 200)
        self.assertEqual(self.enviar('post', '/api/times/', {}).status_code, 400)
        self.assertEqual(self.enviar('post', '/api/times/', self.dados).status_code, 201)
        self.assertEqual(self.enviar('put', f'/api/times/{self.time.id}/', {'ano': 'inválido'}).status_code, 400)
        self.assertEqual(self.enviar('put', f'/api/times/{self.time.id}/', {'favorito': True}).json()['favorito'], True)
        self.assertEqual(self.client.delete(f'/api/times/{self.time.id}/').status_code, 204)
        for metodo in ('get', 'put', 'delete'):
            resposta = getattr(self.client, metodo)(f'/api/times/{self.time.id}/')
            self.assertEqual(resposta.status_code, 404)
            self.assertIn('erro', resposta.json())
