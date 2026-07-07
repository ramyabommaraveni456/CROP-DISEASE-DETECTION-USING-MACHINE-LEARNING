# Smart Agricultural AI Assistant
# Plant Disease Detection + Fertilizer & Remedy Recommendations

A comprehensive AI-powered agricultural assistant that helps farmers and gardeners identify plant diseases and get personalized fertilizer and treatment recommendations.

## 🌟 Features

### 🔍 **Disease Detection**
- Advanced AI-powered plant disease identification
- Multiple disease type detection (fungal, bacterial, viral, nutrient deficiency)
- Severity assessment (mild, moderate, severe)
- High confidence analysis using NVIDIA AI

### 🧪 **Fertilizer Recommendations**
- Personalized NPK ratio suggestions
- Organic and synthetic fertilizer options
- Application rates and timing schedules
- Micronutrient recommendations

### 💊 **Treatment Plans**
- Immediate action steps
- Organic remedy options
- Chemical treatment alternatives
- Recovery time estimates

### 🌍 **Soil & Environmental Care**
- Soil pH optimization
- Drainage recommendations
- Watering schedules
- Cultural practice suggestions

### 🛡️ **Preventive Measures**
- Long-term plant health strategies
- Environmental control guidance
- Monitoring schedules
- Early warning signs

## 🚀 Quick Start

### 1. **Launch the Application**
```bash
python main.py
```

### 2. **Open Your Browser**
- The application will automatically open at: `http://127.0.0.1:7860`
- A **public sharing link** will also be generated for remote access
- Or manually navigate to the URL shown in the terminal

### 3. **Upload Plant Image**
- Click the image upload area
- Select a clear photo of your plant
- Ensure good lighting and focus on problem areas

### 4. **Get AI Analysis**
- Click "Analyze Plant & Get Recommendations"
- Wait 10-30 seconds for comprehensive analysis
- Review detailed report with specific recommendations

## 📸 Best Image Practices

### ✅ **Good Images:**
- Clear, well-lit photos (natural light preferred)
- Focused on affected plant parts
- Multiple angles if possible
- Shows symptoms clearly

### ❌ **Avoid:**
- Blurry or dark images
- Too much background
- Very small plant details
- Poor lighting conditions

## 🔬 Supported Analysis Types

| Category | Examples |
|----------|----------|
| **Fungal Diseases** | Powdery mildew, rust, blight, anthracnose |
| **Bacterial Diseases** | Bacterial spot, canker, wilt, soft rot |
| **Viral Diseases** | Mosaic viruses, yellowing, stunting |
| **Nutrient Deficiencies** | N-P-K deficiencies, micronutrient issues |
| **Pest Damage** | Insect damage, mite problems, scale |
| **Environmental Stress** | Water stress, temperature damage |

## 🧪 Fertilizer Database

### **Nitrogen Sources**
- **Urea (46-0-0)**: Fast-acting, water-soluble
- **Ammonium Sulfate (21-0-0)**: Slow-release, acidifying
- **Blood Meal (12-0-0)**: Organic option

### **Phosphorus Sources**
- **Triple Superphosphate (0-46-0)**: High concentration
- **Bone Meal (3-15-0)**: Organic, slow-release
- **Rock Phosphate (0-33-0)**: Natural, very slow

### **Potassium Sources**
- **Muriate of Potash (0-0-60)**: Most common
- **Sulfate of Potash (0-0-50)**: Chloride-free
- **Wood Ash (0-1-3)**: Natural, alkalizing

## 💊 Treatment Options

### **Organic Remedies**
- Neem oil spray
- Baking soda solution
- Compost tea
- Diatomaceous earth
- Copper sulfate (organic approved)

### **Chemical Treatments**
- Systemic fungicides
- Targeted insecticides
- Bactericides
- Systemic fertilizers

### **Cultural Practices**
- Crop rotation
- Proper plant spacing
- Improved air circulation
- Drip irrigation
- Mulching

## 🛠️ Technical Specifications

### **AI Engine**
- **Platform**: NVIDIA AI API
- **Model**: Meta LLaMA 3.2 90B Vision-Instruct
- **Capabilities**: Computer vision + agricultural knowledge
- **Response Time**: 10-30 seconds

### **Web Interface**
- **Framework**: Gradio
- **Port**: 7860 (default)
- **Access**: Local (127.0.0.1)
- **Features**: Image upload, real-time analysis, detailed reports

### **Requirements**
- Python 3.7+
- Internet connection
- Web browser
- NVIDIA API access

