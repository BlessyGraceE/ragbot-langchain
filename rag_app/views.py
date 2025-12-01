from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import ClientProfile, DietaryGuidelines, DietaryRecommendation
from .forms import ClientProfileForm, DietaryGuidelinesForm


def home(request):
    """Home page with overview"""
    clients = ClientProfile.objects.all()
    guidelines = DietaryGuidelines.objects.all()
    recommendations = DietaryRecommendation.objects.all()
    
    context = {
        'total_clients': clients.count(),
        'total_guidelines': guidelines.count(),
        'total_recommendations': recommendations.count(),
        'recent_clients': clients[:5],
        'recent_recommendations': recommendations[:5],
    }
    
    return render(request, 'rag_app/home.html', context)


def client_list(request):
    """List all clients"""
    clients = ClientProfile.objects.all()
    return render(request, 'rag_app/client_list.html', {'clients': clients})


def client_create(request):
    """Create a new client profile"""
    if request.method == 'POST':
        form = ClientProfileForm(request.POST)
        if form.is_valid():
            client = form.save()
            messages.success(request, f'Client "{client.name}" created successfully!')
            return redirect('client_detail', pk=client.pk)
    else:
        form = ClientProfileForm()
    
    return render(request, 'rag_app/client_form.html', {'form': form, 'title': 'Create Client'})


def client_detail(request, pk):
    """View client details and recommendations"""
    client = get_object_or_404(ClientProfile, pk=pk)
    recommendations = DietaryRecommendation.objects.filter(client=client).order_by('-created_at')
    
    context = {
        'client': client,
        'recommendations': recommendations,
    }
    
    return render(request, 'rag_app/client_detail.html', context)


def client_update(request, pk):
    """Update client profile"""
    client = get_object_or_404(ClientProfile, pk=pk)
    
    if request.method == 'POST':
        form = ClientProfileForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            messages.success(request, f'Client "{client.name}" updated successfully!')
            return redirect('client_detail', pk=client.pk)
    else:
        form = ClientProfileForm(instance=client)
    
    return render(request, 'rag_app/client_form.html', {'form': form, 'client': client, 'title': 'Update Client'})


def client_delete(request, pk):
    """Delete a client"""
    client = get_object_or_404(ClientProfile, pk=pk)
    
    if request.method == 'POST':
        client_name = client.name
        client.delete()
        messages.success(request, f'Client "{client_name}" deleted successfully!')
        return redirect('client_list')
    
    return render(request, 'rag_app/client_confirm_delete.html', {'client': client})


def generate_recommendations(request, pk):
    """Generate dietary recommendations for a client"""
    client = get_object_or_404(ClientProfile, pk=pk)
    
    try:
        from .rag_service import DietaryRAGService
        rag_service = DietaryRAGService()
        result = rag_service.generate_recommendations(client)
        
        if result['success']:
            recommendation = DietaryRecommendation.objects.create(
                client=client,
                recommendations=result['recommendations'],
                action_items=str(result['action_items'])
            )
            messages.success(request, 'Recommendations generated successfully!')
            return redirect('recommendation_detail', pk=recommendation.pk)
        else:
            messages.error(request, f'Error generating recommendations: {result["error"]}')
            return redirect('client_detail', pk=client.pk)
    
    except Exception as e:
        messages.error(request, f'Error: {str(e)}')
        return redirect('client_detail', pk=client.pk)


def recommendation_detail(request, pk):
    """View recommendation details"""
    recommendation = get_object_or_404(DietaryRecommendation, pk=pk)
    
    context = {
        'recommendation': recommendation,
        'client': recommendation.client,
    }
    
    return render(request, 'rag_app/recommendation_detail.html', context)


def guidelines_list(request):
    """List all dietary guidelines"""
    guidelines = DietaryGuidelines.objects.all()
    
    return render(request, 'rag_app/guidelines_list.html', {'guidelines': guidelines})


def guideline_create(request):
    """Add new dietary guidelines"""
    if request.method == 'POST':
        form = DietaryGuidelinesForm(request.POST, request.FILES)
        if form.is_valid():
            guideline = form.save()
            
            # Process PDF if uploaded
            if guideline.pdf_file:
                try:
                    from .rag_service import DietaryRAGService
                    rag_service = DietaryRAGService()
                    success = rag_service.process_guideline_pdf(guideline)
                    
                    if success:
                        messages.success(
                            request, 
                            f'Guideline "{guideline.title}" added and processed successfully! '
                            f'PDF has been embedded in ChromaDB for semantic search.'
                        )
                    else:
                        messages.warning(
                            request,
                            f'Guideline "{guideline.title}" added, but PDF processing failed. '
                            f'You may need to reprocess it later.'
                        )
                except Exception as e:
                    messages.warning(
                        request,
                        f'Guideline "{guideline.title}" added, but PDF processing error: {str(e)}'
                    )
            else:
                messages.success(request, f'Guideline "{guideline.title}" added successfully!')
            
            return redirect('guidelines_list')
    else:
        form = DietaryGuidelinesForm()
    
    return render(request, 'rag_app/guideline_form.html', {'form': form})


def guideline_detail(request, pk):
    """View guideline details"""
    guideline = get_object_or_404(DietaryGuidelines, pk=pk)
    
    return render(request, 'rag_app/guideline_detail.html', {'guideline': guideline})


def guideline_delete(request, pk):
    """Delete a guideline"""
    guideline = get_object_or_404(DietaryGuidelines, pk=pk)
    
    if request.method == 'POST':
        title = guideline.title
        # Delete ChromaDB collection if it exists
        if guideline.chroma_collection_id:
            try:
                from .rag_service import DietaryRAGService
                rag_service = DietaryRAGService()
                rag_service.chroma_service.delete_collection(guideline.chroma_collection_id)
            except Exception:
                pass  # Continue with deletion even if ChromaDB deletion fails
        
        guideline.delete()
        messages.success(request, f'Guideline "{title}" deleted successfully!')
        return redirect('guidelines_list')
    
    return render(request, 'rag_app/guideline_confirm_delete.html', {'guideline': guideline})


def reprocess_guideline(request, pk):
    """Reprocess a guideline's PDF file"""
    guideline = get_object_or_404(DietaryGuidelines, pk=pk)
    
    if not guideline.pdf_file:
        messages.error(request, 'No PDF file found for this guideline.')
        return redirect('guideline_detail', pk=pk)
    
    try:
        from .rag_service import DietaryRAGService
        rag_service = DietaryRAGService()
        
        # Delete old collection if exists
        if guideline.chroma_collection_id:
            rag_service.chroma_service.delete_collection(guideline.chroma_collection_id)
        
        # Process PDF
        success = rag_service.process_guideline_pdf(guideline)
        
        if success:
            messages.success(request, f'PDF for "{guideline.title}" reprocessed successfully!')
        else:
            messages.error(request, f'Failed to process PDF for "{guideline.title}".')
    except Exception as e:
        messages.error(request, f'Error processing PDF: {str(e)}')
    
    return redirect('guideline_detail', pk=pk)
