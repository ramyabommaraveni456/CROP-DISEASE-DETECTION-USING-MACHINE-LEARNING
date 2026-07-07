# 🌱 Smart Agricultural AI Assistant - Gradio Interface
# Complete Web Application for Plant Disease Detection and Agricultural Recommendations

import sys
import os

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Import the agricultural AI system
try:
    from smart_agriculture_ai import agricultural_ai
except ImportError:
    print("❌ Error: Cannot import smart_agriculture_ai module")
    print("💡 Make sure smart_agriculture_ai.py is in the same directory")
    sys.exit(1)

import gradio as gr
from PIL import Image
import json
import time

def analyze_plant_image(image):
    """Main function for Gradio interface - analyzes uploaded plant image"""
    if image is None:
        return "❌ Please upload an image of your plant for analysis."
    
    try:
        # Convert numpy array to PIL Image if necessary
        if hasattr(image, 'shape'):
            image = Image.fromarray(image)
        elif not isinstance(image, Image.Image):
            return "❌ Invalid image format. Please upload a valid image file."
        
        # Show processing message
        processing_message = "🔍 **Analyzing your plant...**\n\n"
        processing_message += "⏳ **Processing Steps:**\n"
        processing_message += "• 📤 Uploading image to NVIDIA AI\n"
        processing_message += "• 🧠 Running comprehensive plant analysis\n"
        processing_message += "• 🔬 Identifying diseases and health issues\n"
        processing_message += "• 🧪 Generating fertilizer recommendations\n"
        processing_message += "• 💊 Creating treatment plan\n"
        processing_message += "• 📊 Compiling detailed report\n\n"
        processing_message += "*This may take 10-30 seconds...*"
        
        # Perform the analysis
        print(f"🔍 Starting analysis for uploaded image...")
        analysis_result = agricultural_ai.analyze_plant_with_ai(image)
        
        if analysis_result['success']:
            # Format and return the comprehensive result
            formatted_result = agricultural_ai.format_analysis_result(analysis_result)
            print("✅ Analysis completed successfully")
            return formatted_result
        else:
            error_message = f"❌ **Analysis Failed**\n\n"
            error_message += f"**Error Details**: {analysis_result['error']}\n\n"
            error_message += "**Troubleshooting:**\n"
            error_message += "• Check your internet connection\n"
            error_message += "• Ensure the image is clear and well-lit\n"
            error_message += "• Try uploading a different image\n"
            error_message += "• Make sure the plant is clearly visible\n\n"
            error_message += "**Supported Formats**: JPG, PNG, JPEG, WEBP"
            print(f"❌ Analysis failed: {analysis_result['error']}")
            return error_message
            
    except Exception as e:
        error_message = f"❌ **Unexpected Error**\n\n"
        error_message += f"**Error**: {str(e)}\n\n"
        error_message += "**Please try:**\n"
        error_message += "• Uploading a smaller image (< 5MB)\n"
        error_message += "• Using a common image format (JPG, PNG)\n"
        error_message += "• Ensuring good image quality\n"
        error_message += "• Refreshing the page and trying again"
        print(f"❌ Unexpected error: {str(e)}")
        return error_message

def get_sample_recommendations():
    """Provide sample fertilizer and remedy information"""
    sample_info = """
# 🌱 **Sample Agricultural Recommendations**

## 🧪 **Common Fertilizer Types**

### **Nitrogen Fertilizers** (For leaf growth)
• **Urea (46-0-0)**: Fast-acting, water-soluble
• **Ammonium Sulfate (21-0-0)**: Slow-release, acidifying
• **Blood Meal (12-0-0)**: Organic, slow-release

### **Phosphorus Fertilizers** (For root development)
• **Triple Superphosphate (0-46-0)**: High concentration
• **Bone Meal (3-15-0)**: Organic, slow-release
• **Rock Phosphate (0-33-0)**: Natural, very slow-release

### **Potassium Fertilizers** (For disease resistance)
• **Muriate of Potash (0-0-60)**: Most common potassium source
• **Sulfate of Potash (0-0-50)**: Chloride-free option
• **Wood Ash (0-1-3)**: Natural, alkalizing

---

## 💊 **Common Plant Remedies**

### **Organic Treatments**
• **Neem Oil**: Controls pests and some diseases
• **Baking Soda**: Fungal disease prevention
• **Compost Tea**: General plant health booster
• **Diatomaceous Earth**: Natural pest control

### **Chemical Treatments**
• **Copper Fungicides**: Bacterial and fungal diseases
• **Systemic Insecticides**: Persistent pest control
• **Fungicidal Sprays**: Targeted disease treatment

### **Cultural Practices**
• **Crop Rotation**: Prevent soil-borne diseases
• **Proper Spacing**: Improve air circulation
• **Drip Irrigation**: Reduce leaf wetness
• **Mulching**: Retain moisture, suppress weeds

---

## 📊 **Application Guidelines**

### **Timing**
• **Early Season**: Nitrogen-heavy fertilizers
• **Mid Season**: Balanced NPK fertilizers
• **Late Season**: Potassium-rich fertilizers

### **Application Rates**
• **Vegetables**: 1-2 lbs fertilizer per 100 sq ft
• **Fruit Trees**: Follow label instructions
• **Houseplants**: Dilute to 1/4 strength

### **Safety Tips**
• Always read and follow label instructions
• Wear protective equipment when applying chemicals
• Water plants after fertilizer application
• Store fertilizers in cool, dry places

---

*Upload your plant image above for personalized recommendations!*
"""
    return sample_info

