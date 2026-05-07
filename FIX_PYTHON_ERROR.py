"""
SOLUÇÃO: Python Não Encontrado no Windows
Guia de resolução passo a passo
"""

print("""
╔═══════════════════════════════════════════════════════════════════════╗
║                    PROBLEMA: Python Não Encontrado                    ║
║              Windows Store Alias Ativado Mas Não Instalado             ║
╚═══════════════════════════════════════════════════════════════════════╝

❌ ERRO RECEBIDO:
────────────────────────────────────────────────────────────────────
"Python was not found; run without arguments to install from the 
Microsoft Store, or disable this shortcut from Settings > Apps > 
Advanced app settings > App execution aliases."

📍 CAUSA:
────────────────────────────────────────────────────────────────────
Windows 11/10 tem aliases de aplicativos ativados para Python e 
Python3, mas Python ainda não foi instalado corretamente.

✅ SOLUÇÃO (3 OPÇÕES):
════════════════════════════════════════════════════════════════════

OPÇÃO 1: DESABILITAR O ALIAS (Rápido)
─────────────────────────────────────────────────────────────────

Se você JÁ tem Python instalado em outro lugar:

Windows 11:
  1. Abra "Configurações" (Settings)
  2. Vá para "Apps" → "Apps e recursos" 
  3. Procure "App execution aliases" 
  4. Role até "python.exe" e "python3.exe"
  5. Clique neles e desabilite (mude o toggle para OFF)
  6. Feche e reabra o PowerShell

Windows 10:
  1. Abra "Configurações"
  2. Vá para "Apps" → "Apps e recursos"
  3. Procure "Manage optional features"
  4. Role até encontrar "python.exe" app aliases
  5. Desabilite ambos


OPÇÃO 2: INSTALAR PYTHON CORRETAMENTE (Recomendado)
─────────────────────────────────────────────────────────────────

Passo 1 - Desabilitar o Alias:
  (Siga os passos da OPÇÃO 1 acima)

Passo 2 - Instalar Python via Python.org:
  1. Visite: https://www.python.org/downloads/
  2. Clique em "Download Python 3.12" (ou versão mais recente)
  3. Execute o instalador (.exe)
  4. ⚠️  IMPORTANTE: Marque "Add Python to PATH" durante instalação
  5. Escolha "Install Now" ou "Customize installation"
  6. Deixe as opções padrão
  7. Aguarde a conclusão

Passo 3 - Verificar Instalação:
  1. Abra novo PowerShell/CMD
  2. Execute: python --version
  3. Deve exibir a versão (ex: Python 3.12.0)


OPÇÃO 3: INSTALAR VIA MICROSOFT STORE (Fácil)
─────────────────────────────────────────────────────────────────

Passo 1 - Abrir Microsoft Store:
  1. Abra a Microsoft Store
  2. Procure por "Python"
  3. Clique na versão mais recente (ex: Python 3.12)
  4. Clique "Get" ou "Install"
  5. Aguarde a conclusão

Passo 2 - Verificar:
  1. Abra novo PowerShell
  2. Execute: python --version
  3. Você pode estar em um ambiente confinado


⚡ SOLUÇÃO RÁPIDA AGORA:
════════════════════════════════════════════════════════════════════

Se você QUER USAR AGORA e depois instalar Python:

Opção A - Via PowerShell (Rodar neste terminal):

powershell -Command "
# 1. Baixar Python portável
$url = 'https://www.python.org/ftp/python/3.12.2/python-3.12.2-embed-amd64.zip'
$output = 'python-portable.zip'
Invoke-WebRequest -Uri $url -OutFile $output

# 2. Extrair
Expand-Archive -Path $output -DestinationPath 'C:\\python-portable'

# 3. Testar
C:\\python-portable\\python.exe --version
"


Opção B - Downloado Manual:

1. Visite: https://www.python.org/downloads/
2. Role até "Files" no final da página
3. Procure por "Windows embeddable package (64-bit)"
4. Download e extraia em C:\\python-portable
5. Use: C:\\python-portable\\python.exe main.py


🔧 VERIFICAÇÃO PÓS-INSTALAÇÃO:
════════════════════════════════════════════════════════════════════

1. Abra novo PowerShell (IMPORTANTE: feche e reabra!)

2. Verifique:
   python --version

3. Se funcionar:
   python main.py

4. Se ainda não funcionar:
   - Reinicie o computador
   - Verifique se "Add Python to PATH" foi marcado
   - Verifique em System Properties > Environment Variables


📍 LOCALIZAR ONDE PYTHON PODE ESTAR:
════════════════════════════════════════════════════════════════════

Se Python está instalado mas não no PATH:

1. Verifique localizações comuns:
   C:\\Users\\[SEU_USUARIO]\\AppData\\Local\\Programs\\Python\\
   C:\\Python312\\
   C:\\Program Files\\Python312\\
   C:\\python-portable\\

2. Se encontrar, use o caminho completo:
   C:\\Users\\usuario\\AppData\\Local\\Programs\\Python\\Python312\\python.exe main.py


💡 DICAS:
════════════════════════════════════════════════════════════════════

✓ Use Python.org para instalação padrão e confiável
✓ SEMPRE marque "Add Python to PATH"
✓ Microsoft Store é mais confinado e pode ter limitações
✓ Python portável é ótimo para máquinas restringidas
✓ Reinicie após mudanças de PATH


🚀 PRÓXIMOS PASSOS:
════════════════════════════════════════════════════════════════════

Após instalar Python:

1. Verifique no PowerShell:
   python --version

2. Execute o projeto:
   cd c:\\Users\\usuario\\Documents\\VS Code\\finance-app
   python main.py

3. Se continuar com problema:
   python -c "import sys; print(sys.executable)"
   (mostra onde Python está)


📞 VERIFICAÇÃO RÁPIDA NO POWERSHELL:
════════════════════════════════════════════════════════════════════

Copie e cole este comando para verificar o estado:

$pythonPath = Get-Command python -ErrorAction SilentlyContinue
if ($pythonPath) { 
    Write-Host "✓ Python encontrado em: $($pythonPath.Source)" 
    & python --version 
} else { 
    Write-Host "✗ Python não está no PATH"
    Write-Host "Siga as soluções acima para instalar"
}


═════════════════════════════════════════════════════════════════════

Qual solução você prefere? A MAIS RECOMENDADA é:

1. Desabilitar alias (Settings > Apps > Advanced > App execution aliases)
2. Instalar Python de python.org
3. Marcar "Add Python to PATH" ✓
4. Reiniciar PowerShell
5. Executar: python main.py

═════════════════════════════════════════════════════════════════════
""")
