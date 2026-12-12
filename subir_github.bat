@echo off
setlocal EnableDelayedExpansion
cd /d "%~dp0"
title FUT SCOREMATCH - Enviar para o GitHub

echo ============================================================
echo   FUT SCOREMATCH - Enviar projeto para o GitHub
echo ============================================================
echo.

where git >nul 2>nul
if errorlevel 1 (
    echo [ERRO] O Git nao esta instalado.
    echo Baixe em https://git-scm.com/download/win e rode este arquivo de novo.
    goto fim
)

if not exist ".git" (
    echo Primeira vez: criando o repositorio local...
    git init >nul
    git symbolic-ref HEAD refs/heads/main
    echo.
)

set "GIT_NOME="
for /f "delims=" %%a in ('git config user.name 2^>nul') do set "GIT_NOME=%%a"
if not defined GIT_NOME (
    set /p "GIT_NOME=Seu nome para os commits: "
    git config user.name "!GIT_NOME!"
)
set "GIT_EMAIL="
for /f "delims=" %%a in ('git config user.email 2^>nul') do set "GIT_EMAIL=%%a"
if not defined GIT_EMAIL (
    set /p "GIT_EMAIL=Seu e-mail do GitHub: "
    git config user.email "!GIT_EMAIL!"
)

git remote get-url origin >nul 2>nul
if errorlevel 1 (
    echo Crie um repositorio VAZIO no GitHub ^(sem README^) e copie a URL.
    echo Exemplo: https://github.com/seu-usuario/fut-scorematch.git
    echo.
    set "URL="
    set /p "URL=Cole aqui a URL do repositorio: "
    if "!URL!"=="" (
        echo [ERRO] Nenhuma URL informada.
        goto fim
    )
    git remote add origin "!URL!"
    echo.
)

git ls-files --error-unmatch config.ini >nul 2>nul
if not errorlevel 1 (
    echo Tirando o config.ini do repositorio ^(ele guarda a sua senha^)...
    git rm --cached config.ini >nul
)

git add -A
git diff --cached --quiet
if errorlevel 1 (
    set "MSG="
    set /p "MSG=Mensagem do commit (Enter = Atualizacao do projeto): "
    if "!MSG!"=="" set "MSG=Atualizacao do projeto"
    git commit -m "!MSG!"
    if errorlevel 1 (
        echo [ERRO] Nao foi possivel criar o commit.
        goto fim
    )
) else (
    echo Nenhuma alteracao nova para salvar. Enviando o que ja existe...
)
echo.

set "RAMO=main"
for /f "delims=" %%b in ('git branch --show-current 2^>nul') do set "RAMO=%%b"

echo Enviando para o GitHub (ramo !RAMO!)...
git push -u origin !RAMO!
if errorlevel 1 (
    echo.
    echo O GitHub tem algo que nao esta aqui. Juntando as duas versoes...
    git pull origin !RAMO! --allow-unrelated-histories --no-rebase --no-edit
    if errorlevel 1 (
        echo [ERRO] Nao foi possivel juntar com o GitHub.
        echo Se a mensagem acima fala de URL, acesso ou login, confira a URL com:
        echo     git remote set-url origin URL_CORRETA
        echo Se fala de CONFLICT, resolva os arquivos marcados e rode de novo.
        goto fim
    )
    git push -u origin !RAMO!
    if errorlevel 1 (
        echo [ERRO] Nao foi possivel enviar. Confira a URL e se voce fez login no GitHub.
        goto fim
    )
)

echo.
echo ============================================================
echo   Pronto. Projeto enviado para:
for /f "delims=" %%u in ('git remote get-url origin') do echo   %%u
echo ============================================================

:fim
echo.
pause
