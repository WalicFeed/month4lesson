from django.db import models

class Fighter(models.Model):
    title = models.CharField(max_length=100, verbose_name="Name of your fighter")
    photo = models.ImageField(upload_to = 'fighters/', verbose_name="Photo of your fighter")
    KINGDOM = (
        ('Earth realm', 'Earth realm'),
        ('Nether realm', 'Nether realm'),
        ('Outworld', 'Outworld'),
        ('Edenia', 'Edenia'),
        ('Chaos realm', 'Chaos realm')
    )
    kingdom = models.CharField(max_length=100, choices=KINGDOM, verbose_name="Kingdom of your fighter")
    description = models.TextField(verbose_name="Description of your fighter")
    weapon = models.CharField(max_length=100, verbose_name="Weapon of your fighter", default="Kunai")
    fatality = models.URLField(verbose_name="Fatality video link", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created at", null=True)
    views = models.PositiveIntegerField(default=0, null=True)

    class Meta:
        verbose_name = "Fighter"
        verbose_name_plural = "MK Fighters"
    def __str__(self):
        return self.title
    
class FactsMk(models.Model):
    facts = models.CharField(max_length=200, verbose_name="Facts about Mortal Kombat")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.facts,self.created_at
