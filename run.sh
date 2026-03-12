#!/bin/bash

echo "================================"
echo "UniFace - Ishga tushirish"
echo "================================"
echo ""

# Virtual environment faollashtirilganligini tekshirish
if [ ! -f "venv/bin/activate" ]; then
    echo "XATO: Virtual environment topilmadi!"
    echo "Iltimos, avval install.sh ni ishga tushiring."
    exit 1
fi

source venv/bin/activate

echo "Dastur ishga tushirilmoqda..."
python main.py
