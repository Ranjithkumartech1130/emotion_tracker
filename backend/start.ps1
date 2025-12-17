# Quick Start Script for MoodMirror Backend

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "MoodMirror Backend - Quick Start" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Check if in backend directory
if (-not (Test-Path "app.py")) {
    Write-Host "Error: Please run this script from the backend directory" -ForegroundColor Red
    exit 1
}

Write-Host "Step 1: Installing dependencies..." -ForegroundColor Yellow
Write-Host ""

pip install flask flask-cors deepface opencv-python pillow numpy

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Warning: Some packages may have failed to install" -ForegroundColor Yellow
    Write-Host "You can install them individually if needed" -ForegroundColor Yellow
    Write-Host ""
}

Write-Host ""
Write-Host "Step 2: Starting backend server..." -ForegroundColor Yellow
Write-Host ""

python app.py
