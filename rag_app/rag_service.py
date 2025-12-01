"""
Dietary RAG Service using LangChain and Gemini
Analyzes client profiles against dietary guidelines and provides actionable recommendations
"""
import json
import os
from django.conf import settings
from .models import DietaryGuidelines, DietaryRecommendation, ClientProfile
from .chroma_service import ChromaService


class DietaryRAGService:
    """Service for generating personalized dietary recommendations"""
    
    def __init__(self):
        # Lazy imports to avoid errors if packages aren't installed
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
        except ImportError as e:
            raise ImportError(
                "Required packages not installed. Please install: "
                "langchain-google-genai, langchain, langchain-community"
            ) from e
        
        # Use model name from settings (defaults to gemini-2.0-flash-exp)
        # Available models: 'gemini-2.0-flash-exp', 'gemini-1.5-flash', 'gemini-1.5-pro'
        # Note: gemini-pro and gemini-1.5-pro have been retired
        model_name = getattr(settings, 'GEMINI_MODEL_NAME', 'gemini-2.0-flash-exp')
        self.llm = ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=settings.GEMINI_API_KEY,
            temperature=0.7
        )
        
        # Initialize ChromaDB service for semantic retrieval
        self.chroma_service = ChromaService()
        
        self.tools = self._setup_tools()
    
    def _setup_tools(self):
        """Setup helper functions for dietary analysis"""
        # Store tool functions for use in recommendations
        return {
            'fetch_guidelines': self._fetch_guidelines,
            'analyze_diet_quality': self._analyze_diet_quality,
            'generate_meal_suggestions': self._generate_meal_suggestions,
            'create_action_plan': self._create_action_plan,
        }
    
    def process_guideline_pdf(self, guideline: DietaryGuidelines) -> bool:
        """
        Process a guideline's PDF file: extract, chunk, embed, and store in ChromaDB
        
        Args:
            guideline: DietaryGuidelines instance with a PDF file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            from .pdf_processor import PDFProcessor
            
            if not guideline.pdf_file:
                return False
            
            # Get PDF path
            pdf_path = guideline.pdf_file.path
            
            # Process PDF
            processor = PDFProcessor()
            chunks = processor.process_pdf(pdf_path)
            
            if not chunks:
                return False
            
            # Create unique collection name for this guideline
            collection_id = f"guideline_{guideline.id}_{guideline.title.lower().replace(' ', '_')}"
            # Clean collection name (ChromaDB has naming restrictions)
            collection_id = ''.join(c if c.isalnum() or c in ('_', '-') else '_' for c in collection_id)
            
            # Prepare metadatas
            metadatas = [{
                'guideline_id': str(guideline.id),
                'title': guideline.title,
                'category': guideline.category,
                'chunk_index': str(i)
            } for i in range(len(chunks))]
            
            # Add to ChromaDB
            self.chroma_service.add_documents(
                collection_name=collection_id,
                documents=chunks,
                metadatas=metadatas
            )
            
            # Update guideline
            guideline.chroma_collection_id = collection_id
            guideline.is_processed = True
            guideline.save()
            
            return True
            
        except Exception as e:
            print(f"Error processing PDF: {str(e)}")
            return False
    
    def _fetch_guidelines(self, condition: str, client_profile: ClientProfile = None) -> str:
        """
        Fetch relevant dietary guidelines using ChromaDB semantic search.
        Falls back to database query if ChromaDB collections don't exist.
        
        Args:
            condition: Health condition to search for
            client_profile: Optional client profile for more context
        """
        # Build query text from condition and client profile
        query_text = condition
        if client_profile:
            # Add more context for better semantic search
            context_parts = [condition]
            if client_profile.health_conditions:
                context_parts.append(client_profile.health_conditions)
            if client_profile.fitness_goals:
                context_parts.append(client_profile.fitness_goals)
            query_text = " ".join(context_parts)
        
        # Try to retrieve from ChromaDB collections
        all_retrieved_chunks = []
        
        # Get all processed guidelines (those with ChromaDB collections)
        processed_guidelines = DietaryGuidelines.objects.filter(
            is_processed=True
        ).exclude(chroma_collection_id__isnull=True).exclude(chroma_collection_id='')
        
        for guideline in processed_guidelines:
            try:
                # Query the specific collection for this guideline
                results = self.chroma_service.query_collection(
                    collection_name=guideline.chroma_collection_id,
                    query_text=query_text,
                    n_results=2  # Get top 2 chunks from each guideline
                )
                
                if results and results.get('documents') and len(results['documents']) > 0:
                    # Add retrieved chunks with metadata
                    for doc in results['documents'][0]:
                        all_retrieved_chunks.append({
                            'text': doc,
                            'source': guideline.title,
                            'category': guideline.category
                        })
            except Exception as e:
                # If collection doesn't exist or query fails, skip
                continue
        
        # If we found chunks from ChromaDB, use them
        if all_retrieved_chunks:
            # Sort by relevance (you could use distance scores here)
            # For now, just take top chunks
            top_chunks = all_retrieved_chunks[:5]  # Top 5 chunks
            formatted_text = "\n\n".join([
                f"[Source: {chunk['source']} - {chunk['category']}]\n{chunk['text']}"
                for chunk in top_chunks
            ])
            return formatted_text
        
        # Fallback to database query for non-processed guidelines
        guidelines = DietaryGuidelines.objects.filter(
            category__icontains=condition
        ).exclude(content__isnull=True).exclude(content='')
        
        if guidelines.exists():
            # Get text content from database
            guideline_texts = []
            for guideline in guidelines[:3]:
                if guideline.content:
                    guideline_texts.append(
                        f"[Source: {guideline.title} - {guideline.category}]\n{guideline.content}"
                    )
            if guideline_texts:
                return "\n\n".join(guideline_texts)
        
        return "No specific guidelines found for this condition."
    
    def _analyze_diet_quality(self, diet_description: str) -> str:
        """Analyze the nutritional quality of a current diet."""
        prompt = f"""Analyze this diet from a nutritional perspective:
        
