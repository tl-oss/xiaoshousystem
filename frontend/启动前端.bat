@echo off
chcp 65001 >nul
title Vue前端服务

echo ========================================
echo    启动Vue前端服务
echo ========================================

cd /d "%~dp0"

if not exist "node_modules" (
    echo 安装Node.js依赖...
    npm install
)

echo.
echo 启动Vue开发服务器...
echo 访问地址: http://localhost:8080
echo.
echo 按 Ctrl+C 停止服务
echo ========================================

npm run serve
