from django.core.management.base import BaseCommand

from alunos.models import Aluno, Nota


class Command(BaseCommand):
    help = "Cria alunos e notas iniciais no MySQL"

    def handle(self, *args, **options):
        if Aluno.objects.exists():
            self.stdout.write("Dados ja existem.")
            return

        joao = Aluno.objects.create(nome="Joao Silva", idade=17, matricula="2026001")
        Nota.objects.create(aluno=joao, valor=8.5, descricao="Prova 1")

        maria = Aluno.objects.create(nome="Maria Souza", idade=16, matricula="2026002")
        Nota.objects.create(aluno=maria, valor=9.0, descricao="Trabalho")

        self.stdout.write(self.style.SUCCESS("Dados iniciais criados."))
