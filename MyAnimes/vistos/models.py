from django.db import models
from django.core.files.base import ContentFile
import requests

# Create your models here.
class Entrada(models.Model):
    title = models.CharField(max_length=100)  

    mal_url = models.URLField(blank=True, null=True)  
    image_url = models.URLField(blank=True, null=True) 
    # Decirle a Django que cuando se suba una imagen se guarde en media/portadas/.
    image = models.ImageField(upload_to='portadas/', blank=True, null=True) 

    score = models.FloatField(null=True, blank=True) 
    studio = models.CharField(max_length=100, blank=True) 
    episodes = models.IntegerField(null=True, blank=True) 
    genres = models.CharField(max_length=200, blank=True)
    date_release = models.DateField(null=True, blank=True)  
    resume = models.TextField(blank=True)
    review = models.TextField(blank=True) 
    date_modification = models.DateTimeField(auto_now=True) 
    materials = [
        ('Gold', 'gold'),
        ('Silver', 'silver'),
        ('Bronze', 'bronze'),
        ('Normal', 'Normal'),
    ]
    recommends = models.CharField(
        max_length=20,
        choices=materials,
        default='Normal',
    )

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs): # Este método se ejecuta cada vez que guardas el objeto.
        # Si hay un URL y no hay imagen guardada, descargamos la imagen
        if self.image_url and not self.image:
            try:
                response = requests.get(self.image_url) # Hace una petición HTTP a la URL.
                if response.status_code == 200:
                    file_name = self.image_url.split('/')[-1] # Tomamos el nombre del archivo de la URL (ej: 12345.jpg)
                    self.image.save(file_name, ContentFile(response.content), save=False) # guarda físicamente el archivo aquí
                    '''
                    response.content: Son los bytes de la imagen descargada.
                    ContentFile: Convierte esos bytes en un archivo que Django puede guardar.
                    '''
            except Exception as e:
                print("Error descargando la imagen:", e)
        super().save(*args, **kwargs) # guarda el modelo en la base de datos

    @property
    def image_url_real(self):
        if self.image:            # Si hay un archivo subido
            return self.image.url
        if self.image_url:        # Si hay una URL en la DB
            return self.image_url
        return "/static/img/image_empty.jpg"  # fallback
    
    @property
    def score_class(self):
        # creo una entrada que indica la clase de un css dependiendo el número
        if self.score >= 9:
            return "score1"
        elif self.score >= 8:
            return "score2"
        elif self.score >= 7:
            return "score3"
        return "score4"