{diet_description}

Provide a brief assessment of nutritional balance, deficiencies, and improvements needed."""
        
        response = self.llm.invoke(prompt)
        return response.content if hasattr(response, 'content') else str(response)
    
    def _generate_meal_suggestions(self, condition: str, allergies: str) -> str:
        """Generate practical meal suggestions based on health conditions and allergies."""
        prompt = f"""Generate 5 simple, practical meal suggestions for someone with:
- Health condition: {condition if condition else 'No specific conditions'}
- Allergies: {allergies if allergies else 'No known allergies'}

Format as a numbered list with brief descriptions."""
        
        response = self.llm.invoke(prompt)
        return response.content if hasattr(response, 'content') else str(response)
    
    def _create_action_plan(self, recommendations: str) -> str:
        """Convert recommendations into structured, actionable items."""
        prompt = f"""Convert these dietary recommendations into a structured action plan:

{recommendations}

Format as JSON with the following structure:
{{
    "daily_actions": ["action1", "action2", ...],
    "weekly_goals": ["goal1", "goal2", ...],
    "foods_to_avoid": ["food1", "food2", ...],
    "foods_to_emphasize": ["food1", "food2", ...],
    "supplements_to_consider": ["supplement1", ...]
}}

Return ONLY the JSON, no other text."""
        
        response = self.llm.invoke(prompt)
        return response.content if hasattr(response, 'content') else str(response)
    
    def generate_recommendations(self, client: ClientProfile) -> dict:
        """Generate comprehensive dietary recommendations for a client"""
        
        try:
            # Fetch relevant guidelines using semantic search
            guidelines_text = ""
            if client.health_conditions:
                guidelines_text = self.tools['fetch_guidelines'](client.health_conditions, client)
            
            # Analyze current diet
            diet_analysis = ""
            if client.current_diet:
                diet_analysis = self.tools['analyze_diet_quality'](client.current_diet)
            
            # Generate meal suggestions
            meal_suggestions = self.tools['generate_meal_suggestions'](
                client.health_conditions or "",
                client.allergies or ""
            )
            
            # Build comprehensive prompt
            prompt = f"""You are a nutritionist AI. Analyze this client profile and provide personalized dietary recommendations:

CLIENT PROFILE:
- Name: {client.name}
- Age: {client.age}
- Health Conditions: {client.health_conditions or "None specified"}
- Allergies: {client.allergies or "None"}
- Fitness Goals: {client.fitness_goals or "None"}
- Current Diet: {client.current_diet or "Not specified"}

RELEVANT GUIDELINES:
{guidelines_text if guidelines_text else "No specific guidelines found."}

DIET ANALYSIS:
{diet_analysis if diet_analysis else "No current diet information provided."}

MEAL SUGGESTIONS:
{meal_suggestions}

Based on the above information, provide a comprehensive, personalized dietary recommendation that:
1. Takes into account their health conditions and allergies
2. Addresses their fitness goals
3. Provides specific, practical advice
4. Includes actionable steps they can take immediately

Format your response as a clear, well-structured recommendation."""

            # Get recommendations from LLM
            response = self.llm.invoke(prompt)
            result_text = response.content if hasattr(response, 'content') else str(response)
            
            # Create action plan from recommendations
            action_plan_json = self.tools['create_action_plan'](result_text)
            action_plan = self._extract_action_plan(action_plan_json)
            
            return {
                'success': True,
                'recommendations': result_text,
                'action_items': action_plan
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'recommendations': '',
                'action_items': {}
            }
    
    def _extract_action_plan(self, recommendations: str) -> dict:
        """Extract structured action plan from recommendations"""
        try:
            # Try to find JSON in the response
            start = recommendations.find('{')
            end = recommendations.rfind('}') + 1
            if start >= 0 and end > start:
                json_str = recommendations[start:end]
                return json.loads(json_str)
        except (json.JSONDecodeError, ValueError):
            pass
        
        # Fallback: create structured format
        return {
            'daily_actions': ['Follow the recommendations above'],
            'weekly_goals': ['Track dietary changes'],
            'foods_to_emphasize': ['Whole foods', 'Vegetables', 'Proteins'],
            'foods_to_avoid': ['Ultra-processed foods', 'Excess sugar']
        }
    
    def add_guideline(self, title: str, content: str, category: str):
        """Add new dietary guidelines to the system"""
        guideline = DietaryGuidelines.objects.create(
            title=title,
            content=content,
            category=category
        )
        return guideline
    
    def get_all_guidelines(self) -> list:
        """Get all available guidelines"""
        return DietaryGuidelines.objects.all()
