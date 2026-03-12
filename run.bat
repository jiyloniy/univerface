@echo off
echo ================================
echo UniFace - Ishga tushirish
echo ================================
echo.

:: Virtual environment faollashtirilganligini tekshirish
if not exist "venv\Scripts\activate.bat" (
    echo XATO: Virtual environment topilmadi!
    echo Iltimos, avval install.bat ni ishga tushiring.
    pause
    exit /b 1
)

call venv\Scripts\activate.bat

echo Dastur ishga tushirilmoqda...
python main.py

pause
