"""
Smart AI Shopping Assistant with Advanced Computer Vision and NLP
Integrates Face Recognition, YOLO Object Detection, and RAG-based Recommendations
for Personalized Health-Aware Shopping Experience
"""

import cv2
import face_recognition
import numpy as np
from ultralytics import YOLO
import os
from datetime import datetime
from context_data import (
    get_customer_context, 
    get_product_details, 
    get_health_recommendations,
    get_alternatives,
    ALTERNATIVES_DATABASE
)
from rag_implementation import RAGSystem

class SmartAISystem:
    # INITIALIZATION - Setup all AI components
    def __init__(self):
        """Initialize AI system with all components"""
        print("🚀 Starting Smart AI System...")
        
        # Load YOLO model (using better model for accuracy)
        print("📦 Loading YOLO model...")
        self.yolo_model = YOLO('yolov8s.pt')  # Small model - better accuracy than nano
        
        # Face recognition setup
        print("👤 Setting up face recognition...")
        self.known_faces = {}
        self.load_known_faces()
        
        # RAG system setup
        print("🤖 Setting up RAG system...")
        self.rag_system = RAGSystem()
        
        # LLM setup (Ollama) - now handled by RAG system
        self.llm_available = True
        
        # Current session
        self.current_customer = None
        self.detected_items = []
        
        # Detection stabilization
        self.detection_history = []
        self.stable_detections = []
        self.detection_stability_frames = 5  # Need 5 consistent frames
        
        print("✅ Smart AI System ready!")
    
    # FACE RECOGNITION - Load and encode face images
    def load_known_faces(self):
        """Load face images from known_faces folder"""
        known_faces_folder = "known_faces"
        if not os.path.exists(known_faces_folder):
            print("⚠️ known_faces folder not found - face recognition disabled")
            return
        
        for filename in os.listdir(known_faces_folder):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                # Get name from filename
                name = filename.split('.')[0].lower()
                
                # Load and encode face
                image_path = os.path.join(known_faces_folder, filename)
                try:
                    image = face_recognition.load_image_file(image_path)
                    encoding = face_recognition.face_encodings(image)[0]
                    self.known_faces[name] = encoding
                    print(f"👤 Loaded face: {name}")
                except Exception as e:
                    print(f"❌ Could not process {filename}: {e}")
    
    # FACE RECOGNITION - Compare face with known faces
    def recognize_face(self, frame):
        """Recognize face in frame"""
        if not self.known_faces:
            return None
        
        # Find faces in frame
        face_locations = face_recognition.face_locations(frame)
        if not face_locations:
            return None
        
        # Encode faces
        face_encodings = face_recognition.face_encodings(frame, face_locations)
        
        for face_encoding in face_encodings:
            # Compare with known faces
            matches = face_recognition.compare_faces(
                list(self.known_faces.values()), 
                face_encoding,
                tolerance=0.6
            )
            
            if True in matches:
                match_index = matches.index(True)
                name = list(self.known_faces.keys())[match_index]
                return name
        
        return None
    
    # OBJECT DETECTION - YOLO detection with optimization
    def detect_objects(self, frame):
        """Detect objects using YOLO with optimized settings"""
        # Resize frame for better detection (YOLO works better on certain sizes)
        height, width = frame.shape[:2]
        if width > 640:
            scale = 640 / width
            new_width = 640
            new_height = int(height * scale)
            detection_frame = cv2.resize(frame, (new_width, new_height))
        else:
            detection_frame = frame
            scale = 1.0
        
        # Run YOLO with optimized parameters
        results = self.yolo_model(
            detection_frame, 
            conf=0.25,      # Lower confidence threshold
            iou=0.45,       # IoU threshold for NMS
            verbose=False,
            imgsz=640       # Optimal image size
        )
        
        detections = []
        
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    # Get class name
                    class_id = int(box.cls[0])
                    class_name = self.yolo_model.names[class_id]
                    confidence = float(box.conf[0])
                    
                    # Only include detections above threshold
                    if confidence > 0.25:  # Lowered threshold
                        # Get bounding box and scale back if needed
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        
                        if scale != 1.0:
                            x1, y1, x2, y2 = int(x1/scale), int(y1/scale), int(x2/scale), int(y2/scale)
                        
                        detections.append({
                            'class': class_name,
                            'confidence': confidence,
                            'bbox': (x1, y1, x2, y2)
                        })
        
        return detections
    
    # DETECTION STABILITY - Smooth detection results
    def get_stable_detections(self, current_detections):
        """Get stable detections by tracking consistency across frames"""
        # Add current detections to history
        self.detection_history.append(current_detections)
        
        # Keep only recent history
        if len(self.detection_history) > self.detection_stability_frames:
            self.detection_history.pop(0)
        
        # Find objects that appear consistently
        stable_objects = {}
        
        # Count occurrences of each object class
        for frame_detections in self.detection_history:
            for detection in frame_detections:
                obj_class = detection['class']
                if obj_class in stable_objects:
                    stable_objects[obj_class] += 1
                else:
                    stable_objects[obj_class] = 1
        
        # Only keep objects that appear in most recent frames
        min_appearances = max(1, len(self.detection_history) - 2)
        stable_detections = []
        
        for detection in current_detections:
            obj_class = detection['class']
            if stable_objects.get(obj_class, 0) >= min_appearances:
                stable_detections.append(detection)
        
        return stable_detections
    
    # RAG CONTEXT - Prepare data for RAG system
    def create_rag_context(self, customer_name, product_name):
        """Create context for RAG system"""
        context = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'customer': None,
            'product': None,
            'recommendations': None,
            'alternatives': []
        }
        
        # Get customer context
        if customer_name:
            customer_data = get_customer_context(customer_name)
            if customer_data:
                context['customer'] = {
                    'name': customer_data['name'],
                    'health_conditions': customer_data['health_conditions'],
                    'allergies': customer_data['allergies'],
                    'dietary_preferences': customer_data['dietary_preferences'],
                    'purchase_history': customer_data['purchase_history'],
                    'budget_range': customer_data['budget_range']
                }
        
        # Get product context
        product_data = get_product_details(product_name)
        if product_data:
            context['product'] = {
                'name': product_data['name'],
                'category': product_data['category'],
                'price': product_data['price'],
                'nutrition': product_data['nutrition'],
                'health_benefits': product_data.get('health_benefits', []),
                'suitable_for': product_data.get('suitable_for', []),
                'alternatives': product_data.get('alternatives', [])
            }
            
            # Get alternatives
            context['alternatives'] = get_alternatives(product_name)
        
        # Get health-specific recommendations
        if customer_name and context['customer']:
            health_conditions = context['customer']['health_conditions']
            for condition in health_conditions:
                health_rec = get_health_recommendations(condition)
                if health_rec:
                    context['recommendations'] = health_rec
                    break
        
        return context
    
    # RAG system now handles all recommendations
        product = context.get('product', {})
        
        if not customer or not product:
            return f"📦 {product.get('name', 'Item')} detected - ${product.get('price', 0)}"
        
        # Check health conditions
        health_conditions = customer.get('health_conditions', [])
        product_name = product.get('name', '').lower()
        
        # Diabetes-specific recommendations
        if 'diabetes' in health_conditions:
            if any(word in product_name for word in ['donut', 'cake', 'candy', 'soda']):
                alternatives = context.get('alternatives', ['apple', 'nuts'])
                return f"❌ High sugar! Try {alternatives[0]} instead for better blood sugar control"
            elif any(word in product_name for word in ['apple', 'nuts', 'water']):
                return f"✅ Great choice! Perfect for managing blood sugar levels"
        
        # Fitness enthusiast recommendations
        if 'fitness_enthusiast' in health_conditions:
            if any(word in product_name for word in ['banana', 'yogurt', 'nuts']):
                return f"💪 Excellent! Great for your fitness goals and recovery"
            elif any(word in product_name for word in ['donut', 'cake']):
                return f"⚠️ High sugar - try banana or yogurt for better energy"
        
        # General recommendations
        price = product.get('price', 0)
        return f"📦 {product.get('name', 'Item')} - ${price} | Good choice for your preferences!"
    
    # USER INTERFACE - Draw camera interface
    def draw_interface(self, frame, customer_name, detections):
        """Draw user interface on frame"""
        height, width = frame.shape[:2]
        
        # Draw title
        cv2.putText(frame, "SMART AI SYSTEM", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 255), 3)
        
        # Draw customer info
        if customer_name:
            customer_data = get_customer_context(customer_name)
            if customer_data:
                welcome_msg = f"Welcome {customer_data['name']}!"
                cv2.putText(frame, welcome_msg, (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                
                # Show health info
                health_info = f"Health: {', '.join(customer_data['health_conditions'][:2])}"
                cv2.putText(frame, health_info, (10, 100), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
            else:
                cv2.putText(frame, f"Customer: {customer_name} (profile not found)", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        else:
            cv2.putText(frame, "Look at camera for recognition", (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Draw object detections and recommendations
        y_offset = 140
        for detection in detections:
            product_name = detection['class']
            confidence = detection['confidence']
            x1, y1, x2, y2 = detection['bbox']
            
            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            
            # Draw product label
            label = f"{product_name} ({confidence:.2f})"
            cv2.putText(frame, label, (x1, y1 - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            # Get AI recommendation (with error handling)
            try:
                context = self.create_rag_context(customer_name, product_name)
                
                if context and context.get('product'):
                    recommendation = self.get_llm_recommendation(context)
                else:
                    recommendation = f"📦 {product_name.title()} detected"
            except Exception as e:
                recommendation = f"📦 {product_name.title()} - recommendation error"
            
            # Display recommendation (split into multiple lines if too long)
            max_chars = 60
            if len(recommendation) > max_chars:
                words = recommendation.split()
                lines = []
                current_line = ""
                
                for word in words:
                    if len(current_line + word) < max_chars:
                        current_line += word + " "
                    else:
                        lines.append(current_line.strip())
                        current_line = word + " "
                lines.append(current_line.strip())
                
                for i, line in enumerate(lines[:2]):  # Max 2 lines
                    cv2.putText(frame, line, (10, y_offset + i * 25), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
                y_offset += len(lines) * 25 + 10
            else:
                cv2.putText(frame, recommendation, (10, y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
                y_offset += 35
        
        # Draw instructions
        instructions = [
            "Instructions:",
            "- Look at camera for face recognition",
            "- Point camera at products for AI recommendations",
            "- Press 'q' to quit"
        ]
        
        start_y = height - 100
        for i, instruction in enumerate(instructions):
            cv2.putText(frame, instruction, (10, start_y + i * 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
        
        # Draw LLM status
        llm_status = "🤖 LLM: Connected" if self.llm_available else "⚠️ LLM: Offline"
        cv2.putText(frame, llm_status, (width - 200, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
        
        return frame
    
    # MAIN WORKFLOW - Three-phase system execution
    def run(self):
        """Main application loop with authorization flow"""
        print("\n🎬 Starting Smart AI System")
        print("=" * 50)
        
        # Phase 1: Face Authorization
        authorized_customer = self.face_authorization_phase()
        
        if not authorized_customer:
            print("❌ Authorization failed. Exiting...")
            return
        
        # Phase 2: Ask for permission
        if not self.ask_permission(authorized_customer):
            print("� Thank y ou! Have a great day!")
            return
        
        # Phase 3: Suggestion mode (terminal only)
        self.suggestion_mode(authorized_customer)
    
    # PHASE 1 - Face authentication and authorization
    def face_authorization_phase(self):
        """Phase 1: Face recognition and authorization"""
        print("🔐 FACE AUTHORIZATION REQUIRED")
        print("👀 Please look at the camera for identification...")
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("❌ Error: Could not open camera")
            return None
        
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        authorized_customer = None
        frame_count = 0
        max_attempts = 300  # 10 seconds at 30fps
        
        try:
            while frame_count < max_attempts:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame = cv2.flip(frame, 1)
                frame_count += 1
                
                # Try face recognition every 10 frames
                if frame_count % 10 == 0:
                    recognized_name = self.recognize_face(frame)
                    if recognized_name:
                        authorized_customer = recognized_name
                        customer_data = get_customer_context(recognized_name)
                        if customer_data:
                            print(f"✅ AUTHORIZED: Welcome {customer_data['name']}!")
                            print(f"   Health Profile: {', '.join(customer_data['health_conditions'])}")
                            break
                
                # Draw simple authorization interface
                cv2.putText(frame, "FACE AUTHORIZATION", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
                cv2.putText(frame, "Look at camera for identification", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                cv2.putText(frame, f"Attempt: {frame_count//10}/30", (10, 110), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
                
                cv2.imshow('Face Authorization', frame)
                
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
        except Exception as e:
            print(f"Authorization error: {e}")
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
        
        return authorized_customer
    
    # PHASE 2 - User consent for personalized suggestions
    def ask_permission(self, customer_name):
        """Phase 2: Ask for permission to provide suggestions"""
        customer_data = get_customer_context(customer_name)
        
        print(f"\n🤖 Hello {customer_data['name']}!")
        print("I can provide personalized health recommendations based on:")
        print(f"   • Your health conditions: {', '.join(customer_data['health_conditions'])}")
        print(f"   • Your dietary preferences: {', '.join(customer_data['dietary_preferences'])}")
        print(f"   • Your purchase history and goals")
        
        while True:
            response = input("\n❓ Would you like personalized suggestions? (yes/no): ").lower().strip()
            if response in ['yes', 'y', 'yeah', 'sure', 'ok']:
                return True
            elif response in ['no', 'n', 'nope', 'not now']:
                return False
            else:
                print("Please answer 'yes' or 'no'")
    
    # PHASE 3 - Object detection with AI recommendations
    def suggestion_mode(self, customer_name):
        """Phase 3: Object detection with terminal suggestions"""
        print(f"\n🎯 SUGGESTION MODE ACTIVATED")
        print("=" * 50)
        print("📦 Point camera at products for AI recommendations")
        print("💡 Suggestions will appear in this terminal")
        print("⌨️ Press 'q' in camera window to quit")
        print("=" * 50)
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("❌ Error: Could not open camera")
            return
        
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        frame_count = 0
        last_suggestion_time = 0
        suggestion_cooldown = 3  # 3 seconds between suggestions
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame = cv2.flip(frame, 1)
                frame_count += 1
                
                # Object detection every frame
                try:
                    enhanced_frame = cv2.convertScaleAbs(frame, alpha=1.2, beta=10)
                    raw_detections = self.detect_objects(enhanced_frame)
                    
                    # Filter out person detection in suggestion mode
                    filtered_detections = [
                        detection for detection in raw_detections 
                        if detection['class'].lower() != 'person'
                    ]
                    
                    detections = self.get_stable_detections(filtered_detections)
                except Exception as e:
                    detections = []
                
                # Draw simple camera interface (no suggestions)
                cv2.putText(frame, "SMART AI SUGGESTION MODE", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                cv2.putText(frame, f"User: {customer_name.title()}", (10, 60), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                cv2.putText(frame, "Point at products - suggestions in terminal", (10, 90), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
                
                # Draw detection boxes only
                for detection in detections:
                    x1, y1, x2, y2 = detection['bbox']
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    label = f"{detection['class']} ({detection['confidence']:.2f})"
                    cv2.putText(frame, label, (x1, y1 - 10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)
                
                # Show suggestions in terminal (with cooldown)
                import time
                current_time = time.time()
                if detections and (current_time - last_suggestion_time) > suggestion_cooldown:
                    for detection in detections:
                        product_name = detection['class']
                        confidence = detection['confidence']
                        
                        print(f"\n🔍 DETECTED: {product_name.upper()} (confidence: {confidence:.2f})")
                        
                        # Get AI recommendation using RAG
                        try:
                            recommendation = self.rag_system.get_recommendation(product_name, customer_name)
                            print(f"🤖 AI SUGGESTION: {recommendation}")
                        except Exception as e:
                            print(f"📦 {product_name.title()} - Unable to get recommendation")
                        
                        print("-" * 50)
                    
                    last_suggestion_time = current_time
                
                cv2.imshow('Smart AI Camera', frame)
                
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
                    
        except KeyboardInterrupt:
            print("\n⚠️ System stopped by user")
        
        finally:
            cap.release()
            cv2.destroyAllWindows()
            print("\n✅ Suggestion mode ended")
            print("👋 Thank you for using Smart AI System!")

# APPLICATION ENTRY POINT - Start the system
def main():
    """Main function"""
    print("🤖 SMART AI SYSTEM")
    print("=" * 40)
    print("Face Recognition + Object Detection + LLM")
    print("Powered by RAG for personalized recommendations")
    print("=" * 40)
    
    try:
        system = SmartAISystem()
        system.run()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Troubleshooting:")
        print("   - Make sure camera is connected and not used by other apps")
        print("   - Check if Ollama is running: ollama serve")
        print("   - Ensure known_faces folder has your photo")

if __name__ == "__main__":
    main()