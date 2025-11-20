from django.db import models
from django.conf import settings
from django.utils import timezone

class Quote(models.Model):
    text = models.TextField()
    author = models.CharField(max_length=255)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="quotes")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return {self.author}

class RandomQuoteSelection(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="random_selections")
    quote = models.ForeignKey(Quote, on_delete=models.CASCADE)
    date = models.DateField()

    class Meta:
        unique_together = ("user", "date")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.user.username} {self.date} {self.quote.id}"
