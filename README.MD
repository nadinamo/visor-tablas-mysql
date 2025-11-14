# 🗄️ Visor de Tablas MySQL / MySQL Table Viewer

Una aplicación web interactiva construida con Streamlit para visualizar y explorar tablas de bases de datos MySQL de forma intuitiva.

An interactive web application built with Streamlit to visualize and explore MySQL database tables in an intuitive way.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-latest-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

---

## 📋 Tabla de Contenidos / Table of Contents

- [Características / Features](#-características--features)
- [Requisitos / Requirements](#-requisitos--requirements)
- [Instalación / Installation](#-instalación--installation)
- [Configuración / Configuration](#️-configuración--configuration)
- [Uso / Usage](#-uso--usage)
- [Estructura del Proyecto / Project Structure](#-estructura-del-proyecto--project-structure)
- [Tecnologías / Technologies](#-tecnologías--technologies)
- [Contribuir / Contributing](#-contribuir--contributing)
- [Licencia / License](#-licencia--license)

---

## ✨ Características / Features

### Español
- 📊 **Visualización interactiva** de tablas MySQL con AG Grid
- 🔍 **Filtrado y ordenamiento** avanzado en todas las columnas
- 📥 **Exportación a CSV** de datos filtrados
- 🔄 **Actualización en tiempo real** de la lista de tablas
- 📱 **Interfaz responsiva** y fácil de usar
- 🎯 **Paginación automática** para manejar grandes conjuntos de datos
- ✅ **Selección múltiple** de filas
- 📈 **Métricas instantáneas**: filas, columnas y uso de memoria

### English
- 📊 **Interactive visualization** of MySQL tables with AG Grid
- 🔍 **Advanced filtering and sorting** on all columns
- 📥 **CSV export** of filtered data
- 🔄 **Real-time refresh** of table list
- 📱 **Responsive interface** and easy to use
- 🎯 **Automatic pagination** to handle large datasets
- ✅ **Multiple row selection**
- 📈 **Instant metrics**: rows, columns, and memory usage

---

## 📦 Requisitos / Requirements

### Español
- Python 3.8 o superior
- MySQL Server
- Acceso a una base de datos MySQL

### English
- Python 3.8 or higher
- MySQL Server
- Access to a MySQL database

---

## 🚀 Instalación / Installation

### Español

#### 1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/visor-tablas-mysql.git
cd visor-tablas-mysql
```

#### 2. Crear entorno virtual
**Usando Command Prompt (Recomendado en Windows):**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Usando PowerShell:**
```powershell
python -m venv venv
.venv\Scripts\activate
```

**En Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### English

#### 1. Clone the repository
```bash
git clone https://github.com/your-username/visor-tablas-mysql.git
cd visor-tablas-mysql
```

#### 2. Create virtual environment
**Using Command Prompt (Recommended on Windows):**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Using PowerShell:**
```powershell
python -m venv venv
.venv\Scripts\activate
```

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuración / Configuration

### Español

#### 1. Crear archivo `.env`
Crea un archivo `.env` en la raíz del proyecto con las siguientes variables:

```env
DB_HOST=localhost
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña
DB_NAME=nombre_base_datos
DB_PORT=3306
```

#### 2. Verificar conexión
Asegúrate de que tu servidor MySQL esté ejecutándose y que las credenciales sean correctas.

### English

#### 1. Create `.env` file
Create a `.env` file in the project root with the following variables:

```env
DB_HOST=localhost
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=database_name
DB_PORT=3306
```

#### 2. Verify connection
Make sure your MySQL server is running and credentials are correct.

---

## 💻 Uso / Usage

### Español

#### Ejecutar la aplicación localmente

**IMPORTANTE:** Abrir Símbolo del Sistema (Command), porque PowerShell aunque se abra como administrador impide activar el entorno virtual venv (habría que desactivar políticas que impiden cargarlo).

1. **Constatar que Python esté instalado:**
```bash
python --version
```

2. **Entrar a carpeta local donde tenemos alojado el proyecto:**
```bash
cd \path_proyecto
```

3. **Cargar entorno virtual:**
```bash
python -m venv venv
```

4. **Activarlo en Command Window:**
```bash
venv\Scripts\activate
```
   Si se usa PowerShell, entonces activarlo así:
```powershell
.venv\Scripts\activate
```

5. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

6. **Ejecutar la aplicación:**
```bash
streamlit run app.py
```

7. **Acceder a la aplicación:**
   - La aplicación se abrirá automáticamente en tu navegador
   - URL por defecto: `http://localhost:8501`

8. **Para cerrar:** Además de cerrar la pestaña del navegador, se debe cerrar en la command window con `CTRL-C`.

### English

#### Run the application locally

**IMPORTANT:** Open Command Prompt (not PowerShell) to avoid issues activating the virtual environment.

1. **Verify Python is installed:**
```bash
python --version
```

2. **Navigate to project folder:**
```bash
cd \project_path
```

3. **Create virtual environment:**
```bash
python -m venv venv
```

4. **Activate in Command Window:**
```bash
venv\Scripts\activate
```
   If using PowerShell:
```powershell
.venv\Scripts\activate
```

5. **Install dependencies:**
```bash
pip install -r requirements.txt
```

6. **Run the application:**
```bash
streamlit run app.py
```

7. **Access the application:**
   - The app will automatically open in your browser
   - Default URL: `http://localhost:8501`

8. **To close:** Besides closing the browser tab, press `CTRL-C` in the command window.

---

## 📁 Estructura del Proyecto / Project Structure

```
visor-tablas-mysql/
│
├── app.py                 # Aplicación principal / Main application
├── requirements.txt       # Dependencias / Dependencies
├── .env                   # Variables de entorno / Environment variables
├── env_example.txt       # Ejemplo de variables de entorno / Environment variables example
├── README.md             # Este archivo / This file
└── venv/                 # Entorno virtual / Virtual environment (no incluir en git)
```

---

## 🛠️ Tecnologías / Technologies

- **[Streamlit](https://streamlit.io/)** - Framework de aplicaciones web
- **[SQLAlchemy](https://www.sqlalchemy.org/)** - ORM y toolkit SQL
- **[PyMySQL](https://pymysql.readthedocs.io/)** - Conector MySQL para Python
- **[Pandas](https://pandas.pydata.org/)** - Análisis y manipulación de datos
- **[AG Grid](https://www.ag-grid.com/)** - Grid interactivo para visualización de datos
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** - Gestión de variables de entorno

---

## 🤝 Contribuir / Contributing

### Español
Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### English
Contributions are welcome. Please:

1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 Licencia / License

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

## 📧 Contacto / Contact

Si tienes preguntas o sugerencias, no dudes en abrir un issue en GitHub.

If you have questions or suggestions, feel free to open an issue on GitHub.

---

## ⚠️ Notas Importantes / Important Notes

### Español
- **Seguridad:** Nunca subas tu archivo `.env` al repositorio. Está incluido en `.gitignore`
- **PowerShell:** Si usas PowerShell y tienes problemas activando el entorno virtual, ejecuta: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- **Rendimiento:** Para tablas muy grandes, considera implementar paginación en el backend

### English
- **Security:** Never upload your `.env` file to the repository. It's included in `.gitignore`
- **PowerShell:** If using PowerShell and having issues activating the virtual environment, run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- **Performance:** For very large tables, consider implementing backend pagination

---

<div align="center">

**⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub / If this project was useful, consider giving it a star on GitHub ⭐**

</div>