@echo off
chcp 65001 >nul
echo ============================================
echo   CampusLink 校园二手交易系统
echo ============================================

cd /d "C:\Users\champ\Desktop\校园二手平台"

echo.
echo [1/2] 启动后端 (端口 8080)...
start "CampusLink-Backend" cmd /c "cd backend && set DATABASE_URL=sqlite+pysqlite:///demo_v2.db && set JWT_SECRET_KEY=campuslink-demo-dev-secret-key-super-long-ok && set APP_ENV=development && set ENABLE_DEV_LOGIN=true && uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload"

echo 等待后端启动...
timeout /t 5 /nobreak >nul

echo.
echo [2/2] 启动前端 (端口 5173)...
start "CampusLink-Admin" cmd /c "cd admin-web && set VITE_API_BASE_URL=http://localhost:8080 && npx vite --host 0.0.0.0 --port 5173"

echo.
echo 等待前端启动...
timeout /t 4 /nobreak >nul

echo.
echo ============================================
echo   启动完成！
echo   打开浏览器访问: http://localhost:5173
echo ============================================
start http://localhost:5173
pause
