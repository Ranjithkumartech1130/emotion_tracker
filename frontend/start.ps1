# Quick Start Script for MoodMirror Frontend

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "MoodMirror Frontend - Quick Start" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Check if in frontend directory
if (-not (Test-Path "index.html")) {
    Write-Host "Error: Please run this script from the frontend directory" -ForegroundColor Red
    exit 1
}

Write-Host "Starting local web server on port 8000..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Open your browser to: http://localhost:8000" -ForegroundColor Green
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Gray
Write-Host ""

python -m http.server 8000
