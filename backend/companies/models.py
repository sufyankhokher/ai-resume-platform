from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Company(models.Model):

    class Industry(models.TextChoices):
        SOFTWARE = "Software", "Software"
        FINANCE = "Finance", "Finance"
        HEALTHCARE = "Healthcare", "Healthcare"
        EDUCATION = "Education", "Education"
        ECOMMERCE = "E-commerce", "E-commerce"
        OTHER = "Other", "Other"

    class CompanySize(models.TextChoices):
        STARTUP = "1-10", "1-10 Employees"
        SMALL = "11-50", "11-50 Employees"
        MEDIUM = "51-200", "51-200 Employees"
        LARGE = "201-1000", "201-1000 Employees"
        ENTERPRISE = "1000+", "1000+ Employees"

    owner = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="company",
    )

    name = models.CharField(
        max_length=255,
        unique=True,
    )

    slug = models.SlugField(
        unique=True,
        blank=True,
    )

    website = models.URLField(
        blank=True,
    )

    industry = models.CharField(
        max_length=50,
        choices=Industry.choices,
    )

    company_size = models.CharField(
        max_length=20,
        choices=CompanySize.choices,
    )

    description = models.TextField(
        blank=True,
    )

    location = models.CharField(
        max_length=255,
        blank=True,
    )

    logo = models.ImageField(
        upload_to="company_logos/",
        blank=True,
        null=True,
    )

    is_verified = models.BooleanField(
        default=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1

            while Company.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