# Create the Gradio interface
def create_gradio_interface():
    """Create and configure the Gradio web interface"""
    
    # Custom CSS for better styling
    custom_css = """
    .gradio-container {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .output-markdown {
        max-height: 600px;
        overflow-y: auto;
        padding: 20px;
        border: 1px solid #ddd;
        border-radius: 8px;
        background-color: #f9f9f9;
    }
    .input-image {
        border: 2px dashed #4CAF50;
        border-radius: 10px;
        padding: 20px;
    }
    """
    
    # Create the interface
    with gr.Blocks(
        title="🌱 Smart Agricultural AI Assistant",
        theme=gr.themes.Soft(),
        css=custom_css
    ) as interface:
        
        # Header
        gr.Markdown("""
        # 🌱 **Smart Agricultural AI Assistant**
        ### 🚀 **AI-Powered Plant Disease Detection + Fertilizer & Remedy Recommendations**
        
        **Upload a photo of your plant to get:**
        • 🔍 **Disease identification and severity assessment**
        • 🧪 **Personalized fertilizer recommendations with NPK ratios**
        • 💊 **Organic and chemical treatment options**
        • 🌍 **Soil care and environmental suggestions**
        • 🛡️ **Preventive measures and monitoring guidelines**
        
        ---
        """)
        
        with gr.Row():
            with gr.Column(scale=1):
                # Image input
                image_input = gr.Image(
                    label="📸 Upload Plant Image",
                    type="pil",
                    elem_classes=["input-image"]
                )
                
                # Analysis button
                analyze_btn = gr.Button(
                    "🔍 Analyze Plant & Get Recommendations",
                    variant="primary",
                    size="lg"
                )
                
                # Sample recommendations button
                sample_btn = gr.Button(
                    "📚 View Sample Recommendations",
                    variant="secondary"
                )
                
                # Information section
                gr.Markdown("""
                ### 📋 **How to Use:**
                1. **📸 Take a clear photo** of your plant showing any problem areas
                2. **⬆️ Upload the image** using the area above
                3. **🔍 Click "Analyze Plant"** to get AI-powered recommendations
                4. **📖 Read the detailed report** with specific treatments and fertilizers
                
                ### 💡 **Tips for Best Results:**
                • Use good lighting (natural light preferred)
                • Show affected leaves, stems, or areas clearly
                • Include multiple angles if possible
                • Ensure the image is in focus
                
                ### 🌟 **Powered by NVIDIA AI**
                Advanced computer vision and agricultural knowledge base
                """)
            
            with gr.Column(scale=2):
                # Output area
                output_text = gr.Markdown(
                    label="📊 Analysis Results",
                    elem_classes=["output-markdown"],
                    value="👆 **Upload a plant image and click 'Analyze Plant' to get started!**\n\nYour comprehensive agricultural report will appear here with:\n• Disease identification\n• Fertilizer recommendations\n• Treatment plans\n• Soil care advice"
                )
        
        # Event handlers
        analyze_btn.click(
            fn=analyze_plant_image,
            inputs=[image_input],
            outputs=[output_text],
            show_progress=True
        )
        
        sample_btn.click(
            fn=get_sample_recommendations,
            inputs=[],
            outputs=[output_text]
        )
        
        # Footer
        gr.Markdown("""
        ---
        
        ### 🏷️ **Features Included:**
        
        | Feature | Description |
        |---------|-------------|
        | 🔍 **Disease Detection** | AI identifies plant diseases, pests, and health issues |
        | 🧪 **Fertilizer Recommendations** | Specific NPK ratios and application rates |
        | 💊 **Treatment Plans** | Organic and chemical remedy options |
        | 🌍 **Soil Care** | pH, drainage, and organic matter suggestions |
        | 🛡️ **Prevention** | Long-term plant health strategies |
        | 📊 **Detailed Reports** | Comprehensive analysis with actionable steps |
        
        ### 🔬 **Supported Analysis:**
        • **Fungal Diseases**: Powdery mildew, rust, blight, etc.
        • **Bacterial Diseases**: Bacterial spot, canker, wilt, etc.
        • **Viral Diseases**: Mosaic viruses, yellowing, stunting
        • **Nutrient Deficiencies**: NPK deficiencies, micronutrient issues
        • **Pest Damage**: Insect damage, mite problems, etc.
        • **Environmental Stress**: Water stress, light issues, temperature problems
        
        **🚀 Powered by NVIDIA AI | Built with Gradio | Agricultural Intelligence at Your Fingertips**
        """)
    
    return interface

# Launch the application
if __name__ == "__main__":
    print("\n" + "="*60)
    print("🌱 SMART AGRICULTURAL AI ASSISTANT")
    print("="*60)
    print("🚀 Initializing Gradio interface...")
    print("🔑 NVIDIA API configured and ready")
    print("🎯 Features: Disease Detection + Fertilizers + Remedies")
    print("="*60)
    
    # Create and launch the interface
    interface = create_gradio_interface()
    
    # Launch with specific configuration
    interface.launch(
        server_name="127.0.0.1",  # Local access
        server_port=7860,         # Default Gradio port
        share=True,               # Always create public link for sharing
        debug=True,               # Enable debug mode
        show_error=True,          # Show errors in interface
        quiet=False               # Show launch messages
    )