from django.db import models
from wagtail.models import Page, Orderable
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.fields import RichTextField
from modelcluster.fields import ParentalKey
from wagtail.images import get_image_model_string
from wagtail.models import Page, TranslatableMixin
from wagtail.snippets.models import register_snippet
from wagtail.admin.panels import FieldPanel

@register_snippet
class SocialLink(models.Model):
    name = models.CharField(max_length=50)
    url = models.URLField()

    panels = [
        FieldPanel("name"),
        FieldPanel("url"),
    ]

    def __str__(self):
        return self.name


@register_snippet
class FooterLink(TranslatableMixin, models.Model):
    label = models.CharField(max_length=80)
    url = models.URLField()

    panels = [
        FieldPanel("label"),
        FieldPanel("url"),
    ]



class LandingPage(Page):
    hero_title = models.CharField(max_length=120)
    hero_subtitle = models.TextField(blank=True)
    hero_image = models.ForeignKey(
        get_image_model_string(), null=True, blank=True,
        on_delete=models.SET_NULL, related_name="+"
    )
    cta_label = models.CharField(max_length=40, blank=True)
    cta_url = models.URLField(blank=True)

    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel("hero_title"),
            FieldPanel("hero_subtitle"),
            FieldPanel("hero_image"),
            FieldPanel("cta_label"),
            FieldPanel("cta_url"),
        ], heading="Hero"),
        InlinePanel("features", label="Features"),
    ]


class LandingFeature(Orderable):
    page = ParentalKey(LandingPage, on_delete=models.CASCADE, related_name="features")
    title = models.CharField(max_length=80)
    description = models.TextField(blank=True)

    panels = [
        FieldPanel("title"),
        FieldPanel("description"),
    ]


class HomePage(Page):
    """
    最基本的 Wagtail 首頁模型。
    可以在後台新增內容、設定標題、副標題與內文。
    """

    intro = models.CharField(max_length=250, blank=True, help_text="首頁的簡短介紹文字")
    body = RichTextField(blank=True, help_text="首頁主要內文，可含 HTML 或圖片等內容")

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
    ]

    class Meta:
        verbose_name = "首頁 (Home Page)"
        verbose_name_plural = "首頁"

    def __str__(self):
        return self.title