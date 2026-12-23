@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
rem Portable Windows x64 launcher. No system installations or global PATH changes.
if /i "%PROCESSOR_ARCHITECTURE%"=="AMD64" goto supported
if /i "%PROCESSOR_ARCHITEW6432%"=="AMD64" goto supported
echo Use the manual setup in README.md for this processor.
exit /b 1
:supported
set "PYTHONHOME="
set "PYTHONPATH="
set "PYTHONUTF8=1"
set "tools=%CD%\.tools"
set "nodever=node-v24.24.0-win-x64"
set "PATH=%tools%\%nodever%;%PATH%"
if not exist ".tools" mkdir ".tools" || exit /b 1
if exist ".tools\python\.complete" if exist ".tools\python\python.exe" goto node
echo Preparing local Python 3.12 ...
call :fetch "https://github.com/astral-sh/python-build-standalone/releases/download/20261215/cpython-3.12.16+20261215-x86_64-pc-windows-msvc-install_only.tar.gz" python.tar.gz b5bd28026facbca690b9bd546d98e638a1fa9351298de0896f0d31073c4e7a81
if errorlevel 1 exit /b 1
echo ready>".tools\python\.complete"
:node
if exist ".tools\%nodever%\.complete" if exist ".tools\%nodever%\npm.cmd" goto launch
echo Preparing local Node.js 24 and npm ...
call :fetch "https://nodejs.org/dist/v24.24.0/%nodever%.zip" node.zip 97cde0e6f2bfc44422cdb37ea507ca06f257b8bd70852ee532d44684e46561fc
if errorlevel 1 exit /b 1
echo ready>".tools\%nodever%\.complete"
:launch
if "%~1"=="" goto first
".tools\python\python.exe" studio.py %*
exit /b %errorlevel%
:first
".tools\python\python.exe" studio.py start
exit /b %errorlevel%
:fetch
set "archive=.tools\%~2"
curl.exe --fail --location --silent --show-error --retry 3 --proto "=https" --proto-redir "=https" -o "%archive%" "%~1"
if errorlevel 1 exit /b 1
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $hash=[Security.Cryptography.SHA256]::Create(); $file=[IO.File]::OpenRead($env:archive); try {if ([BitConverter]::ToString($hash.ComputeHash($file)).Replace('-','') -ne '%~3') {throw 'Download checksum mismatch'}} finally {$file.Dispose(); $hash.Dispose()}"
if errorlevel 1 exit /b 1
tar.exe -xf "%archive%" -C ".tools"
exit /b %errorlevel%
