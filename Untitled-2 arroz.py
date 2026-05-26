# =====================================================================
# Curso: Fundamentos de Programación - UNAD
# Fase 5 - Evaluación Final POA
# Estudiante: Alejandra Buitrago Artunduaga
# Problema 3: Auditoría de Inventario (Reabastecimiento)
# =====================================================================

# Constantes para identificar las columnas de la matriz de forma clara
INDICE_CODIGO = 0
INDICE_NOMBRE = 1
INDICE_STOCK_ACTUAL = 2
INDICE_STOCK_MINIMO = 3

def obtener_inventario_inicial():
    """
    Inicializa y retorna la matriz de inventario con 5 artículos.
    Estructura de cada fila: [Código, Nombre, Stock Actual, Stock Mínimo]
    """
    inventario = [
        [1001, "Arroz de primera", 12, 20],
        [1002, "Aceite de girasol", 5, 15],
        [1003, "Lentejas seleccionadas", 25, 10],
        [1004, "Azúcar refinada", 3, 12],
        [1005, "Café molido", 18, 15]
    ]
    return inventario

def calcular_cantidad_pedido(actual, minimo):
    """
    Módulo (Función) que ejecuta la lógica de negocio.
    Retorna la cantidad exacta a pedir si el stock está por debajo del mínimo.
    """
    if actual < minimo:
        return minimo - actual
    else:
        return 0

def generar_reporte_auditoria(matriz):
    """
    Recorre la matriz de inventario, evalúa cada artículo 
    e imprime el informe final de reabastecimiento en pantalla.
    """
    print("\n" + "="*55)
    print("        INFORME DE AUDITORÍA Y REABASTECIMIENTO")
    print("="*55)
    print(f"{'ARTÍCULO':<22} | {'STOCK':<6} | {'MÍNIMO':<6} | {'PEDIDO':<6}")
    print("-" * 55)
    
    total_articulos_a_pedir = 0
    
    for articulo in matriz:
        nombre = articulo[INDICE_NOMBRE]
        stock_actual = articulo[INDICE_STOCK_ACTUAL]
        stock_minimo = articulo[INDICE_STOCK_MINIMO]
        
        # Llamado a la función encargada del cálculo de negocio
        cantidad_solicitar = calcular_cantidad_pedido(stock_actual, stock_minimo)
        
        # Formateo de la salida en consola
        print(f"{nombre:<22} | {stock_actual:<6} | {stock_minimo:<6} | {cantidad_solicitar:<6}")
        
        if cantidad_solicitar > 0:
            total_articulos_a_pedir += 1
            
    print("=" * 55)
    print(f"Total de artículos que requieren reabastecimiento: {total_articulos_a_pedir}")
    print("=" * 55)

def main():
    """
    Función principal que coordina la ejecución del programa.
    """
    print("Sistema de Auditoría de Inventarios - Tienda Universitaria")
    
    # 1. Cargar los datos en la matriz
    mi_inventario = obtener_inventario_inicial()
    
    # 2. Procesar la matriz y generar el informe solicitado
    generar_reporte_auditoria(mi_inventario)

if __name__ == "__main__":
    main()