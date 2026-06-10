@echo off
echo 启动医疗健康数据分析系统...
echo.

echo 1. 启动Django后端...
cd server_code
start "Django后端" cmd /k "venv2\Scripts\python manage.py runserver 0.0.0.0:8080"

echo 2. 启动用户端前端...
cd ..\client_code
start "用户端前端" cmd /k "npm run serve"

echo 3. 启动管理端前端...
cd ..\manage_code
start "管理端前端" cmd /k "npm run serve"

echo.
echo 所有服务已启动！
echo.
echo 访问地址：
echo - 用户端（患者/医生界面）: http://localhost:8082
echo - 医生仪表板: http://localhost:8082/#/doctorDashboard （需登录医生账户）
echo - 管理端（管理员后台）: http://localhost:8081
echo - API后端: http://localhost:8080
echo - 管理员后台: http://localhost:8080/admin （用户: admin, 密码: admin）
echo.
echo 按任意键退出本窗口...
pause > nul