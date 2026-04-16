import streamlit as st
import streamlit.components.v1 as components
import os

# Configuración profesional de la página
st.set_page_config(
    page_title="SGA - Proceso HCl",
    page_icon="🌱",
    layout="wide"
)

# 1. Base de Datos del Sistema de Gestión Ambiental (SGA)
# Aquí vinculas los IDs del SVG con la información técnica y legal
DATOS_EQUIPOS = {
    "R-110": {
        "nombre": "Reactor de Síntesis de HCl",
        "aspecto": "Emisiones de gases ácidos",
        "impacto": "Contaminación atmosférica local",
        "control": "Lavador de gases (Scrubber) de alta eficiencia",
        "norma": "NOM-002-SEMARNAT-1996",
        "estado": "Operativo - Última inspección: 10/03/2026"
    },
    "H-110": {
        "nombre": "Tanque de Almacenamiento de Ácido",
        "aspecto": "Potencial derrame de producto químico",
        "impacto": "Contaminación de suelo y mantos freáticos",
        "control": "Dique de contención y sensores de nivel",
        "norma": "NOM-006-STPS-2014 / LGP GIR",
        "estado": "Nivel al 75%"
    }
}

st.title("🛡️ Gestión Ambiental Interactiva: Planta HCl")
st.markdown("---")

# 2. Lógica de selección mediante URL
query_params = st.query_params
equipo_seleccionado = query_params.get("equipo")

col_visual, col_info = st.columns([2, 1])

with col_visual:
    st.subheader("DTI Interactivo de Proceso")
    
    # Intentamos cargar el archivo SVG
    ruta_svg = "gemini-svg.svg"
    if os.path.exists(ruta_svg):
        with open(ruta_svg, "r", encoding="utf-8") as f:
            svg_content = f.read()
        
        # Inyectamos el SVG en un componente HTML
        # El height debe ser suficiente para mostrar el diagrama sin scroll excesivo
        components.html(svg_content, height=600, scrolling=True)
        st.info("💡 Haz clic sobre un equipo en el diagrama para ver sus detalles ambientales.")
    else:
        st.error(f"Error: No se encontró el archivo {ruta_svg} en el repositorio.")

with col_info:
    st.subheader("Información de Gestión")
    
    if equipo_seleccionado in DATOS_EQUIPOS:
        info = DATOS_EQUIPOS[equipo_seleccionado]
        st.success(f"**ID: {equipo_seleccionado}**")
        
        with st.expander("📄 Datos Generales", expanded=True):
            st.write(f"**Nombre:** {info['nombre']}")
            st.write(f"**Estado Actual:** {info['estado']}")
            
        with st.expander("⚠️ Aspectos e Impactos", expanded=True):
            st.write(f"**Aspecto:** {info['aspecto']}")
            st.write(f"**Impacto:** {info['impacto']}")
            
        with st.expander("⚖️ Cumplimiento Legal", expanded=True):
            st.info(f"**Medida de Control:** {info['control']}")
            st.code(f"Normativa: {info['norma']}")
            
        if st.button("Limpiar Selección"):
            st.query_params.clear()
            st.rerun()
    else:
        st.warning("Seleccione un equipo en el diagrama para desplegar la matriz de aspectos ambientales.")

st.markdown("---")
st.caption("Sistema de Gestión Ambiental Industrial - v1.0 | 2026")
