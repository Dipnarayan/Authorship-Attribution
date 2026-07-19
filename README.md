# User Authorship Identification System (UAIS)

UAIS is a desktop-based stylometric analysis and Authorship Attribution tool built in Python. The system extracts a diverse array of linguistic, syntactic, and emotional features from text documents to profile writing styles and attribute anonymous or disputed texts to their probable authors.

Equipped with a graphical user interface (GUI) and powered by natural language processing lexicons (including **SenticNet 5**), UAIS enables users to segment text datasets, train stylometric models, test unidentified files, and export analysis matrices directly to CSV files.

---

## 🚀 Key Features

* **Stylometric Profiling:** Computes up to 48 stylistic, lexical, and structural features, including sentence structure, word frequency, punctuation patterns, and vocabulary richness.
* **Sentiment & Emotion Analysis:** Leverages specialized lexicons (such as SenticNet 5) to gauge emotional expressions (e.g., joy, sadness, fear, anger, disgust, surprise) unique to authors.
* **Graphical Interface:** Built with Tkinter and styled using premium themes (`ttkthemes`) and advanced widgets (`ttkwidgets`) for a polished desktop experience.
* **Dataset Management:** Automatic dataset segmenting/splitting tool into training and testing collections based on user-defined ratios.
* **Attribution Engine:** Performs stylometric comparison between a target document and trained author profiles using minimum-distance heuristics to find the most probable author.
* **CSV Export:** Converts pickled model metrics into standard CSV formats for external statistical analysis.
* **Standalone Packaging:** Pre-configured with `cx_Freeze` for compiling Python scripts into self-contained Windows executable formats (`.exe`).

---

## 📁 Repository Structure

```filepath
├── index.py              # Main Tkinter desktop interface & orchestration engine
├── mdataset.py           # Split raw text datasets into train/test directories 
├── nlp.py                # Core NLP engine: extracts stylometric features from training texts
├── nlpftest.py           # Equivalent NLP engine: extracts features from testing texts
├── process.py            # Aggregates training features and compiles baseline author models
├── trfortest.py          # Aggregates feature sets for the target text to be tested
├── out.py                # Attribution classifier: matches testing text to author models
├── csv_f.py              # Serializes model data to CSV format
├── setup.py              # Packaging configuration script for cx_Freeze builds
├── database/             # Linguistic resources, dictionaries, and lexicons:
│   ├── senticnet5.py     # SenticNet 5 database wrapper
│   ├── wordinfo.dll      # Sentiment reference mappings in JSON format
│   ├── region.dll        # Regional language markers
│   ├── adjective.txt     # Adjective dictionaries
│   ├── verb.txt          # Verb dictionaries
│   ├── adverb.txt        # Adverb dictionaries
│   ├── ...               # Other part-of-speech & emoji dictionaries
│   └── trash/            # Unused or deprecated auxiliary data
├── ttkthemes/            # Local package/theme styles for GUI components
├── icon.ico              # Windows application executable icon
├── tcl86t.dll / tk86t.dll# Binary dependencies for Tkinter execution on Windows
└── target.txt            # Temporary placeholder file for target text evaluation
```

---

## 🛠️ Feature Extraction Breakdown

UAIS analyzes texts through a battery of structural and lexical features:

1. **Length & Quantity:** Word count, character count, digit count, sentence counts.
2. **Stylistics:** Sentence length distribution (short, medium, long), word length distribution, and vocabulary richness metrics (hapax legomena and dis legomena).
3. **Grammar & Lexicons:** Parts of speech frequencies (adjectives, adverbs, articles, verbs, pronouns, prepositions), and formal/informal language ratio.
4. **Punctuation Profiles:** Detailed frequencies of commas, semicolons, colons, exclamation marks, question marks, single/double quotes, and hyphens.
5. **Special Characters:** Detection of email addresses, phone/call numbers, emoticons, and indentations.
6. **Sentiment and Emotion Vectors:** Sentiment profiling mapping to core emotions: *Fear, Anger, Sadness, Joy, Disgust, Surprise*.

---

## 💻 Setup & Installation

### Prerequisites

* **Python:** Python 3.6+ (compatible with 32-bit and 64-bit architectures).
* **C Compilers / Windows OS:** Some modules utilize compiled `.exe` files for performance. The codebase is configured to look for these local binaries, but can also run directly through Python.

### Installing Dependencies

Install the required Python packages using `pip`:

```bash
pip install numpy matplotlib requests pillow psutil ttkthemes ttkwidgets cx_Freeze
```

---

## 📖 How to Run

### Direct GUI Mode
Start the main application GUI by running:

```bash
python index.py
```

Within the GUI, you can:
1. **Load Dataset:** Select your directory containing text files. Ensure documents are organized in author-specific subfolders (e.g., `dataset/Author_A/file1.txt`, `dataset/Author_B/file2.txt`).
2. **Configure Train:Test Ratio:** Specify the training vs. testing ratio (e.g., `80:20`).
3. **Select Features:** Check/uncheck specific stylometric metrics you wish to include in training.
4. **Train Model:** Train the model, which outputs feature serialization (`.fset` and `.kset` files).
5. **Test Documents:** Run the model on the test suite to evaluate accuracy and view predictions inside the GUI text panel.

---

## 🔨 Packaging as a Standalone Executable (Windows)

To build the executable binaries using `cx_Freeze`, run:

```bash
python setup.py build
```

This compiles `index.py` and its utility scripts into a native Windows executable folder located inside `/build/`.

---

## 📄 License

This project is licensed under the GPL License. See code headers for copyright details.
All rights reserved by **Dipnarayan Das** (dipnarayan.das35@gmail.com).
