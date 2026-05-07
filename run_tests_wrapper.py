#!/usr/bin/env python
"""
Wrapper para garantir que o path está correto
"""
import sys
import os

# Adicionar o diretório do script ao path
script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, script_dir)

# Agora executar os testes
if __name__ == "__main__":
    import unittest
    
    # Importar todos os testes
    from tests import (
        TestTransacao, TestMes, TestFinanceService, TestResumo
    )
    
    # Criar suite de testes
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Adicionar todos os testes
    suite.addTests(loader.loadTestsFromTestCase(TestTransacao))
    suite.addTests(loader.loadTestsFromTestCase(TestMes))
    suite.addTests(loader.loadTestsFromTestCase(TestFinanceService))
    suite.addTests(loader.loadTestsFromTestCase(TestResumo))
    
    # Executar
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Retornar código de saída apropriado
    sys.exit(0 if result.wasSuccessful() else 1)
