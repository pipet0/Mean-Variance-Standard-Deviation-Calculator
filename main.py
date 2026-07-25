from mean_var_std import calculate
import unittest

# Prueba manual rápida
print(calculate([0, 1, 2, 3, 4, 5, 6, 7, 8]))

# Corre las pruebas automáticas de test_module.py
loader = unittest.TestLoader()
suite = loader.discover(".", pattern="test_module.py")
runner = unittest.TextTestRunner(verbosity=2)
runner.run(suite)
