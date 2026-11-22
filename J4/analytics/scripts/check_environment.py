from pathlib import Path
import sys
print("Python:", sys.version)
for name in ["pyspark", "pandas", "matplotlib"]:
    try:
        mod = __import__(name)
        print(name, getattr(mod, "__version__", "version non exposée"))
    except Exception as exc:
        print(name, "NON DISPONIBLE:", exc)
root = Path.cwd()
print("Répertoire courant:", root)
print("J3/resultats existe:", any((p / "J3" / "resultats").exists() for p in [root, *root.parents]))
