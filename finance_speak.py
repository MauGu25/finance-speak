# finance_speak.py
import os

TERMS_FILE = "financial_terms.txt"

def load_terms():
    terms = {}
    if not os.path.exists(TERMS_FILE):
        return terms

    try:
        with open(TERMS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split("|")
                if len(parts) == 4:
                    term, definition, formula, example = [p.strip() for p in parts]
                    terms[term.lower()] = {
                        "display": term,
                        "def": definition,
                        "form": formula,
                        "ex": example
                    }
    except Exception as e:
        print(f"Error al cargar archivo: {e}")
    return terms

def input_num(msg):
    while True:
        val = input(msg).strip()
        if val == "": return None
        try:
            return float(val)
        except ValueError:
            print("Entrada inválida. Ingrese un número.")

def main():
    terms = load_terms()
    print(f"--- Finance Speak V2.0 ---")
    print(f"✓ {len(terms)} términos cargados correctamente.\n")

    while True:
        print("M E N Ú  P R I N C I P A L")
        print("1. Buscar Término")
        print("2. Listar Todo")
        print("3. Calculadoras")
        print("4. Salir")
        opc = input("Seleccione: ").strip()

        if opc == "1":
            q = input("Término a buscar: ").strip().lower()
            if q in terms:
                t = terms[q]
                print(f"\n[{t['display']}]")
                print(f"Definición: {t['def']}")
                print(f"Fórmula: {t['form']}")
                print(f"Ejemplo: {t['ex']}\n")
            else:
                print("Término no encontrado.\n")

        elif opc == "2":
            print("\n--- Listado de Términos ---")
            for k in sorted(terms.keys()):
                print(f"- {terms[k]['display']}")
            print("")

        elif opc == "3":
            print("\n--- Calculadora de Profit ---")
            rev = input_num("Ingresos: ")
            if rev is not None:
                cost = input_num("Costos: ")
                if cost is not None:
                    print(f"Resultado Profit: {rev - cost}\n")

        elif opc == "4":
            print("Saliendo...")
            break

if __name__ == "__main__":
    main()
