@echo off
setlocal
cd /d "%~dp0"
title Glasstrack Connect - Local Bridge
where py >nul 2>nul
if not errorlevel 1 (
  py -3 glasstrack_connect.py
  if not errorlevel 1 goto :done
  py -3.8 glasstrack_connect.py
  if not errorlevel 1 goto :done
)
where python >nul 2>nul
if not errorlevel 1 (
  python glasstrack_connect.py
  if not errorlevel 1 goto :done
)
echo.
echo No se encontro Python compatible.
echo Instala Python 3.10 o posterior en Windows 10/11.
echo En Windows 7 el ultimo Python compatible es 3.8, que ya no recibe actualizaciones de seguridad.
echo El puente no requiere paquetes externos: usa solo la biblioteca estandar.
echo.
pause
:done
endlocal
