import os
import shutil
import warnings
from inaSpeechSegmenter import Segmenter

# Ignore minor terminal warnings
warnings.filterwarnings('ignore')

# --- PATH CONFIGURATION ---
# Destination folders will be created in the current working directory
BASE_FOLDER = os.getcwd() 
MALE_FOLDER = os.path.join(BASE_FOLDER, 'Male')
FEMALE_FOLDER = os.path.join(BASE_FOLDER, 'Female')
MISC_FOLDER = os.path.join(BASE_FOLDER, 'Miscellaneous')

VALID_FORMATS = ('.opus', '.ogg', '.m4a', '.mp3', '.wav')

def create_folders():
    """Creates destination folders if they do not exist in the project."""
    for folder in [MALE_FOLDER, FEMALE_FOLDER, MISC_FOLDER]:
        if not os.path.exists(folder):
            os.makedirs(folder)

def classify_audio(file_path, segmenter):
    """Analyzes the audio and returns the corresponding destination folder."""
    try:
        # The segmenter analyzes the audio and returns segments
        segmentation = segmenter(file_path)
        
        times = {'male': 0.0, 'female': 0.0, 'noise': 0.0, 'music': 0.0, 'noEnergy': 0.0}
        
        # Sum the duration of each detected label
        for label, start, end in segmentation:
            times[label] += (end - start)
            
        male_time = times.get('male', 0)
        female_time = times.get('female', 0)
        # Combine noise, music, and silence as miscellaneous
        misc_time = times.get('noise', 0) + times.get('music', 0) + times.get('noEnergy', 0)
        
        # Find which category had the longest duration
        max_time = max(male_time, female_time, misc_time)
        
        if max_time == 0 or max_time == misc_time:
            return MISC_FOLDER
        elif max_time == male_time:
            return MALE_FOLDER
        else:
            return FEMALE_FOLDER
            
    except Exception as e:
        print(f"  [!] Error analyzing: {e}")
        return MISC_FOLDER

def main():
    # 1. Prompt for the source folder
    print("--- WhatsApp Audio Sorter ---")
    print("Drag and drop your audio folder here, or type the path:")
    source_folder = input("Folder path: ").strip().strip('"').strip("'")

    # 2. Prepare folders
    create_folders()
    
    # 3. Verify that the source folder exists
    if not os.path.exists(source_folder):
        print(f"Error: Source folder not found: {source_folder}")
        return

    # 4. List files
    files = [f for f in os.listdir(source_folder) if f.lower().endswith(VALID_FORMATS)]
    
    if not files:
        print("No valid audio files found in the source folder.")
        return

    print(f"\nFound {len(files)} audio files ready to be analyzed!")
    print("Loading AI model (this may take a few seconds)...\n")
    
    # 5. Initialize model
    segmenter = Segmenter()
    
    # 6. Process each file
    for index, file in enumerate(files, 1):
        print(f"[{index}/{len(files)}] Analyzing: {file} ...")
        
        full_source_path = os.path.join(source_folder, file)
        destination_folder = classify_audio(full_source_path, segmenter)
        full_destination_path = os.path.join(destination_folder, file)
        
        # Use copy2 to preserve the original file creation metadata/timestamps
        shutil.copy2(full_source_path, full_destination_path)
        print(f"  -> Copied to: {os.path.basename(destination_folder)}\n")
        
    print("Process completed successfully!")

if __name__ == '__main__':
    main()