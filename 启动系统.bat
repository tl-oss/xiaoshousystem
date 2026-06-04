@echo off
chcp 65001 >nul
title 农产品销售分析可视化系统 - 启动脚本

echo ========================================
echo    农产品销售分析可视化系统
echo ========================================
echo.

echo [1/5] 检查环境...
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

where mysql >nul 2>&1
if %errorlevel% neq 0 (
    echo 警告: 未找到MySQL命令行工具，请确保MySQL服务已启动
)

where node >nul 2>&1
if %errorlevel% neq 0 (
    echo 警告: 未找到Node.js，请先安装Node.js 14+
)

echo.
echo [2/5] 初始化数据库...
echo 正在创建数据库...
mysql -u root -p111111 < "%~dp0database\init_db.sql"
if %errorlevel% equ 0 (
    echo 数据库创建成功！
) else (
    echo 数据库可能已存在，继续...
)

echo.
echo [3/5] 配置后端环境...
cd /d "%~dp0backend"

if not exist "venv" (
    echo 创建Python虚拟环境...
    python -m venv venv
)

echo 激活虚拟环境并安装依赖...
call venv\Scripts\activate
pip install -r requirements.txt

echo 执行数据库迁移...
python manage.py makemigrations
python manage.py migrate

echo 导入示例数据...
python manage.py import_sample_data

echo.
echo [4/5] 配置前端环境...
cd /d "%~dp0frontend"

if not exist "node_modules" (
    echo 安装Node.js依赖...
    npm install
)

echo.
echo ========================================
echo    启动服务
echo ========================================
echo.
echo 后端将在 http://localhost:8000 启动
echo 前端将在 http://localhost:8080 启动
echo.
echo 请手动执行以下命令启动服务：
echo.
echo 启动后端（新窗口）:
echo   cd backend
echo   venv\Scripts\activate
echo   python manage.py runserver
echo.
echo 启动前端（新窗口）:
echo   cd frontend
echo   npm run serve
echo.
echo ========================================
pause
