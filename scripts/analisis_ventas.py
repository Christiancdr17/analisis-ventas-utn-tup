# =============================================================================
# ANÁLISIS DE VENTAS - Trabajo Práctico UTN TUP 2026
# Escenario B: Análisis de Ventas de una Pequeña Empresa
# =============================================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# Rutas relativas para garantizar reproducibilidad en cualquier entorno
DATOS_DIR = 'datos'
RESULTADOS_DIR = 'resultados'
os.makedirs(RESULTADOS_DIR, exist_ok=True)

# Carga del dataset
df = pd.read_csv(os.path.join(DATOS_DIR, 'ventas.csv'), parse_dates=['fecha_venta'])
print(f"Dataset cargado: {len(df)} registros")

# Calcular total por venta
df['total_venta'] = df['cantidad'] * df['precio_unitario']

# Indicadores
ventas_totales = df['total_venta'].sum()
unidades_totales = df['cantidad'].sum()
ventas_por_producto = df.groupby('producto')['total_venta'].sum().sort_values(ascending=False)
producto_top = ventas_por_producto.idxmax()
df['mes'] = df['fecha_venta'].dt.to_period('M')
ventas_por_mes = df.groupby('mes')['total_venta'].sum()
ticket_promedio = df['total_venta'].mean()
ventas_por_categoria = df.groupby('categoria')['total_venta'].sum()

print(f"Ventas totales: ${ventas_totales:,.0f}")
print(f"Unidades vendidas: {unidades_totales}")
print(f"Producto mas vendido: {producto_top}")
print(f"Ticket promedio: ${ticket_promedio:,.0f}")

# Exportar resumen mensual
resumen = ventas_por_mes.reset_index()
resumen.columns = ['mes', 'total_ventas']
resumen['mes'] = resumen['mes'].astype(str)
resumen.to_csv(os.path.join(RESULTADOS_DIR, 'resumen_mensual.csv'), index=False)

# Graficos
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Analisis de Ventas - Primer Semestre 2024', fontsize=15, fontweight='bold')

meses_str = [str(m) for m in ventas_por_mes.index]
axes[0].plot(meses_str, ventas_por_mes.values, marker='o', color='#2196F3', linewidth=2.5)
axes[0].fill_between(meses_str, ventas_por_mes.values, alpha=0.15, color='#2196F3')
axes[0].set_title('Evolucion de Ventas por Mes', fontweight='bold')
axes[0].set_xlabel('Mes')
axes[0].set_ylabel('Ingresos ($)')
axes[0].tick_params(axis='x', rotation=45)
axes[0].grid(axis='y', linestyle='--', alpha=0.5)

colores = ['#4CAF50' if i == 0 else '#90CAF9' for i in range(len(ventas_por_producto))]
axes[1].barh(ventas_por_producto.index[::-1], ventas_por_producto.values[::-1], color=colores[::-1])
axes[1].set_title('Ingresos por Producto', fontweight='bold')
axes[1].set_xlabel('Total Ventas ($)')
axes[1].grid(axis='x', linestyle='--', alpha=0.5)

axes[2].pie(ventas_por_categoria.values, labels=ventas_por_categoria.index,
            autopct='%1.1f%%', colors=['#2196F3','#FF9800'], startangle=90)
axes[2].set_title('Distribucion por Categoria', fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(RESULTADOS_DIR, 'grafico_ventas.png'), dpi=150, bbox_inches='tight')
plt.show()
print("Analisis completado.")
