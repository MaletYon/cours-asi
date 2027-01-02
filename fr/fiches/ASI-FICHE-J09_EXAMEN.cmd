@echo off
rem Installe Ndap Sukulu Examen au premier lancement (sans droits d'administrateur), puis ouvre la fiche.
setlocal
set "B=%LOCALAPPDATA%\NdapSukuluExamen\0.9.0"
set "N=%B%\NdapSukuluExamen-win32-x64\NdapSukuluExamen.exe"
if exist "%B%\installe.ok" if exist "%N%" goto ouvrir
set "Z="
for %%Z in ("%~dp0NdapSukuluExamen-win32-x64.zip" "%~dp0navigateur\NdapSukuluExamen-win32-x64.zip" "%~dp0..\..\..\Prototypes\Ndap Sukulu\navigateur_examen\livraison\NdapSukuluExamen-win32-x64.zip") do if exist %%Z set "Z=%%~fZ"
if not defined Z goto absent
echo Installing Ndap Sukulu Examen, once only. Installation en cours, une seule fois.
if not exist "%B%" mkdir "%B%"
tar -xf "%Z%" -C "%B%"
if errorlevel 1 goto echec
echo ok> "%B%\installe.ok"
:ouvrir
start "" "%N%" --local "%~dp0ASI-FICHE-J09.html"
exit /b 0
:absent
echo NdapSukuluExamen-win32-x64.zip not found, put it next to this file. Paquet introuvable, placez-le a cote.
pause
exit /b 1
:echec
echo Installation failed, call the invigilator. Installation echouee, appelez le surveillant.
pause
exit /b 1
