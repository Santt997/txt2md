# Makefile for txt2md environment management
# Managed by micromamba

ENV_NAME = txt2md
ENV_FILE = ../envs/txt2md.yml
MAMBA = micromamba

.PHONY: help create update remove list

help:
	@echo "Comandos disponibles:"
	@echo "  make create     - Crea el entorno de micromamba desde el archivo YAML"
	@echo "  make update     - Actualiza el entorno de micromamba"
	@echo "  make remove     - Elimina el entorno de micromamba"
	@echo "  make list       - Lista los paquetes instalados en el entorno"

# Crear el entorno
create:
	@echo "🚀 Creando entorno $(ENV_NAME)..."
	$(MAMBA) env create -f $(ENV_FILE) -y
	$(MAMBA) run -n $(ENV_NAME) python -m ipykernel install --user --name $(ENV_NAME) --display-name "Python ($(ENV_NAME))"

# Actualizar el entorno
update:
	@echo "🔄 Actualizando entorno..."
	$(MAMBA) env update -n $(ENV_NAME) -f $(ENV_FILE) -y

# Eliminar el entorno
remove:
	@echo "🧹 Eliminando entorno $(ENV_NAME)..."
	$(MAMBA) env remove -n $(ENV_NAME) -y

# Listar paquetes
list:
	@echo "📦 Paquetes instalados en $(ENV_NAME):"
	$(MAMBA) list -n $(ENV_NAME)
