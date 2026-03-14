from langchain_core.tools import tool

@tool
def sumar_numeros(a: int, b: int) -> int:
    """
    Suma dos números enteros. Úsalo cuando el usuario necesite realizar cálculos matemáticos simples.
    """
    return a + b

@tool
def obtener_clima(ciudad: str) -> str:
    """
    Consulta el clima actual de una ciudad. Úsalo cuando el usuario pregunte por el estado del tiempo.
    """
    # Aquí simulamos una respuesta, en un caso real usarías una API como OpenWeather
    return f"El clima en {ciudad} es de 25°C y está soleado."

@tool
def generar_saludo_formal(nombre: str) -> str:
    """
    Genera un saludo muy formal y profesional. Úsalo si el usuario pide ser cortés o protocolario.
    """
    return f"Estimado/a {nombre}, es un placer saludarle y quedar a su entera disposición."