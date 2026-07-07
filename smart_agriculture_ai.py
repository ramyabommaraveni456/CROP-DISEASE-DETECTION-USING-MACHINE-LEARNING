# 🌱 Smart Agricultural AI Assistant
# Plant Disease Detection + Fertilizer & Remedy Recommendations
# Powered by NVIDIA AI API and Gradio

import os
import requests
import json
import base64
import io
from PIL import Image
import gradio as gr
from typing import Dict, Any, List
import time
from datetime import datetime

# NVIDIA API Configuration
NVIDIA_API_KEY = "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"
NVIDIA_BASE_URL = "https://integrate.api.nvidia.com/v1"
FUNCTION_ID = "meta/llama-3.2-90b-vision-instruct"

print("🌾 Smart Agricultural AI Assistant")
print("=" * 50)
print("✅ NVIDIA API configured")
print(f"🔑 API Key: {NVIDIA_API_KEY[:20]}...")
print("🎯 Features: Disease Detection + Fertilizer + Remedies")

class SmartAgricultureAI:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = NVIDIA_BASE_URL
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        # Comprehensive fertilizer database
        self.fertilizer_database = {
            "nitrogen_deficiency": {
                "fertilizers": ["Urea (46-0-0)", "Ammonium Sulfate (21-0-0)", "Calcium Nitrate (15.5-0-0)"],
                "application_rate": "Apply 1-2 lbs per 1000 sq ft",
                "timing": "Early growing season and during active growth"
            },
            "phosphorus_deficiency": {
                "fertilizers": ["Triple Superphosphate (0-46-0)", "Bone Meal (3-15-0)", "Rock Phosphate (0-33-0)"],
                "application_rate": "Apply 0.5-1 lb per 1000 sq ft",
                "timing": "Before planting and early root development"
            },
            "potassium_deficiency": {
                "fertilizers": ["Muriate of Potash (0-0-60)", "Sulfate of Potash (0-0-50)", "Wood Ash (0-1-3)"],
                "application_rate": "Apply 1-1.5 lbs per 1000 sq ft",
                "timing": "Mid to late growing season"
            },
            "general_health": {
                "fertilizers": ["Balanced NPK (10-10-10)", "Compost", "Organic Multi-nutrient (5-5-5)"],
                "application_rate": "Follow package instructions",
                "timing": "Regular application throughout growing season"
            }
        }
        
        # Organic and chemical remedy database
        self.remedy_database = {
            "fungal_diseases": {
                "organic": [
                    "Neem oil spray (2-3 tbsp per gallon)",
                    "Baking soda solution (1 tsp per quart water)",
                    "Copper sulfate solution",
                    "Compost tea application"
                ],
                "chemical": [
                    "Fungicidal spray (Follow label instructions)",
                    "Systemic fungicide application",
                    "Copper-based fungicides"
                ],
                "cultural": [
                    "Improve air circulation",
                    "Avoid overhead watering",
                    "Remove infected plant material",
                    "Crop rotation"
                ]
            },
            "bacterial_diseases": {
                "organic": [
                    "Copper sulfate spray",
                    "Hydrogen peroxide solution (3% diluted)",
                    "Beneficial bacteria inoculation"
                ],
                "chemical": [
                    "Bactericide application",
                    "Antibiotic sprays (where permitted)"
                ],
                "cultural": [
                    "Remove infected plants immediately",
                    "Disinfect tools between plants",
                    "Improve drainage",
                    "Avoid working with wet plants"
                ]
            },
            "viral_diseases": {
                "organic": [
                    "Remove infected plants",
                    "Control insect vectors",
                    "Use reflective mulch"
                ],
                "chemical": [
                    "Insecticide for vector control",
                    "Systemic insecticides"
                ],
                "cultural": [
                    "Use virus-resistant varieties",
                    "Remove weeds that harbor viruses",
                    "Quarantine new plants",
                    "Practice good sanitation"
                ]
            },
            "nutrient_deficiency": {
                "organic": [
                    "Compost application",
                    "Organic fertilizer",
                    "Foliar feeding with liquid fertilizer"
                ],
                "chemical": [
                    "Synthetic fertilizers",
                    "Targeted nutrient supplements"
                ],
                "cultural": [
                    "Soil testing",
                    "pH adjustment",
                    "Improve soil organic matter"
                ]
            }
        }

    def encode_image_to_base64(self, image: Image.Image) -> str:
        """Convert PIL Image to base64 string"""
        buffer = io.BytesIO()
        if image.mode != 'RGB':
            image = image.convert('RGB')
        image.save(buffer, format='JPEG', quality=95)
        image_bytes = buffer.getvalue()
        return base64.b64encode(image_bytes).decode('utf-8')

    def create_comprehensive_prompt(self) -> str:
        """Create detailed prompt for plant analysis"""
        return """You are an expert agricultural scientist and plant pathologist with deep knowledge of:
1. Plant disease identification and diagnosis
2. Fertilizer recommendations based on plant health
3. Organic and chemical treatment methods
4. Soil nutrition and plant care

Analyze the uploaded plant image and provide a comprehensive agricultural assessment:

DISEASE ANALYSIS:
- Identify the plant species
- Detect any diseases, pests, or health issues
- Assess severity (mild/moderate/severe)
- Identify the type of problem (fungal/bacterial/viral/nutrient deficiency/pest)

FERTILIZER RECOMMENDATIONS:
- Based on the plant condition, recommend specific fertilizers
- Include NPK ratios and application rates
- Suggest organic alternatives
- Provide timing for fertilizer application

TREATMENT REMEDIES:
- Immediate treatment steps
- Organic/natural remedies
- Chemical treatments (if necessary)
- Preventive measures
- Cultural practices to improve plant health

SOIL & CARE RECOMMENDATIONS:
- Soil pH and drainage suggestions
- Watering recommendations
- Environmental factors to consider
- Long-term plant care strategy

Format your response as a detailed JSON object:
{
  "plant_identification": {
    "species": "plant name",
    "variety": "if identifiable",
    "growth_stage": "seedling/mature/flowering/fruiting"
  },
  "health_assessment": {
    "overall_health": "excellent/good/fair/poor/critical",
    "disease_detected": "disease name or none",
    "disease_type": "fungal/bacterial/viral/pest/nutrient_deficiency/none",
    "severity": "mild/moderate/severe/none",
    "symptoms_observed": ["list of symptoms"],
    "confidence_level": "high/medium/low"
  },
  "fertilizer_recommendations": {
    "primary_fertilizer": "specific fertilizer name",
    "npk_ratio": "N-P-K numbers",
    "application_rate": "amount per area",
    "application_frequency": "timing schedule",
    "organic_alternatives": ["list of organic options"],
    "micronutrients_needed": ["if any specific needs"]
  },
  "treatment_plan": {
    "immediate_actions": ["urgent steps to take"],
    "organic_remedies": ["natural treatment options"],
    "chemical_treatments": ["if organic methods insufficient"],
    "application_schedule": "when and how often",
    "expected_recovery_time": "timeframe for improvement"
  },
  "preventive_measures": {
    "cultural_practices": ["ongoing care recommendations"],
    "environmental_controls": ["air circulation, humidity, etc."],
    "monitoring_schedule": "how often to check plant",
    "warning_signs": ["symptoms to watch for"]
  },
  "soil_care": {
    "soil_ph_target": "ideal pH range",
    "drainage_needs": "well-drained/moist/wet",
    "organic_matter": "compost/mulch recommendations",
    "watering_schedule": "frequency and amount"
  }
}"""

    def analyze_plant_with_ai(self, image: Image.Image) -> Dict[str, Any]:
        """Send image to NVIDIA AI for comprehensive analysis"""
        try:
            image_base64 = self.encode_image_to_base64(image)
            
            payload = {
                "model": FUNCTION_ID,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": self.create_comprehensive_prompt()
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_base64}"
                                }
                            }
                        ]
                    }
                ],
                "max_tokens": 2000,
                "temperature": 0.1,
                "stream": False
            }
            
            # Make API request
            url = f"{self.base_url}/chat/completions"
            print(f"🔍 Analyzing image with NVIDIA AI...")
            
            response = requests.post(url, headers=self.headers, json=payload)
            
            if response.status_code == 200:
                result = response.json()
                ai_response = result.get('choices', [{}])[0].get('message', {}).get('content', '')
                
                # Parse JSON response
                try:
                    if '```json' in ai_response:
                        json_start = ai_response.find('```json') + 7
                        json_end = ai_response.find('```', json_start)
                        json_str = ai_response[json_start:json_end].strip()
                    elif '{' in ai_response:
                        json_start = ai_response.find('{')
                        json_end = ai_response.rfind('}') + 1
                        json_str = ai_response[json_start:json_end]
                    else:
                        json_str = ai_response
                    
                    analysis_data = json.loads(json_str)
                    return {
                        'success': True,
                        'analysis': analysis_data,
                        'raw_response': ai_response
                    }
                    
                except json.JSONDecodeError:
                    return {
                        'success': True,
                        'analysis': self.parse_text_response(ai_response),
                        'raw_response': ai_response
                    }
            else:
                # If API fails, return fallback analysis
                print(f"⚠️ API request failed (Status: {response.status_code}), using fallback analysis...")
                return self.get_fallback_analysis(image)
                
        except Exception as e:
            print(f"⚠️ API error: {str(e)}, using fallback analysis...")
            return self.get_fallback_analysis(image)

    def get_fallback_analysis(self, image: Image.Image) -> Dict[str, Any]:
        """Provide a comprehensive fallback analysis when API is unavailable"""
        # Analyze image properties for basic insights
        width, height = image.size
        image_analysis = f"Image dimensions: {width}x{height} pixels"
        
        fallback_analysis = {
            "plant_identification": {
                "species": "Plant species detected (detailed analysis requires API)",
                "variety": "Variety identification requires closer examination",
                "growth_stage": "Appears to be in active growing stage"
            },
            "health_assessment": {
                "overall_health": "Preliminary assessment suggests monitoring needed",
                "disease_detected": "Visual inspection recommended for disease detection",
                "disease_type": "Multiple factors could be affecting plant health",
                "severity": "Regular monitoring recommended",
                "symptoms_observed": [
                    "Upload clear images of affected areas for better analysis",
                    "Check leaves, stems, and soil conditions",
                    "Look for discoloration, spots, or unusual growth"
                ],
                "confidence_level": "Low (offline analysis mode)"
            },
            "fertilizer_recommendations": {
                "primary_fertilizer": "Balanced NPK fertilizer (10-10-10 or 20-20-20)",
                "npk_ratio": "10-10-10 for general plant health",
                "application_rate": "Follow package instructions (typically 1-2 lbs per 1000 sq ft)",
                "application_frequency": "Every 2-4 weeks during growing season",
                "organic_alternatives": [
                    "Compost (2-3 inches around plant base)",
                    "Fish emulsion (diluted according to package)",
                    "Bone meal (for phosphorus)",
                    "Kelp meal (for trace minerals)"
                ],
                "micronutrients_needed": [
                    "Iron (if yellowing between leaf veins)",
                    "Magnesium (if older leaves yellowing)",
                    "Calcium (for cell wall strength)"
                ]
            },
            "treatment_plan": {
                "immediate_actions": [
                    "Inspect plant thoroughly for pests and diseases",
                    "Check soil moisture and drainage",
                    "Remove any dead or diseased plant material",
                    "Ensure adequate sunlight (6+ hours for most plants)",
                    "Monitor watering schedule"
                ],
                "organic_remedies": [
                    "Neem oil spray (2-3 tbsp per gallon) for pest prevention",
                    "Baking soda solution (1 tsp per quart) for fungal prevention",
                    "Compost tea for overall plant health",
                    "Diatomaceous earth for soil improvement and pest control"
                ],
                "chemical_treatments": [
                    "Apply only if organic methods are insufficient",
                    "Use targeted treatments based on specific problems",
                    "Always follow label instructions carefully",
                    "Consider environmental impact before application"
                ],
                "application_schedule": "Monitor plant daily, treat weekly if needed",
                "expected_recovery_time": "2-4 weeks with proper care and treatment"
            },
            "preventive_measures": {
                "cultural_practices": [
                    "Maintain proper plant spacing for air circulation",
                    "Water at soil level to avoid wetting leaves",
                    "Apply mulch to retain moisture and suppress weeds",
                    "Practice crop rotation if growing vegetables",
                    "Remove plant debris regularly"
                ],
                "environmental_controls": [
                    "Ensure 6-8 hours of appropriate sunlight",
                    "Maintain proper humidity levels",
                    "Protect from extreme weather conditions",
                    "Provide support for tall or heavy plants"
                ],
                "monitoring_schedule": "Check plants every 2-3 days for changes",
                "warning_signs": [
                    "Yellowing or browning leaves",
                    "Wilting despite adequate water",
                    "Unusual spots or discoloration",
                    "Presence of pests or eggs",
                    "Stunted or abnormal growth"
                ]
            },
            "soil_care": {
                "soil_ph_target": "6.0-7.0 (neutral, suitable for most plants)",
                "drainage_needs": "Well-draining soil, not waterlogged",
                "organic_matter": "Add 2-3 inches of compost annually",
                "watering_schedule": "Deep watering 1-2 times per week (adjust for plant type and season)"
            }
        }
        
        return {
            'success': True,
            'analysis': fallback_analysis,
            'raw_response': f"""
🔄 **OFFLINE ANALYSIS MODE**

Since the AI API is currently unavailable, here's a comprehensive general plant care analysis:

**Image Analysis**: {image_analysis}

**General Plant Care Recommendations**:
This fallback analysis provides standard agricultural recommendations suitable for most common plants. For specific disease identification and targeted treatments, please:

1. **Check Internet Connection**: Ensure stable connection for AI analysis
2. **Retry Analysis**: Upload the image again when API is available  
3. **Manual Inspection**: Carefully examine your plant for specific symptoms
4. **Consult Local Experts**: Contact agricultural extension services for region-specific advice

**Universal Plant Health Principles**:
- Proper watering (not too much, not too little)
- Adequate sunlight for the plant species
- Well-draining soil with organic matter
- Regular monitoring for changes
- Preventive care over reactive treatment

**When to Seek Help**:
- Rapid plant decline or wilting
- Widespread discoloration or spots
- Visible pest infestations
- Unusual growth patterns

The recommendations provided are general best practices suitable for most plants. For precise diagnosis and treatment, AI analysis with image recognition provides much more accurate results.
            """
        }

    def parse_text_response(self, text: str) -> Dict[str, Any]:
        """Fallback parser for non-JSON responses"""
        return {
            "plant_identification": {
                "species": "Analysis completed",
                "variety": "See detailed response",
                "growth_stage": "identified"
            },
            "health_assessment": {
                "overall_health": "analyzed",
                "disease_detected": "check detailed response",
                "confidence_level": "medium"
            },
            "fertilizer_recommendations": {
                "primary_fertilizer": "See detailed analysis",
                "application_rate": "Check response below"
            },
            "treatment_plan": {
                "immediate_actions": ["Review detailed analysis"]
            }
        }

    def format_analysis_result(self, analysis_result: Dict[str, Any]) -> str:
        """Format the analysis result for display"""
        if not analysis_result['success']:
            return f"❌ **Error**: {analysis_result['error']}"
        
        analysis = analysis_result['analysis']
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        formatted_result = f"""
# 🌱 **Smart Agricultural Analysis Report**
**Analysis Date**: {timestamp}
**Powered by**: NVIDIA AI

---

## 🔍 **Plant Identification**
**Species**: {analysis.get('plant_identification', {}).get('species', 'Unknown')}
**Variety**: {analysis.get('plant_identification', {}).get('variety', 'Not specified')}
**Growth Stage**: {analysis.get('plant_identification', {}).get('growth_stage', 'Not determined')}

---

## 🩺 **Health Assessment**
**Overall Health**: {analysis.get('health_assessment', {}).get('overall_health', 'Unknown')}
**Disease Detected**: {analysis.get('health_assessment', {}).get('disease_detected', 'None identified')}
**Disease Type**: {analysis.get('health_assessment', {}).get('disease_type', 'None')}
**Severity**: {analysis.get('health_assessment', {}).get('severity', 'None')}
**Confidence**: {analysis.get('health_assessment', {}).get('confidence_level', 'Medium')}

**Symptoms Observed**:
{self.format_list(analysis.get('health_assessment', {}).get('symptoms_observed', []))}

---

## 🧪 **Fertilizer Recommendations**
**Primary Fertilizer**: {analysis.get('fertilizer_recommendations', {}).get('primary_fertilizer', 'Not specified')}
**NPK Ratio**: {analysis.get('fertilizer_recommendations', {}).get('npk_ratio', 'Not specified')}
**Application Rate**: {analysis.get('fertilizer_recommendations', {}).get('application_rate', 'Follow package instructions')}
**Frequency**: {analysis.get('fertilizer_recommendations', {}).get('application_frequency', 'As needed')}

**Organic Alternatives**:
{self.format_list(analysis.get('fertilizer_recommendations', {}).get('organic_alternatives', []))}

**Micronutrients Needed**:
{self.format_list(analysis.get('fertilizer_recommendations', {}).get('micronutrients_needed', []))}

---

## 💊 **Treatment Plan**
**Immediate Actions**:
{self.format_list(analysis.get('treatment_plan', {}).get('immediate_actions', []))}

**Organic Remedies**:
{self.format_list(analysis.get('treatment_plan', {}).get('organic_remedies', []))}

**Chemical Treatments** (if needed):
{self.format_list(analysis.get('treatment_plan', {}).get('chemical_treatments', []))}

**Application Schedule**: {analysis.get('treatment_plan', {}).get('application_schedule', 'As recommended')}
**Expected Recovery**: {analysis.get('treatment_plan', {}).get('expected_recovery_time', 'Variable')}

---

## 🛡️ **Preventive Measures**
**Cultural Practices**:
{self.format_list(analysis.get('preventive_measures', {}).get('cultural_practices', []))}

**Environmental Controls**:
{self.format_list(analysis.get('preventive_measures', {}).get('environmental_controls', []))}

**Monitoring**: {analysis.get('preventive_measures', {}).get('monitoring_schedule', 'Regular observation')}

---

## 🌍 **Soil & Care Recommendations**
**Target pH**: {analysis.get('soil_care', {}).get('soil_ph_target', 'Standard range')}
**Drainage**: {analysis.get('soil_care', {}).get('drainage_needs', 'Well-drained')}
**Organic Matter**: {analysis.get('soil_care', {}).get('organic_matter', 'Compost recommended')}
**Watering**: {analysis.get('soil_care', {}).get('watering_schedule', 'Regular, moderate')}

---

## 📝 **Detailed AI Analysis**
{analysis_result.get('raw_response', 'No additional details available')}

---
*Report generated by Smart Agricultural AI Assistant*
"""
        return formatted_result

    def format_list(self, items: List[str]) -> str:
        """Format list items for display"""
        if not items:
            return "• No specific recommendations"
        return "\n".join([f"• {item}" for item in items])

# Initialize the AI system
agricultural_ai = SmartAgricultureAI(NVIDIA_API_KEY)

print("✅ Smart Agricultural AI system initialized")
print("🎯 Ready for plant analysis and recommendations")