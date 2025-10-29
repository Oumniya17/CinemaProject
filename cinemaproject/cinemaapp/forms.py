from django import forms
from .models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = 'all_fields'
        labels = {
            'title': 'Title of the movie',
            'synopsis': 'Short plot summary',
            'genre': 'Movie genre',
            'director': 'Director’s full name',
            'release_year': 'Year of release',
            'duration': 'Duration (in minutes)',
            'release_date': 'Release date',
            'announcement_date': 'Announcement date',
            'has_subtitles': 'Has subtitles',
            'subtitles_language': 'Subtitles language',
            'imdb': 'IMDB URL',
            'rating': 'Average rating (0-10)',
        }
        widgets = {
# Text inputs y calendarios
            'synopsis': forms.Textarea(attrs={'rows': 3}),
            'release_date': forms.DateInput(attrs={'type': 'date'}),
            'announcement_date': forms.DateInput(attrs={'type': 'date'}),
        }
        error_messages = {
            'title': {
                'required': "The title of the movie is required",
                'max_length': "The title of the movie must not be more than 100 characters long",
            },
            'genre': {
                'required': "The genre of the movie is required",
            },
            'release_date': {
                'required': "The release date is required",
            },
        }

 # Validacion personalizada: announcement_date < release_date
    def clean(self):
        cleaned_data = super().clean()
        ann_date = cleaned_data.get('announcement_date')
        rel_date = cleaned_data.get('release_date')

        if ann_date and rel_date and ann_date >= rel_date:
            self.add_error('announcement_date', "The announcement date must be before the release date")

# Validacion condicional: idioma obligatorio si hay subtitulos
        has_sub = cleaned_data.get('has_subtitles')
        lang = cleaned_data.get('subtitles_language')
        if has_sub and not lang:
            self.add_error('subtitles_language', "Please specify a language")

        return cleaned_data
