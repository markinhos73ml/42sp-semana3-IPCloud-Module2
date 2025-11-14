# Usa a imagem base python 3.10 slim
FROM python:3.10-slim

# Atualiza e instala dependências de sistema
RUN apt-get update && apt-get install -y \
    curl \
    zip \
    unzip \
    less \
    groff \
    && rm -rf /var/lib/apt/lists/*

# Instala o AWS CLI
RUN curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip" \
    && unzip awscliv2.zip \
    && ./aws/install \
    && rm -rf aws awscliv2.zip

# Define o diretório de trabalho
WORKDIR /cloud

# Copia o arquivo de requisitos
COPY requirements.txt .

# Instala as dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Define o comando padrão
CMD ["/bin/bash"]
