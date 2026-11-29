# ============================================================================
# CUDA 12 Ustawienia dla llama.cpp
# ============================================================================
# Ten plik zawiera wszystkie ustawienia potrzebne do kompilacji i uruchomienia
# llama.cpp z CUDA 12.x
# ============================================================================

# ============================================================================
# 1. ZMIENNE ŚRODOWISKOWE (Windows - batch)
# ============================================================================
# Skopiuj poniższe linie do pliku .bat lub dodaj do pliku.bat w folderze llama.cpp

@echo off
REM Ustawienie CUDA_PATH
set CUDA_PATH=C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.6

REM Dodanie CUDA do PATH
set PATH=%CUDA_PATH%\bin;%PATH%

REM Ustawienie architektury GPU (dla Twojego GPU wybierz odpowiednie sm_XXX)
REM RTX 3000/4000/5000: 80 86 90 90a 100 120 121 122
REM RTX 3000: 80 86
REM RTX 4000: 80 86 90 90a
REM RTX 5000: 80 86 90 90a 100 120 121 122
set CUDA_ARCH=80 86 90 90a 100 120 121 122

REM Opcjonalne: ustawienie zmiennej dla liczby wątków
set NUM_THREADS=16

REM Opcjonalne: rozmiar kontekstu
set CONTEXT_SIZE=4096

echo CUDA 12 Settings configured successfully!
echo CUDA_PATH: %CUDA_PATH%
echo CUDA_ARCH: %CUDA_ARCH%
echo NUM_THREADS: %NUM_THREADS%
echo CONTEXT_SIZE: %CONTEXT_SIZE%
pause
