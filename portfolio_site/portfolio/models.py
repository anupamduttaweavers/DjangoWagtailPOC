from django.db import models
from wagtail.models import page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel

class ProjectsIndexPage(Page):
    intro = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
    ]
# Create your models here.
