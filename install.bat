@echo off
echo ================================
echo UniFace - O'rnatish Skripti
echo ================================
echo.

:: Virtual environment borligini tekshirish
if not exist "venv" (
    echo Virtual environment yaratilmoqda...
    python -m venv venv
    echo Virtual environment yaratildi!
) else (
    echo Virtual environment mavjud.
)

echo.
echo Virtual environment faollashtirilmoqda...
call venv\Scripts\activate.bat

echo.
echo Dependencies o'rnatilmoqda...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ================================
echo O'rnatish tugadi!
echo ================================
echo.
echo Dasturni ishga tushirish uchun:
echo   1. venv\Scripts\activate
echo   2. python main.py
echo.
pause
