# Speech Gender Classifier & Audio Sorter

<div align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow" />
  <img src="https://img.shields.io/badge/Machine_Learning-00599C?style=for-the-badge" alt="Machine Learning" />
</div>

## 📖 Description
A Python command-line tool that automatically analyzes and categorizes folders of audio files (such as WhatsApp voice notes) based on the speaker's gender. Using a pre-trained Machine Learning model (`inaSpeechSegmenter`), the script listens to each file, calculates the predominant audio type, and neatly sorts them into `Male`, `Female`, or `Miscellaneous` (music/noise) folders while preserving original creation timestamps.

## 💡 The Story Behind the Code
Why did I build this? I recently went through a breakup. I had a huge folder of exported WhatsApp voice notes and wanted to be able to listen to her voice again without having to hear my own replies in between. Instead of manually sorting through hundreds of audio files, I decided to automate the process. Sometimes, coding is just about solving the little human problems. I hope you find it useful!

## ⚙️ How it Works
1. Scans the provided directory for valid audio formats (`.opus`, `.ogg`, `.m4a`, `.mp3`, `.wav`).
2. Runs the audio through `inaSpeechSegmenter` (powered by TensorFlow) to detect the duration of male speech, female speech, music, and noise.
3. Determines the predominant category.
4. Copies the file to the respective output folder, retaining original file metadata.

## ⚠️ Prerequisites & Troubleshooting (Important!)
Because this project relies on **TensorFlow** under the hood, **Python version compatibility is critical**. 

* **Recommended:** Use **Python 3.11**. 
* Newer versions (like Python 3.12+) may fail to build the TensorFlow wheels during installation.

**Best Practice:** Always use a Virtual Environment (`venv`) to avoid messing up your global Python packages.

## 🛠️ Installation & Setup

1. Clone this repository:
   ```bash
   git clone https://github.com/NablaCheese505/Speech-Gender-Classifier.git
   cd Speech-Gender-Classifier
   ```

2. Create a Virtual Environment (Highly Recommended):
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

Run the main script from your terminal:
```bash
python audio_sorter.py
```

The script will prompt you for the path to your audio folder. You can simply drag and drop the folder into the terminal or paste the path directly. The tool will handle the rest!

## 📁 Repository Structure

```text
SPEECH-GENDER-CLASSIFIER/
│
├── audio_sorter.py        # Main execution script
├── requirements.txt       # Dependencies (inaSpeechSegmenter, tensorflow)
└── README.md              # This documentation file
```

## Author
**Martín Farid Carrasco Gómez** Mechatronics Engineering Student