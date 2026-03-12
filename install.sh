#!/bin/bash

echo "================================"
echo "UniFace - O'rnatish Skripti"
echo "================================"
echo ""

# Virtual environment borligini tekshirish
if [ ! -d "venv" ]; then
    echo "Virtual environment yaratilmoqda..."
    python3 -m venv venv
    echo "Virtual environment yaratildi!"
else
    echo "Virtual environment mavjud."
fi

echo ""
echo "Virtual environment faollashtirilmoqda..."
source venv/bin/activate

echo ""
echo "Dependencies o'rnatilmoqda..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "================================"
echo "O'rnatish tugadi!"
echo "================================"
echo ""
echo "Dasturni ishga tushirish uchun:"
echo "  1. source venv/bin/activate"
echo "  2. python main.py"
echo ""
