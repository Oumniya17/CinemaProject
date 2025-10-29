from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Movie(models.Model):
    title = models.CharField("title of the movie", max_length=100)
    synopsis = models.TextField("short plot summary", max_length=1000)
    genre = models.CharField("Movie genre", max_length=20)
    director = models.CharField("Director's full name", max_length=100)
    release_year = models.IntegerField("Year of release", validators=[MinValueValidator(1900, message= "The year of release must not be earlier than 1900")])
    duration = models.IntegerField("Duration (in minutes)", validators=[MinValueValidator(1, message="The duration must be between 1 and 500 minutes"), MaxValueValidator(500, message="The duration must be between 1 and 500 minutes")])
    release_date = models.DateField("Release date")
    annoucement_date = models.DateField("Announcement date")
    has_subtitles = models.BooleanField("Has subtitles")
    subtitles_language = models.CharField("Subtitles language", max_length= 50, blank=True)
    imdb = models.URLField("IMDB URL", blank=True)
    rating = models.DecimalField("Average rating (0-10)", max_digits=3, decimal_places=1, null=True, blank=True, validators=[MinValueValidator(0.0, message="The average rating must be between 0,0 and 10,0"), MaxValueValidator(10.0, message="The average rating must be between 0,0 and 10,0")])

    def __str__(self):
        return self.title
    