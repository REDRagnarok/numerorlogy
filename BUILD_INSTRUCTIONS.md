# Building Standalone Executable

## Quick Build

Simply run the build script:
```bash
build.bat
```

This will:
1. Install PyInstaller (if not already installed)
2. Build the executable with all data files bundled
3. Place the executable in the `dist` folder as `city_numerology.exe`

## Manual Build

If you prefer to build manually:

1. Install PyInstaller:
```bash
pip install -r requirements.txt
```

2. Build using the spec file:
```bash
pyinstaller main.spec --clean
```

Or build directly without spec file:
```bash
pyinstaller --onefile --add-data "cities.txt;." --add-data "russia.txt;." --name city_numerology main.py
```

## Output

The standalone executable will be created in the `dist` folder:
- **Executable**: `dist/city_numerology.exe`
- **Size**: Approximately 8-15 MB (includes Python runtime and all dependencies)

## Usage

The executable works exactly like the Python script:
- Run without arguments for interactive mode
- Pass a date and city name as arguments
- Pass a filename to read cities from a file

Example:
```bash
city_numerology.exe 1990-01-15 Moscow
city_numerology.exe cities.txt
```

## Notes

- The executable bundles `cities.txt` and `russia.txt` internally
- No Python installation required on the target machine
- The executable is self-contained and portable
