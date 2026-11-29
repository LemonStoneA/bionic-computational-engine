# ============================================================================
# CMakeLists.txt - CUDA 12 Ustawienia dla llama.cpp
# ============================================================================
# Wklej te ustawienia do swojego CMakeLists.txt lub użyj jako szablon
# ============================================================================

# ============================================================================
# 1. WYMAGANIA CUDA 12
# ============================================================================
find_package(CUDA 12.0 REQUIRED)

# ============================================================================
# 2. FLAGI KOMPILACJI CUDA
# ============================================================================
# Standard C++ dla CUDA
set(CMAKE_CUDA_STANDARD 17)
set(CMAKE_CUDA_STANDARD_REQUIRED ON)

# Optymalizacje CUDA
set(CMAKE_CUDA_FLAGS "${CMAKE_CUDA_FLAGS} -O3 -DNDEBUG")

# ============================================================================
# 3. ARCHITEKTURY GPU (wybierz odpowiednie dla swojego GPU)
# ============================================================================
# Dostępne architektury CUDA 12:
# sm_80  - NVIDIA Ampere (RTX 3000, A100)
# sm_86  - NVIDIA Ampere (RTX 3000, A100)
# sm_90  - NVIDIA Hopper (RTX 4000, H100)
# sm_90a - NVIDIA Hopper (RTX 4000, H100)
# sm_100 - NVIDIA Blackwell (RTX 5000, B200)
# sm_120 - NVIDIA Blackwell (RTX 5000, B200)
# sm_121 - NVIDIA Blackwell (RTX 5000, B200)
# sm_122 - NVIDIA Blackwell (RTX 5000, B200)

# Opcja A: Wszystkie architektury (najlepsze dla wielordzeniowych GPU)
set(CMAKE_CUDA_ARCHITECTURES 80 86 90 90a 100 120 121 122)

# Opcja B: Tylko dla RTX 3000 (Ampere)
# set(CMAKE_CUDA_ARCHITECTURES 80 86)

# Opcja C: Tylko dla RTX 4000 (Hopper)
# set(CMAKE_CUDA_ARCHITECTURES 90 90a)

# Opcja D: Tylko dla RTX 5000 (Blackwell)
# set(CMAKE_CUDA_ARCHITECTURES 100 120 121 122)

# ============================================================================
# 4. OPTYMALIZACJE DODATKOWE
# ============================================================================
# Włącz optymalizacje dla Tensor Cores
set(CMAKE_CUDA_FLAGS "${CMAKE_CUDA_FLAGS} --use_fast_math")

# Włącz optymalizacje dla NVLink (jeśli dostępne)
# set(CMAKE_CUDA_FLAGS "${CMAKE_CUDA_FLAGS} -Xcompiler=-march=native")

# ============================================================================
# 5. USTAWIENIA LLAMA.CPP
# ============================================================================
# Włącz wsparcie dla CUDA
set(LLAMA_CUDA ON)

# Włącz wszystkie operacje na GPU (najlepsze wydajność)
set(LLAMA_CUDA_ALL_OPS ON)

# Opcjonalne: liczba wątków CPU (domyślnie auto)
# set(NUM_THREADS 16)

# Opcjonalne: rozmiar kontekstu (domyślnie 512)
# set(CONTEXT_SIZE 4096)

# ============================================================================
# 6. WYMAGANIA SYSTEMOWE
# ============================================================================
# NVIDIA Driver: 535.104.05 lub nowszy
# CUDA Toolkit: 12.0 lub nowszy
# GPU: RTX 3000, 4000, 5000 lub nowszy

# ============================================================================
# 7. PRZYKŁADOWA KOMENDA DO SKOMPILOWANIA
# ============================================================================
# cmake -B build -DCMAKE_CUDA_ARCHITECTURES=80 86 90 90a 100 120 121 122
# cmake --build build

# ============================================================================
# 8. PRZYKŁADOWA KOMENDA DO URUCHOMIENIA
# ============================================================================
# ./main -m model.gguf -t 16 -ngl 99 --cuda-all-ops -c 512 --ctx-size 4096
