from django.db import models


class ClientProfile(models.Model):
    """Store client health and dietary information"""
    name = models.CharField(max_length=255)
    age = models.IntegerField()
    health_conditions = models.TextField(blank=True, help_text="e.g., diabetes, hypertension")
    allergies = models.TextField(blank=True, help_text="e.g., peanuts, gluten")
    fitness_goals = models.TextField(blank=True, help_text="e.g., weight loss, muscle gain")
    current_diet = models.TextField(blank=True, help_text="Current eating habits")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class DietaryGuidelines(models.Model):
    """Store dietary guidelines/documents uploaded by nutritionists"""
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True, help_text="Optional: Manual text content")
    pdf_file = models.FileField(upload_to='guidelines/', blank=True, null=True, help_text="Upload PDF file")
    category = models.CharField(max_length=100, default="General", help_text="e.g., Diabetes, Weight Loss, Sports")
    is_processed = models.BooleanField(default=False, help_text="Whether PDF has been processed and embedded")
    chroma_collection_id = models.CharField(max_length=255, blank=True, help_text="ChromaDB collection ID for this guideline")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class DietaryRecommendation(models.Model):
    """Store generated dietary recommendations"""
    client = models.ForeignKey(ClientProfile, on_delete=models.CASCADE)
    recommendations = models.TextField()
    action_items = models.TextField()  # Structured actionable items
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Recommendations for {self.client.name}"

    class Meta:
        ordering = ['-created_at']

