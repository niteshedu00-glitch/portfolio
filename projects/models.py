from django.db import models
from django.urls import reverse


class Technology(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = "Technologies"

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, help_text="Used in the URL, e.g. 'my-cool-app'")
    summary = models.CharField(max_length=300, help_text="Short description shown on the projects list page")
    description = models.TextField(help_text="Full write-up shown on the project detail page")
    technologies = models.ManyToManyField(Technology, blank=True, related_name='projects')

    thumbnail = models.ImageField(upload_to='projects/thumbnails/', blank=True, null=True)

    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)

    is_featured = models.BooleanField(default=False, help_text="Featured projects are highlighted on the home page")
    order = models.PositiveSmallIntegerField(default=0, help_text="Lower numbers show first")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('projects:project_detail', kwargs={'slug': self.slug})
