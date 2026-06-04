@echo off
chcp 65001 >nul
title Django后端服务

echo ========================================
echo    启动Django后端服务
echo ========================================

cd /d "%~dp0"

if not exist "venv" (
    echo 创建Python虚拟环境...
    python -m venv venv
)

echo 激活虚拟环境...
call venv\Scripts\activate

echo 检查并安装依赖...
pip install -r requirements.txt

echo 执行数据库迁移...
python manage.py makemigrations
python manage.py migrate

echo.
echo 启动Django服务...
echo 访问地址: http://localhost:8000
echo API文档: http://localhost:8000/api/
echo 管理后台: http://localhost:8000/admin/
echo.
echo 按 Ctrl+C 停止服务
echo ========================================

python manage.py runserver
