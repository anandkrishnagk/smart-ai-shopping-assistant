#!/usr/bin/env python3
"""
Demo script for Smart AI Shopping Assistant
Showcases RAG system capabilities without camera
"""

from rag_implementation import RAGSystem
import time

def print_header(title):
    """Print formatted header"""
    print("\n" + "="*50)
    print(f"🎯 {title}")
    print("="*50)

def demo_rag_system():
    """Demonstrate RAG system capabilities"""
    print_header("Smart AI Shopping Assistant Demo")
    
    print("🚀 Initializing RAG System...")
    rag = RAGSystem()
    
    print_header("Customer Profiles")
    customers = ["anand", "priya"]
    for customer in customers:
        print(f"👤 Customer: {customer.title()}")
        time.sleep(0.5)
    
    print_header("Product Recommendations Demo")
    
    # Demo scenarios
    scenarios = [
        ("apple", "anand", "🍎 Healthy choice for diabetic customer"),
        ("donut", "anand", "🍩 Unhealthy option - should suggest alternatives"),
        ("banana", "priya", "🍌 Great for fitness enthusiast"),
        ("protein_bar", "priya", "💪 Perfect for muscle building goals"),
    ]
    
    for product, customer, description in scenarios:
        print(f"\n📦 Scenario: {description}")
        print(f"   Product: {product.title()}")
        print(f"   Customer: {customer.title()}")
        print("   Processing...")
        
        # Get recommendation
        recommendation = rag.get_recommendation(product, customer)
        print(f"   🤖 AI Recommendation: {recommendation}")
        print("-" * 50)
        time.sleep(1)
    
    print_header("System Capabilities Summary")
    print("✅ Face Recognition - Identifies customers securely")
    print("✅ Object Detection - Recognizes products in real-time")
    print("✅ RAG System - Provides personalized recommendations")
    print("✅ Health Awareness - Considers medical conditions")
    print("✅ Privacy First - All processing done locally")
    
    print("\n🎉 Demo completed! Run 'python ai_system.py' for full camera experience.")

if __name__ == "__main__":
    demo_rag_system()