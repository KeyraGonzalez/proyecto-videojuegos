import pandas as pd
import plotly.express as px

# Cargar y limpiar los datos
df = pd.read_csv('vgsales.csv')
df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)

# -----------------
# GRÁFICO 1: Tendencias Regionales (Gráfico de Líneas)
# -----------------
ventas_regionales_anuales = df.groupby('Year')[['NA_Sales', 'EU_Sales', 'JP_Sales']].sum().reset_index()
ventas_regionales_anuales = ventas_regionales_anuales.melt(id_vars='Year', var_name='Region', value_name='Sales')

fig_lineas = px.line(ventas_regionales_anuales,
                     x='Year',
                     y='Sales',
                     color='Region',
                     title='Ventas Anuales de Videojuegos por Región (1980-2016)',
                     labels={'Sales': 'Millones de Unidades Vendidas', 'Year': 'Año', 'Region': 'Región'},
                     color_discrete_map={'NA_Sales': '#E41A1C', 'EU_Sales': '#377EB8', 'JP_Sales': '#4DAF4A'})
fig_lineas.update_layout(plot_bgcolor='#FFFFFF', paper_bgcolor='#FFFFFF', title_x=0.5, font=dict(family="Arial, sans-serif"))
fig_lineas.write_html("tendencias_regionales.html")
print("El archivo 'tendencias_regionales.html' se ha creado con éxito.")

# -----------------
# GRÁFICO 2: Top 10 Géneros (Gráfico de Barras)
# -----------------
top_generos = df.groupby('Genre')['Global_Sales'].sum().nlargest(10).reset_index()

fig_barras = px.bar(top_generos,
                    x='Global_Sales',
                    y='Genre',
                    orientation='h',
                    title='Los 10 Géneros más Vendidos a Nivel Global',
                    labels={'Global_Sales': 'Millones de Unidades Vendidas', 'Genre': 'Género'},
                    color='Genre',
                    color_discrete_sequence=px.colors.qualitative.Pastel)
fig_barras.update_layout(plot_bgcolor='#FFFFFF', paper_bgcolor='#FFFFFF', title_x=0.5, font=dict(family="Arial, sans-serif"))
fig_barras.write_html("top_generos.html")
print("El archivo 'top_generos.html' se ha creado con éxito.")


# -----------------
# GRÁFICO 3: Editoras Dominantes (Gráfico de Sol)
# -----------------
top_editoras = df.groupby('Publisher')['Global_Sales'].sum().nlargest(10).reset_index()

fig_sunburst = px.sunburst(top_editoras,
                           path=['Publisher'],
                           values='Global_Sales',
                           title='Cuota de Mercado Global de las 10 Principales Editoras',
                           color_discrete_sequence=px.colors.qualitative.D3)
fig_sunburst.update_layout(plot_bgcolor='#FFFFFF', paper_bgcolor='#FFFFFF', title_x=0.5, font=dict(family="Arial, sans-serif"))
fig_sunburst.write_html("editoras_dominantes.html")
print("El archivo 'editoras_dominantes.html' se ha creado con éxito.")

# -----------------
# GRÁFICO 4: Plataformas Clave (Gráfico de Barras)
# -----------------
top_plataformas = df.groupby('Platform')['Global_Sales'].sum().nlargest(10).reset_index()

fig_plataformas = px.bar(top_plataformas,
                         x='Global_Sales',
                         y='Platform',
                         orientation='h',
                         title='Las 10 Plataformas de Videojuegos más Vendidas',
                         labels={'Global_Sales': 'Millones de Unidades Vendidas', 'Platform': 'Plataforma'},
                         color='Platform',
                         color_discrete_sequence=px.colors.qualitative.Vivid)
fig_plataformas.update_layout(plot_bgcolor='#FFFFFF', paper_bgcolor='#FFFFFF', title_x=0.5, font=dict(family="Arial, sans-serif"))
fig_plataformas.write_html("plataformas_clave.html")
print("El archivo 'plataformas_clave.html' se ha creado con éxito.")


# -----------------
# GRÁFICO 5: Ventas por Año (Gráfico de Área)
# -----------------
ventas_por_año = df.groupby('Year')['Global_Sales'].sum().reset_index()

fig_area = px.area(ventas_por_año,
                   x='Year',
                   y='Global_Sales',
                   title='Ventas Globales de Videojuegos por Año',
                   labels={'Global_Sales': 'Millones de Unidades Vendidas', 'Year': 'Año'},
                   color_discrete_sequence=['#FF6347'])
fig_area.update_layout(plot_bgcolor='#FFFFFF', paper_bgcolor='#FFFFFF', title_x=0.5, font=dict(family="Arial, sans-serif"))
fig_area.write_html("ventas_por_año.html")
print("El archivo 'ventas_por_año.html' se ha creado con éxito.")

print("¡Ahora puedes abrir la página web 'index.html' con el servidor!")