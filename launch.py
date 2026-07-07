# 🌱 Smart Agricultural AI Assistant - Simple Launcher
# Launch the complete agricultural AI application

import os
import sys
import subprocess

def main():
    """Launch the Smart Agricultural AI Assistant"""
    print("\n" + "="*70)
    print("🌱 SMART AGRICULTURAL AI ASSISTANT")
    print("🚀 AI-Powered Plant Disease Detection & Agricultural Recommendations")
    print("="*70)
    print("🔑 NVIDIA API: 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")
    print("🎯 Features: Disease Detection + Fertilizers + Remedies + Soil Care")
    print("="*70)
    
    # Change to script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    print(f"📁 Working directory: {script_dir}")
    print("🚀 Starting Gradio web interface...")
    print("🌐 Local access: http://127.0.0.1:7860")
    print("🌍 Public link will be generated for sharing!")
    print("\n⏳ Loading... (this may take a few moments)")
    
    # Launch the Gradio interface directly
    try:
        # Run the gradio interface
        subprocess.run([sys.executable, "gradio_interface.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error launching application: {e}")
        print("💡 Make sure all files are present and try again")
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()