## 📊 Sample Analysis Report

```
🌱 Smart Agricultural Analysis Report
Analysis Date: 2025-09-17 14:30:15
Powered by: NVIDIA AI

🔍 Plant Identification
Species: Tomato (Solanum lycopersicum)
Variety: Determinate variety
Growth Stage: Mature/Fruiting

🩺 Health Assessment
Overall Health: Fair
Disease Detected: Early blight
Disease Type: Fungal
Severity: Moderate
Confidence: High

🧪 Fertilizer Recommendations
Primary Fertilizer: Balanced NPK (10-10-10)
NPK Ratio: 10-10-10
Application Rate: 1-2 lbs per 1000 sq ft
Frequency: Bi-weekly during growing season

💊 Treatment Plan
Immediate Actions:
• Remove affected leaves immediately
• Apply copper fungicide spray
• Improve air circulation around plants
• Reduce overhead watering

Organic Remedies:
• Neem oil spray (2-3 tbsp per gallon)
• Baking soda solution (1 tsp per quart)
• Compost tea application weekly

🛡️ Preventive Measures
Cultural Practices:
• Mulch around plants to prevent soil splash
• Water at soil level, not on leaves
• Space plants for good air circulation
• Rotate crops annually

🌍 Soil & Care Recommendations
Target pH: 6.0-6.8
Drainage: Well-drained, not waterlogged
Organic Matter: Add compost annually
Watering: Deep, infrequent watering preferred
```

## 🔧 Installation & Setup

### **Automatic Setup (Recommended)**
```bash
# Run the main launcher - it handles everything
python main.py
```

### **Manual Setup**
```bash
# Install dependencies
pip install gradio pillow requests numpy pandas

# Run the application
python gradio_interface.py
```

### **Virtual Environment (Optional)**
```bash
# Create virtual environment
python -m venv agricultural_ai

# Activate (Windows)
agricultural_ai\Scripts\activate

# Activate (Linux/Mac)
source agricultural_ai/bin/activate

# Install and run
pip install gradio pillow requests numpy pandas
python main.py
```

## 🌐 API Configuration

The application uses NVIDIA AI API with the key: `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`

Key features:
- Meta LLaMA 3.2 90B Vision-Instruct model
- Advanced computer vision capabilities
- Agricultural knowledge base
- JSON-structured responses
- High accuracy plant analysis

## 🎯 Use Cases

### **Home Gardeners**
- Diagnose houseplant problems
- Get fertilizer recommendations
- Learn about plant care
- Prevent future issues

### **Small-Scale Farmers**
- Identify crop diseases early
- Optimize fertilizer usage
- Reduce chemical treatments
- Improve crop yields

### **Agricultural Students**
- Learn plant pathology
- Understand fertilizer science
- Practice disease identification
- Study treatment methods

### **Extension Agents**
- Quick field diagnostics
- Provide farmer recommendations
- Educational demonstrations
- Reference tool for complex cases

## 📈 Benefits

### **Economic**
- Reduce crop losses through early detection
- Optimize fertilizer costs
- Minimize unnecessary chemical applications
- Improve overall yields

### **Environmental**
- Promote organic treatment options
- Reduce chemical runoff
- Encourage sustainable practices
- Support integrated pest management

### **Educational**
- Learn about plant health
- Understand disease cycles
- Improve agricultural knowledge
- Make informed decisions

## 🔍 Troubleshooting

### **Common Issues**

**Image Upload Problems:**
- Check file format (JPG, PNG, JPEG, WEBP)
- Ensure file size < 5MB
- Try a different image

**Analysis Fails:**
- Check internet connection
- Verify image quality
- Try refreshing the page
- Use a clearer photo

**Slow Response:**
- Wait 30 seconds for analysis
- Check network speed
- Try during off-peak hours

**Package Installation:**
```bash
# If pip install fails, try:
python -m pip install --upgrade pip
pip install --user gradio pillow requests numpy pandas
```

## 📞 Support & Feedback

For issues, suggestions, or questions:
- Check troubleshooting section above
- Verify all requirements are met
- Ensure stable internet connection
- Review image quality guidelines

## 🚀 Future Enhancements

- Multiple language support
- Offline analysis capabilities
- Advanced pest identification
- Weather integration
- Crop yield predictions
- Mobile app version
- Database of treatment results
- Community sharing features

---

**🌱 Smart Agricultural AI Assistant - Empowering Farmers with AI Technology**

*Built with NVIDIA AI • Powered by Gradio • Designed for Agricultural Excellence*