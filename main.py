import subprocess
import sys
import os

def main():
    """
    Main entry point for the Expense Tracker App using Data Science.
    This script will automatically generate the data (if missing) and then launch the Streamlit frontend.
    """
    print("==============================================")
    print("      💸 Expense Tracker Data Science 💸      ")
    print("==============================================")
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(current_dir, 'data')
    data_file = os.path.join(data_dir, 'expenses.csv')
    
    # Check if we need to generate data
    if not os.path.exists(data_file):
        print("[!] Dataset not found. Generating synthetic expenses...")
        generator_path = os.path.join(current_dir, 'src', 'data_generator.py')
        subprocess.run([sys.executable, generator_path], check=True)
    else:
        print("[*] Synthetic dataset found. Proceeding to launch dashboard...")
        
    print("[*] Launching Streamlit Web App...")
    
    app_path = os.path.join(current_dir, 'src', 'app.py')
    
    # Run streamlit
    try:
        subprocess.run(["streamlit", "run", app_path])
    except KeyboardInterrupt:
        print("\n[*] Application terminated by user.")
    except FileNotFoundError:
        print("\n[!] Error: Streamlit is not installed. Please run:")
        print("    pip install -r requirements.txt")

if __name__ == "__main__":
    main()
