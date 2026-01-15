from django.db import models
from django.contrib.auth import get_user_model

def default_montadora():
    # funcao get_or_create retorna uma tupla (objeto, criado)
    montadora, status = Montadora.objects.get_or_create(nome='Padrão')
    return montadora

class Chassi(models.Model):
    numero = models.CharField(verbose_name='Chassi', max_length=16, unique=True, help_text="Número único do chassi do carro.")

    class Meta:
        verbose_name = 'Chassi'
        verbose_name_plural = 'Chassis'

    def __str__(self):
        return self.numero

class Montadora(models.Model):
    nome = models.CharField(verbose_name='Montadora', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Montadora'
        verbose_name_plural = 'Montadoras'

    def __str__(self):
        return self.nome

class Carro(models.Model):
    # Relacionamento one-to-many
    fabricante = models.ForeignKey(Montadora, on_delete=models.SET(default_montadora), verbose_name='Fabricante')
    modelo = models.CharField(verbose_name='Modelo', max_length=50)
    ano = models.PositiveIntegerField(verbose_name='Ano')
    preco = models.DecimalField(verbose_name='Preço', max_digits=8, decimal_places=2)
    # Relacionamento one-to-one
    chassi = models.OneToOneField(Chassi, on_delete=models.CASCADE, verbose_name='Chassi')
    # Relacionamento many-to-many
    motoristas = models.ManyToManyField(get_user_model(), verbose_name='Motoristas')

    class Meta:
        verbose_name = 'Carro'
        verbose_name_plural = 'Carros'

    def __str__(self):
        return f'{self.fabricante} {self.modelo} ({self.ano})'