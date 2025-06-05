@echo off
REM PlantUMLMCP Windows 시작 스크립트

echo ======================================
echo PlantUMLMCP 서버 시작
echo ======================================

REM 가상환경 확인
if not exist "venv\Scripts\python.exe" (
    echo 오류: 가상환경이 없습니다
    echo install.bat을 먼저 실행해주세요
    pause
    exit /b 1
)

REM Backend 확인
if not exist "backend\main.py" (
    echo 오류: backend\main.py를 찾을 수 없습니다
    pause
    exit /b 1
)

REM 개발 모드로 시작
echo Python 시작 스크립트 실행 중...
python scripts\start.py

pause
