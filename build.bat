@echo off
echo Installing PyInstaller...
pip install -r requirements.txt

echo.
echo Building standalone executable...
pyinstaller main.spec --clean

echo.
echo Build complete! The executable is in the 'dist' folder.
echo Executable name: city_numerology.exe
pause
