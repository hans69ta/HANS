@echo off
rem START or STOP Services
rem ----------------------------------
rem Check if argument is STOP or START

if not ""%1"" == ""START"" goto stop

if exist C:\Users\HANS\Documents\MUSIC\hypersonic\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\server\hsql-sample-database\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\ingres\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\ingres\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\mysql\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\mysql\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\postgresql\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\postgresql\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\apache\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\apache\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\openoffice\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\openoffice\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\apache-tomcat\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\apache-tomcat\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\resin\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\resin\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\jetty\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\jetty\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\subversion\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\subversion\scripts\ctl.bat START)
rem RUBY_APPLICATION_START
if exist C:\Users\HANS\Documents\MUSIC\lucene\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\lucene\scripts\ctl.bat START)
if exist C:\Users\HANS\Documents\MUSIC\third_application\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\third_application\scripts\ctl.bat START)
goto end

:stop
echo "Stopping services ..."
if exist C:\Users\HANS\Documents\MUSIC\third_application\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\third_application\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\lucene\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\lucene\scripts\ctl.bat STOP)
rem RUBY_APPLICATION_STOP
if exist C:\Users\HANS\Documents\MUSIC\subversion\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\subversion\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\jetty\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\jetty\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\hypersonic\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\server\hsql-sample-database\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\resin\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\resin\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\apache-tomcat\scripts\ctl.bat (start /MIN /B /WAIT C:\Users\HANS\Documents\MUSIC\apache-tomcat\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\openoffice\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\openoffice\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\apache\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\apache\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\ingres\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\ingres\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\mysql\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\mysql\scripts\ctl.bat STOP)
if exist C:\Users\HANS\Documents\MUSIC\postgresql\scripts\ctl.bat (start /MIN /B C:\Users\HANS\Documents\MUSIC\postgresql\scripts\ctl.bat STOP)

:end

