"""
RAG Implementation for Smart AI Shopping Assistant
Advanced Retrieval-Augmented Generation system using vector embeddings
and semantic similarity for personalized health recommendations
"""

import ollama
import numpy as np
from context_data import PRODUCTS, CUSTOMERS, HEALTH_RECOMMENDATIONS

class RAGSystem:
    # RAG INITIALIZATION - Setup embedding and language models
    def __init__(self):
        """Initialize RAG system with state-of-the-art embedding and language models"""
        # Using Hugging Face models via Ollama for optimal performance
        self.embedding_model = "hf.co/CompendiumLabs/bge-base-en-v1.5-gguf"
        self.language_model = "hf.co/bartowski/Llama-3.2-1B-instruct-GGUF"
        
        # Vector database for semantic search - stores (text_chunk, embedding) pairs
        self.vector_db = []
        
        # Build comprehensive knowledge base from structured data
        self.build_knowledge_base()
        
        print("🤖 RAG System initialized with vector database")
    
    # KNOWLEDGE BASE CONSTRUCTION - Convert data to searchable chunks
    def build_knowledge_base(self):
        """Build comprehensive vector database from structured customer and product data"""
        print("📚 Building knowledge base with semantic embeddings...")
        
        # Process customer profiles into searchable text chunks
        for customer_name, customer_data in CUSTOMERS.items():
            customer_text = f"""
            Customer Profile: {customer_data['name']}
            Age: {customer_data['age']}
            Health Conditions: {', '.join(customer_data['health_conditions'])}
            Allergies: {', '.join(customer_data['allergies'])}
            Dietary Preferences: {', '.join(customer_data['dietary_preferences'])}
            Fitness Goals: {', '.join(customer_data['fitness_goals'])}
            Budget Range: {customer_data['budget_range']}
            Frequently Bought Items: {', '.join(customer_data['purchase_history']['frequently_bought'])}
            Avoided Items: {', '.join(customer_data['purchase_history']['avoided_items'])}
            Meal Preferences: {customer_data['preferences']['snack_preferences']}, {customer_data['preferences']['cooking_style']}
            """
            self.add_chunk_to_database(customer_text.strip())
        
        # Process product catalog into searchable text chunks
        for product_name, product_data in PRODUCTS.items():
            product_text = f"""
            Product: {product_data['name']}
            Category: {product_data['category']}
            Price: ${product_data['price']}
            Calories: {product_data['nutrition'].get('calories_per_100g', 'N/A')}
            Sugar Content: {product_data['nutrition'].get('sugar_content', 'N/A')}
            Health Benefits: {', '.join(product_data.get('health_benefits', []))}
            Suitable For: {', '.join(product_data.get('suitable_for', []))}
            Alternatives: {', '.join(product_data.get('alternatives', []))}
            Best Time: {', '.join(product_data.get('best_time_to_eat', product_data.get('best_time_to_drink', [])))}
            """
            self.add_chunk_to_database(product_text.strip())
        
        # Process health guidelines into searchable text chunks
        for condition, recommendations in HEALTH_RECOMMENDATIONS.items():
            health_text = f"""
            Health Condition: {condition}
            Recommended Foods: {', '.join(recommendations['recommended_foods'])}
            Foods to Avoid: {', '.join(recommendations['foods_to_avoid'])}
            Key Nutrients: {', '.join(recommendations['key_nutrients'])}
            Meal Timing: {recommendations['meal_timing']}
            Focus Area: {recommendations.get('glycemic_focus', recommendations.get('performance_focus', recommendations.get('cardiovascular_focus', 'general_health')))}
            """
            self.add_chunk_to_database(health_text.strip())
        
        print(f"✅ Knowledge base built with {len(self.vector_db)} semantic chunks")
    
    # EMBEDDING GENERATION - Create vector representations
    def add_chunk_to_database(self, chunk):
        """Generate embeddings and store text chunks in vector database"""
        try:
            # Generate high-dimensional embedding using BGE model
            embedding_response = ollama.embed(model=self.embedding_model, input=chunk)
            embedding = embedding_response["embeddings"][0]
            
            # Store text-embedding pair in vector database
            self.vector_db.append((chunk, embedding))
            
        except Exception as e:
            print(f"Error generating embedding: {e}")
    
    # SIMILARITY CALCULATION - Measure semantic similarity
    def cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity between two vectors"""
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        
        dot_product = np.dot(vec1, vec2)
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        
        if norm1 == 0 or norm2 == 0:
            return 0
        
        return dot_product / (norm1 * norm2)
    
    # CONTEXT RETRIEVAL - Find most relevant information
    def retrieve_relevant_context(self, query, top_k=3):
        """Perform semantic similarity search to retrieve most relevant context"""
        if not self.vector_db:
            return []
        
        try:
            # Generate query embedding for semantic search
            query_embedding_response = ollama.embed(model=self.embedding_model, input=query)
            query_embedding = query_embedding_response["embeddings"][0]
            
            # Calculate cosine similarity with all knowledge base chunks
            similarities = []
            for chunk, chunk_embedding in self.vector_db:
                similarity = self.cosine_similarity(query_embedding, chunk_embedding)
                similarities.append((chunk, similarity))
            
            # Rank by semantic similarity and return top-k most relevant
            similarities.sort(key=lambda x: x[1], reverse=True)
            return [chunk for chunk, _ in similarities[:top_k]]
            
        except Exception as e:
            print(f"Error in semantic retrieval: {e}")
            return []
    
    # RESPONSE GENERATION - Create personalized recommendations
    def generate_response(self, query, context_chunks):
        """Generate contextually-aware response using retrieved knowledge and LLM"""
        # Aggregate retrieved context for prompt augmentation
        context = "\n\n".join(context_chunks)
        
        # Construct RAG prompt with retrieved context and specific instructions
        prompt = f"""
