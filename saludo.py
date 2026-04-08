# saludo.py

print("--- Sistema de Bienvenida ---")
pais = input("¿De qué país eres? ")

# .strip() quita espacios accidentales y .lower() convierte todo a minúsculas
# para que funcione si escribes "Chile", "chile" o "CHILE"
if pais.strip().lower() == "chile":
    print("¡Oh! ¡Eres de Chile! ¡Bienvenido!")
    print("¡Qué bueno tener a alguien de Santiago por aquí probando el código!")
else:
    print("¡Genial! Un gran saludo hasta " + pais + ". ¡Bienvenido!")