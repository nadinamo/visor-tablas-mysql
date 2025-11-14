import streamlit as st
from sqlalchemy import create_engine, text
import pandas as pd
import os
from dotenv import load_dotenv
from st_aggrid import AgGrid, GridOptionsBuilder, GridUpdateMode, DataReturnMode

# Load environment variables from .env file
load_dotenv()

# Page configuration
st.set_page_config(page_title="Visor de tablas MySQL", layout="wide")

# Database configuration from environment variables
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME'),
    'port': int(os.getenv('DB_PORT', '3306'))
}

def get_engine():
    """Create SQLAlchemy engine"""
    try:
        # Build connection URL dynamically (omit password if empty)
        if DB_CONFIG['password']:
            connection_url = (
                f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}"
                f"@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
            )
        else:
            connection_url = (
                f"mysql+pymysql://{DB_CONFIG['user']}"
                f"@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
            )
        
        engine = create_engine(connection_url)
        return engine

    except Exception as e:
        st.error(f"❌ Error creating engine: {e}")
        return None


@st.cache_data
def get_tables():
    """Get list of tables from database"""
    engine = get_engine()
    if not engine:
        return []

    try:
        with engine.connect() as conn:
            result = conn.execute(text("SHOW TABLES"))
            tables = [row[0] for row in result.fetchall()]
        return tables
    except Exception as e:
        st.error(f"Error fetching tables: {e}")
        return []

def load_table_data(table_name):
    """Load data from selected table"""
    engine = get_engine()
    if not engine:
        return None

    try:
        query = f"SELECT * FROM `{table_name}`"
        df = pd.read_sql(text(query), engine)
        return df
    except Exception as e:
        st.error(f"Error loading data from {table_name}: {e}")
        return None

def configure_aggrid(df):
    """Configure AG Grid options"""
    gb = GridOptionsBuilder.from_dataframe(df)
    
    # Enable pagination
    gb.configure_pagination(paginationAutoPageSize=False, paginationPageSize=20)
    
    # Enable sorting on all columns
    gb.configure_default_column(
        sortable=True,
        filterable=True,
        resizable=True,
        editable=False
    )
    
    # Enable side bar for filtering
    gb.configure_side_bar(filters_panel=True, columns_panel=True)
    
    # Configure grid options
    gb.configure_grid_options(
        domLayout='normal',
        enableRangeSelection=True,
        suppressColumnVirtualisation=True
    )
    
    # Enable selection
    gb.configure_selection(selection_mode='multiple', use_checkbox=True)
    
    return gb.build()

# Main app
st.title("🗄️ Visor de tablas MySQL")

# Sidebar menu
with st.sidebar:
    st.header("📋 Tablas")
    
    # Refresh button
    if st.button("🔄 Refresh Tables"):
        st.cache_data.clear()
        st.rerun()
    
    # Get tables
    tables = get_tables()
    
    if not tables:
        st.warning("No se encontraron tablas o error de conexión")
        st.info("💡 Asegurate que tu archivo .env esté correctamente configurado")
        st.stop()
    
    # Table selection
    selected_table = st.radio(
        "Seleccione una tabla:",
        tables,
        label_visibility="collapsed"
    )
    
    st.divider()
    st.caption(f"📊 {len(tables)} tablas disponibles")

# Main content area
if selected_table:
    st.subheader(f"Tabla: {selected_table}")
    
    # Load data
    with st.spinner("Cargando datos..."):
        df = load_table_data(selected_table)
    
    if df is not None:
        # Display metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Total de filas", len(df))
        col2.metric("Total de columnas", len(df.columns))
        col3.metric("Uso de memoria", f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB")
        
        st.divider()
        
        # Configure and display AG Grid
        gridOptions = configure_aggrid(df)
        
        grid_response = AgGrid(
            df,
            gridOptions=gridOptions,
            data_return_mode=DataReturnMode.FILTERED_AND_SORTED,
            update_mode=GridUpdateMode.NO_UPDATE,
            fit_columns_on_grid_load=False,
            theme='streamlit',  # Options: 'streamlit', 'alpine', 'balham', 'material'
            height=500,
            width='100%',
            enable_enterprise_modules=False,
            reload_data=False
        )
        
        # Get filtered/sorted data
        filtered_df = grid_response['data']
        
        st.divider()
        
        # Download button
        col1, col2 = st.columns([1, 5])
        with col1:
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                label="📥 Descargar CSV",
                data=csv,
                file_name=f"{selected_table}.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            st.info(f"💡 Use los filtros en las columnas para buscar. Mostrando {len(filtered_df)} de {len(df)} filas")
        
        # Show SQL query
        with st.expander("📝 SQL Query"):
            st.code(f"SELECT * FROM {selected_table}", language="sql")
    else:
        st.error("Error cargando tabla")
else:
    st.info("👈 Seleccione una tabla de la izquierda para visualizar sus datos")