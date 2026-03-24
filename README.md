# Certificate App

A Python application that automatically generates personalized certificates by adding names to certificate templates using custom fonts.

## 📋 Description

Certificate App is a batch certificate generator that reads participant data from a CSV file and adds their names to a certificate template image. It supports custom font styling and positioning, making it ideal for creating professional certificates for events, training programs, or certifications.

### Key Features

- **Batch Processing**: Generate certificates for multiple participants from a CSV file
- **Custom Fonts**: Uses CreatoDisplay font family with different styles (Bold, Regular)
- **Flexible Formatting**: 
  - Last name in **BOLD** (39.69pt)
  - First name and initials in **REGULAR** (39.69pt)
- **High Quality Output**: Supports high-resolution certificate templates
- **Easy Configuration**: Adjust text positioning and styling with simple variables
- **Organized Output**: Generates certificates with clear naming convention

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Pillow library for image processing
- A certificate template image (PNG/JPEG)
- A CSV file with participant data
- Custom fonts in OTF format

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Akin125/certificate-app.git
   cd certificate
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1  # Windows PowerShell
   # or
   .venv\Scripts\activate.bat    # Windows CMD
   ```

3. **Install dependencies**
   ```bash
   pip install Pillow
   ```

## 📁 Project Structure

```
certificate/
├── src/
│   └── certificate_generator.py    # Main script
├── assets/
│   ├── db.csv                      # Participant data
│   ├── temp.png                    # Certificate template
│   └── creato_display/             # Font files (.otf)
├── output/                         # Generated certificates (auto-created)
├── .gitignore                      # Git ignore rules
├── README.md                       # This file
└── certificate.iml                # IntelliJ project file
```

## 📊 CSV Format

Your `assets/db.csv` should have the following columns:

| First Name | Last Name | Initials | Role |
|------------|-----------|----------|------|
| Benita | Fagbola | | Team Lead Health Outreach |
| Olamide | Akin-Akinnate | | |
| Theophilus | Ojo | O. | |

**Required columns:**
- `First Name`
- `Last Name`
- `Initials` (optional)
- `Role` (optional)

## 🎨 Certificate Template

The certificate template (`assets/temp.png`) should be:
- **Format**: PNG or JPEG
- **Resolution**: 3508x2480 pixels (standard certificate size)
- **Color Mode**: RGB or RGBA

## 🔧 Usage

### Basic Usage

```bash
python src/certificate_generator.py
```

This will:
1. Read all participants from `assets/db.csv`
2. Load the certificate template
3. Generate individual certificates for each participant
4. Save them in the `output/` folder

### Output Files

Generated certificates are saved as:
```
output/{LastName}_{FirstName}_certificate.png
```

Example: `Fagbola_Benita_certificate.png`

## ⚙️ Customization

Edit `src/certificate_generator.py` to customize:

- **Text Position**: Modify `TEXT_X` and `TEXT_Y` coordinates
- **Font Size**: Change `FONT_SIZE_PT` value
- **Text Color**: Update `TEXT_COLOR` RGB values
- **Font Style**: Change font file paths in `FONT_BOLD` and `FONT_REGULAR`

### Example Customization

```python
# Adjust positioning
TEXT_X = 350   # Horizontal position
TEXT_Y = 1100  # Vertical position

# Change color (RGB format)
TEXT_COLOR = (255, 255, 255, 255)  # White

# Change font size
FONT_SIZE_PT = 39.69
```

## 📦 Dependencies

- **Pillow 12.1.1+**: Image processing library
  ```bash
  pip install Pillow
  ```

## 🔒 Git Configuration

The repository includes a `.gitignore` that excludes:
- `.venv/` - Virtual environment
- `output/` - Generated certificates
- `__pycache__/` - Python cache
- `.idea/`, `*.iml` - IDE files

## 📝 Example Output

For a participant "Benita Fagbola" with initials blank:
- **First Line**: `FAGBOLA` (Bold, 39.69pt)
- **Second Line**: `Benita` (Regular, 39.69pt)

## 🐛 Troubleshooting

### Module Not Found Error
```
ModuleNotFoundError: No module named 'PIL'
```
**Solution**: Install Pillow
```bash
pip install Pillow
```

### Font Not Found Error
**Solution**: Ensure all font files are in `assets/creato_display/` directory

### No Output Generated
**Solution**: Verify CSV file format matches the required columns

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**Akin125** - [GitHub Profile](https://github.com/Akin125)

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

For issues, questions, or suggestions, please open an issue on [GitHub Issues](https://github.com/Akin125/certificate-app/issues).

---

**Happy Certificate Generating! 🎉**

