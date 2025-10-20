@echo off
set /p nombre=Ingrese el nombre del nuevo proyecto (sin espacios): 
set proyecto=Proyecto_%nombre%

echo Creando proyecto %proyecto% ...

mkdir %proyecto%
cd %proyecto%

echo Creando estructura MVC...
mkdir src
mkdir src\model
mkdir src\view
mkdir src\controller

echo Creando archivos base...


echo Creando entorno virtual...
python -m venv venv

echo Activando entorno virtual...
call venv\Scripts\activate

echo Proyecto creado con exito 
echo Para comenzar a trabajar, recuerda:
echo.
echo     venv\Scripts\activate
echo.
pause