You are an intelligent health and shopping assistant with access to comprehensive customer and product data.

RETRIEVED CONTEXT:
{context}

USER QUERY: {query}

INSTRUCTIONS:
- Provide personalized recommendations based on the retrieved context
- Consider health conditions, dietary preferences, and purchase history
- Give brief, actionable advice (1-2 sentences maximum)
- If a product is unsuitable, suggest healthier alternatives
- Use appropriate emojis for clarity and engagement
- Focus on health benefits or concerns specific to the customer

RESPONSE:"""

        try:
            # Generate contextually-informed response using Llama model
            response = ollama.generate(
                model=self.language_model,
                prompt=prompt,
                options={
                    "temperature": 0.7,
                    "max_tokens": 150
                }
            )
            
            return response['response'].strip()
            
        except Exception as e:
            print(f"Error in response generation: {e}")
            return "Unable to generate personalized recommendation at this time."
    
    # MAIN RAG PIPELINE - Complete recommendation process
    def get_recommendation(self, product_name, customer_name):
        """
        Main RAG pipeline: Retrieve relevant context and generate personalized recommendations
        
        Args:
            product_name (str): Detected product name
            customer_name (str): Authenticated customer name
            
        Returns:
            str: Personalized health-aware recommendation
        """
        # Construct semantic query combining product and customer context
        query = f"Product: {product_name}, Customer: {customer_name}, health recommendation, dietary advice"
        
        # Retrieve semantically relevant context from knowledge base
        relevant_chunks = self.retrieve_relevant_context(query, top_k=3)
        
        if not relevant_chunks:
            return f"📦 {product_name.title()} detected - no specific recommendation available"
        
        # Generate personalized recommendation using retrieved context
        recommendation = self.generate_response(query, relevant_chunks)
        
        return recommendation

# TESTING FUNCTIONALITY - Validate RAG system performance
def test_rag_system():
    """Test the RAG system"""
    print("🧪 Testing RAG System")
    print("=" * 40)
    
    rag = RAGSystem()
    
    # Test recommendations
    test_cases = [
        ("apple", "anand"),
        ("donut", "anand"),
        ("banana", "priya"),
        ("cup", "john")
    ]
    
    for product, customer in test_cases:
        print(f"\n🔍 Query: {product} for {customer}")
        recommendation = rag.get_recommendation(product, customer)
        print(f"🤖 Recommendation: {recommendation}")
        print("-" * 50)

if __name__ == "__main__":
    test_rag_system()