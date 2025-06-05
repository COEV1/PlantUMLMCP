@echo off
REM PlantUMLMCP Windows 설치 스크립트
REM Python install.py의 Windows 래퍼

echo ======================================
echo PlantUMLMCP 자동 설치 시작
echo ======================================

REM Python 설치 확인
python --version >nul 2>&1
if errorlevel 1 (
    echo 오류: Python이 설치되지 않았습니다
    echo https://python.org에서 Python 3.8+ 를 설치해주세요
    pause
    exit /b 1
)

REM Node.js 설치 확인
node --version >nul 2>&1
if errorlevel 1 (
    echo 오류: Node.js가 설치되지 않았습니다
    echo https://nodejs.org에서 Node.js 16+ 를 설치해주세요
    pause
    exit /b 1
)

REM 설치 스크립트 실행
echo Python 설치 스크립트 실행 중...
python scripts\install.py

if errorlevel 1 (
    echo 설치 실패!
    pause
    exit /b 1
)

echo.
echo ======================================
echo 설치 완료!
echo ======================================
echo.
echo 서버 시작:
echo   start.bat
echo.
echo 수동 시작:
echo   venv\Scripts\activate
echo   cd backend ^&^& python main.py ^&
echo   cd frontend ^&^& npm run dev
echo.
pause
