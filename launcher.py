#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script wrapper para executar a aplicação com paths corretos
"""
import sys
import os

# Adicionar o diretório do script ao Python path
script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, script_dir)

# Agora importar e executar
if __name__ == "__main__":
    from main import main
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nAplicação interrompida pelo usuário.")
    except Exception as e:
        print(f"Erro: {e}")
        import traceback
        traceback.print_exc()
