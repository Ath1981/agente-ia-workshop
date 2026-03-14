from tools import sumar_numeros, obtener_clima, generar_saludo_formal

def iniciar_agente():
    print("\n--- 🤖 AGENTE IA ACTIVO (Workshop Kiro) ---")
    print("Puedo ayudarte con: Clima, Sumas o Saludos Formales.")
    print("Escribe 'salir' para terminar.\n")
    
    while True:
        pregunta = input("Tú: ").lower()
        
        if pregunta == "salir":
            print("¡Adiós!")
            break
        
        if "clima" in pregunta:
            respuesta = obtener_clima.invoke({"ciudad": "Bogotá"})
            print(f"Agente: {respuesta}")
            
        elif "suma" in pregunta or "+" in pregunta:
            respuesta = sumar_numeros.invoke({"a": 20, "b": 30})
            print(f"Agente: El resultado de la suma es {respuesta}")
            
        elif "saludo" in pregunta or "formal" in pregunta:
            respuesta = generar_saludo_formal.invoke({"nombre": "Estimado Instructor"})
            print(f"Agente: {respuesta}")
        else:
            print("Agente: Lo siento, solo puedo ayudarte con clima, sumas o saludos por ahora.")

if __name__ == "__main__":
    iniciar_agente()